"""Record actual qualification environments independently of PR status."""

import csv
import hashlib
import importlib.metadata as metadata
import io
import json
import os
import platform
import re
import subprocess
import sys
import sysconfig
from collections.abc import Iterable
from pathlib import Path, PurePosixPath
from typing import Any

# This module also runs as an isolated script. Source-tooling imports stay in
# host-only functions so the clean interpreter needs no tooling dependencies.
_RUNNER_KEYS = (
    "ImageOS",
    "ImageVersion",
    "RUNNER_OS",
    "RUNNER_ARCH",
    "GITHUB_WORKFLOW_SHA",
)
_AMBIENT_KEYS = (
    "PYTHONPATH",
    "PYTHONHOME",
    "PYTEST_ADDOPTS",
    "PYTEST_PLUGINS",
    "PYTEST_DISABLE_PLUGIN_AUTOLOAD",
)


def capture(dev: str, clean: str) -> dict[str, Any]:
    """Capture installed environments and source roots; unavailable is not reusable."""
    try:
        runner = runner_identity()
        script = str(Path(__file__).resolve())
        interpreters = {
            name: json.loads(subprocess.check_output([python, "-I", script], text=True))
            for name, python in (
                ("host", sys.executable),
                ("dev", dev),
                ("clean", clean),
            )
        }
        if "tooling_source" in runner:
            _verify_source_interpreters(dev, interpreters)
        return {
            "schema": 2 if "tooling_source" in runner else 1,
            "available": True,
            "runner": runner,
            "interpreters": interpreters,
        }
    except (OSError, KeyError, ValueError, subprocess.SubprocessError) as error:
        return {"schema": 1, "available": False, "reason": type(error).__name__}


def validate_squash_environment(
    prior: dict[str, Any],
    current: dict[str, Any],
    *,
    tested_commit: dict[str, Any],
    accepted_commit: dict[str, Any],
    base_sha: str,
    head_sha: str,
) -> None:
    """Compare captures for a proven ordinary squash, without authorizing reuse.

    The caller must independently obtain these Git objects and exact PR
    identities from trusted service metadata. This comparison alone does not
    establish successful qualification, artifact provenance, clean checkout,
    milestone intent, current check plan, or native runtime equivalence.
    """
    try:
        tested = tested_commit["sha"]
        accepted = accepted_commit["sha"]
        tested_tree = tested_commit["tree"]["sha"]
        accepted_tree = accepted_commit["tree"]["sha"]
        tested_parents = [parent["sha"] for parent in tested_commit["parents"]]
        accepted_parents = [parent["sha"] for parent in accepted_commit["parents"]]
    except (KeyError, TypeError) as error:
        raise ValueError("Incomplete squash identity") from error
    if (
        any(
            not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{40}", value)
            for value in (
                tested,
                accepted,
                tested_tree,
                accepted_tree,
                base_sha,
                head_sha,
            )
        )
        or len({tested, accepted, base_sha, head_sha}) != 4
        or tested_tree != accepted_tree
        or tested_parents != [base_sha, head_sha]
        or accepted_parents != [base_sha]
    ):
        raise ValueError("Squash tree or parent identity differs")

    # Require the complete capture schema. Do not ignore a kernel, package,
    # worker count or any other difference merely because the tree matches.
    from forge_dev_tools.source_setup import SOURCE_TOOLING_ID

    for captured, source in ((prior, tested), (current, accepted)):
        schema = captured.get("schema")
        if (
            set(captured) != {"schema", "available", "runner", "interpreters"}
            or type(captured["schema"]) is not int
            or schema not in (1, 2)
            or captured["available"] is not True
        ):
            raise ValueError("Complete environment capture required")
        runner = captured["runner"]
        interpreters = captured["interpreters"]
        runner_keys = {*_RUNNER_KEYS, "kernel", "native_workers"}
        if schema == 2:
            runner_keys.add("tooling_source")
        if (
            not isinstance(runner, dict)
            or set(runner) != runner_keys
            or (schema == 2 and runner["tooling_source"] != SOURCE_TOOLING_ID)
            or any(not isinstance(value, str) or not value for value in runner.values())
            or runner["GITHUB_WORKFLOW_SHA"] != source
            or not isinstance(interpreters, dict)
            or set(interpreters) != {"host", "dev", "clean"}
            or any(
                not isinstance(identity, dict)
                or set(identity)
                != {
                    "version",
                    "platform",
                    "implementation",
                    "executable_sha256",
                    "distributions",
                }
                or not isinstance(identity["distributions"], dict)
                or not identity["distributions"]
                for identity in interpreters.values()
            )
        ):
            raise ValueError("Incomplete or incorrectly bound environment capture")
        if schema == 2:
            _verify_source_distributions(interpreters)

    # The sole allowed difference is already tied to the exact commit objects
    # and identical trees above. Leave both original captures untouched.
    expected = {
        **prior,
        "runner": {**prior["runner"], "GITHUB_WORKFLOW_SHA": accepted},
    }
    if expected != current:
        raise ValueError("Installed environments are not equivalent")


