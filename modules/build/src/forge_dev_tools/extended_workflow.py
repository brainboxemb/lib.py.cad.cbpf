"""Check immutable primary evidence and prepare its Extended qualification."""

import argparse
import json
import os
import re
import subprocess
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any

_RUNTIME_FIELDS = ("image", "image_id", "repo_digests", "cli_version")
_PRIMARY_GATES = dict.fromkeys(
    ("static", "unit", "integration", "docs", "backend"), "passed"
)


def main() -> None:
    """Execute one Extended workflow operation without changing CAD selection."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("identity")
    for name in ("primary", "setup", "runtime"):
        command = commands.add_parser(name)
        command.add_argument("repo", type=Path)
    args = parser.parse_args()
    if args.command == "identity":
        validate_inputs(os.environ)
    elif args.command == "primary":
        verify_primary(args.repo, os.environ)
    elif args.command == "setup":
        prepare_tooling(args.repo, Path(os.environ["GITHUB_ENV"]))
    else:
        verify_runtime(args.repo, os.environ["STEP"])


def validate_inputs(env: Mapping[str, str]) -> None:
    """Require a permanent branch and exact source, evidence and step identities."""
    if env["GITHUB_REF_NAME"] not in {"main", "dev"}:
        raise ValueError("Extended qualification requires a permanent branch")
    if any(
        not re.fullmatch(r"[a-f0-9]{40}", env[key])
        for key in ("SOURCE_SHA", "EVIDENCE_SHA")
    ):
        raise ValueError("Extended qualification requires exact commit SHAs")
    _validate_step(env["STEP"])


def verify_primary(repo: Path, env: Mapping[str, str]) -> None:
    """Resolve and verify the primary evidence for the exact accepted source."""
    validate_inputs(env)
    evidence = repo / "primary-evidence"
    if _head(repo) != env["SOURCE_SHA"] or _head(evidence) != env["EVIDENCE_SHA"]:
        raise ValueError("Extended source or evidence checkout differs from its pin")
    runtime = primary_runtime(
        evidence, env["STEP"], env["SOURCE_SHA"], env["GITHUB_REF_NAME"]
    )
    (repo / "primary-runtime.json").write_text(json.dumps(runtime), encoding="utf-8")


def primary_runtime(
    evidence: Path, step: str, source: str, branch: str
) -> dict[str, Any]:
    """Resolve an exact current, adopted-current or immutable snapshot result."""
    from forge_dev_tools.evidence import adopted_qualification

    _validate_step(step)
    path = evidence / step
    current = evidence / "current" / step
    identity: dict[str, str] | None = None
    if (current / "manifest.json").is_file():
        candidate = _read(current / "manifest.json")
        adoption = current / "adoption.json"
        if adoption.is_file():
            observed = _read(current / "tests/verification.json")
            identity = adopted_qualification(candidate, observed, _read(adoption))
            if identity["source_sha"] == source:
                path = current
        elif candidate.get("source_sha") == source:
            path = current

    manifest = _read(path / "manifest.json")
    applicable = identity if path == current and identity is not None else manifest
    if (
        applicable["source_sha"] != source
        or applicable["branch"] != branch
        or manifest["step"] != step
        or manifest["exploratory"] is not False
        or manifest["result"] != "passed"
        or manifest["native_scope"] != "primary"
        or manifest["gates"] != _PRIMARY_GATES
    ):
        raise ValueError("No compatible passed primary qualification")
    runtime = _read(path / "runtime.json")
    if not set(_RUNTIME_FIELDS) <= runtime.keys():
        raise ValueError("Incomplete primary runtime identity")
    return runtime


def prepare_tooling(repo: Path, github_env: Path) -> None:
    """Use the accepted checkout's source setup or its historical installed route."""
    repo = repo.resolve()
    source_setup = repo / "modules/common/src/forge_dev_tools/source_setup.py"
    if source_setup.is_file():
        from forge_dev_tools.source_setup import qualification_packages

        command = [
            sys.executable,
            "-I",
            str(source_setup),
            "--github-env",
            str(github_env.resolve()),
            *map(str, qualification_packages(repo)),
        ]
    else:
        # The older accepted runner has no source-tooling contract.
        packages = (
            [
                f"./modules/{name}"
                for name in (
                    "common",
                    "verification",
                    "documentation",
                    "build",
                    "archive",
                    "pages",
                )
            ]
            if (repo / "modules/build").is_dir()
            else ["./tools"]
        )
        command = [sys.executable, "-m", "pip", "install", *packages]
    subprocess.run(command, cwd=repo, check=True)


def verify_runtime(repo: Path, step: str) -> None:
    """Require the actual Extended runtime to match all primary identity fields."""
    _validate_step(step)
    expected = _read(repo / "primary-runtime.json")
    actual = _read(repo / "build" / step / "runtime.json")
    for key in _RUNTIME_FIELDS:
        if key not in actual or key not in expected or actual[key] != expected[key]:
            raise ValueError(f"Extended runtime differs: {key}")


def _validate_step(step: str) -> None:
    if not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid Extended step identity")


def _head(repo: Path) -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()


def _read(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