def runner_identity() -> dict[str, str]:
    """Resolve the runner image, workflow and ambient execution identity."""
    runner = {key: os.environ[key] for key in _RUNNER_KEYS}
    if (
        not all(runner.values())
        or not re.fullmatch(r"[a-f0-9]{40}", runner["GITHUB_WORKFLOW_SHA"])
        or any(
            os.environ.get(key) for key in _AMBIENT_KEYS if key != "PYTHONPATH"
        )
    ):
        raise ValueError("Unidentified runner or ambient Python/test overrides")
    runner.update(
        kernel=platform.release(),
        native_workers=os.environ.get("FORGE_NATIVE_WORKERS", "3"),
    )
    if os.environ.get("PYTHONPATH"):
        from forge_dev_tools.source_setup import (
            SOURCE_TOOLING_ID,
            qualification_packages,
            source_path,
        )

        packages = qualification_packages(Path.cwd())
        if (
            os.environ["PYTHONPATH"] != source_path(packages)
            or not all((package / "src").is_dir() for package in packages)
        ):
            raise ValueError("Unidentified source tooling paths")
        runner["tooling_source"] = SOURCE_TOOLING_ID
    return runner


def python_identity() -> dict[str, Any]:
    """Describe the actual isolated interpreter and installed package contents."""
    return {
        "version": sys.version,
        "platform": sysconfig.get_platform(),
        "implementation": sys.implementation.name,
        "executable_sha256": _digest(Path(sys.executable).resolve()),
        "distributions": _distributions(
            metadata.distributions(), Path(sys.prefix).resolve()
        ),
    }


def _verify_source_interpreters(
    dev: str, interpreters: dict[str, Any]
) -> None:
    """Verify actual namespace origins, not only the requested import path."""
    _verify_source_distributions(interpreters)
    from forge_dev_tools.source_setup import qualification_packages

    expected = [
        str((package / "src/forge_dev_tools").resolve())
        for package in qualification_packages(Path.cwd())
    ]
    code = (
        "import json, forge_dev_tools; "
        "print(json.dumps(list(forge_dev_tools.__path__)))"
    )
    for python in (sys.executable, dev):
        observed = json.loads(
            subprocess.check_output([python, "-c", code], text=True)
        )
        if observed != expected:
            raise ValueError("Actual tooling namespace differs from the checkout")


def _verify_source_distributions(interpreters: dict[str, Any]) -> None:
    """Preserve the installed product and clean interpreter boundaries."""
    for name in ("host", "dev", "clean"):
        distributions = interpreters[name]["distributions"]
        if any(key.startswith("forge-dev-") for key in distributions):
            raise ValueError("Installed repository tooling on the source route")
        if ("cbpf" in distributions) != (name != "host"):
            raise ValueError("Incorrect installed product boundary")


def _distributions(
    distributions: Iterable[metadata.Distribution], prefix: Path
) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for dist in distributions:
        raw_name = dist.metadata["Name"]
        if not isinstance(raw_name, str) or not raw_name:
            raise ValueError("Missing installed distribution name")
        name = re.sub(r"[-_.]+", "-", raw_name).lower()
        records = dist.read_text("RECORD")
        if name in result or not records:
            raise ValueError("Missing or duplicate installed distribution inventory")
        files = {}
        seen = set()
        for row in csv.reader(io.StringIO(records)):
            if len(row) != 3 or not row[0] or row[0] in seen:
                raise ValueError("Invalid or duplicate installed file record")
            relative = row[0]
            seen.add(relative)
            file = PurePosixPath(relative)
            if file.is_absolute() or file.as_posix() != relative or "\\" in relative:
                raise ValueError("Invalid installed file path")
            if file.suffix in {".pyc", ".pyo"}:
                continue
            if file.parent.name.endswith(".dist-info") and file.name in {
                "RECORD",
                "direct_url.json",
            }:
                # RECORD is an index, direct_url may contain a checkout path.
                # Actual contents and the exact tested source tree bind identity.
                continue
            location = dist.locate_file(file)
            if not isinstance(location, Path):
                raise ValueError("Installed distribution is not filesystem-backed")
            path = location.resolve()
            if not path.is_relative_to(prefix) or not path.is_file():
                raise ValueError("Installed file is missing or outside its interpreter")
            files[relative] = _digest(path, normalize_prefix=prefix)
        if not files:
            raise ValueError("Empty installed distribution")
        result[name] = {
            "version": dist.version,
            "files": len(files),
            "sha256": hashlib.sha256(
                json.dumps(files, sort_keys=True).encode()
            ).hexdigest(),
        }
    if not result:
        raise ValueError("No installed distribution inventory")
    return result


def _digest(path: Path, *, normalize_prefix: Path | None = None) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        first = stream.read(4096)
        if normalize_prefix is not None and first.startswith(b"#!"):
            line, separator, rest = first.partition(b"\n")
            prefix = os.fsencode(normalize_prefix)
            if line.startswith(b"#!" + prefix + b"/bin/python"):
                line = b"#!<interpreter>" + line[len(b"#!" + prefix + b"/bin/python") :]
            first = line + separator + rest
        digest.update(first)
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


if __name__ == "__main__":
    print(json.dumps(python_identity(), sort_keys=True))
