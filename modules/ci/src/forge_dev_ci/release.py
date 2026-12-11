"""Prepare and deliver a qualified CBPF Python package release."""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import venv
from datetime import UTC, datetime
from email.parser import BytesParser
from pathlib import Path
from typing import Any
from zipfile import ZipFile

import yaml

from forge_dev_ci.release_publish import publish_exact_release

_GATES = dict.fromkeys(("static", "unit", "docs", "integration", "backend"), "passed")


def main() -> None:
    """Prepare read-only artifacts or publish an owner-requested Stable release."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("prepare", "publish"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output.resolve()
    if args.operation == "prepare":
        prepare(root, output, args.evidence)
    else:
        publish(root, output)


def parse_request(command: str) -> tuple[str, str]:
    """Parse the same exact-version, exact-source command as the library template."""
    match = re.fullmatch(r"/release v([0-9]+\.[0-9]+\.[0-9]+) ([a-f0-9]{40})", command.strip())
    if match is None:
        raise ValueError("Expected /release vX.Y.Z <40-character-main-sha>")
    return match.group(1), match.group(2)


def request() -> tuple[str, str] | None:
    """Permit PR preparation without publication; require the owner for a release."""
    event_name = os.environ["GITHUB_EVENT_NAME"]
    if event_name == "pull_request":
        return None
    if event_name != "issue_comment":
        raise ValueError("Release requires an owner issue comment")
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    owner = event["repository"]["owner"]["login"]
    if (
        "pull_request" in event["issue"]
        or event["comment"]["user"]["login"] != owner
        or os.environ["GITHUB_ACTOR"] != owner
    ):
        raise ValueError("Only the repository owner may request a release")
    return parse_request(event["comment"]["body"])


def validate_primary(manifest: dict[str, Any], step: str, source: str) -> None:
    """Accept only the complete exact-source Stable primary qualification."""
    expected = {
        "source_sha": source,
        "branch": "main",
        "step": step,
        "exploratory": False,
        "result": "passed",
        "native_scope": "primary",
        "contract_scope": "active",
        "docs_scope": "evidence",
        "gates": _GATES,
    }
    for key, value in expected.items():
        if manifest.get(key) != value or (
            key == "exploratory" and manifest.get(key) is not False
        ):
            raise ValueError(f"Stable release qualification differs: {key}")


def primary_evidence(root: Path, evidence: Path, source: str) -> tuple[str, str]:
    """Resolve the current manifest first, preserving immutable step evidence."""
    config = yaml.safe_load((root / "ci.yml").read_text(encoding="utf-8"))
    step = config["active_step"]
    if not isinstance(step, str) or not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid active step")
    if set(config["steps"][step]) != _GATES.keys():
        raise ValueError("Release requires the complete primary qualification plan")
    current = evidence / "current" / step / "manifest.json"
    archived = evidence / step / "manifest.json"
    path = current if current.is_file() else archived
    validate_primary(json.loads(path.read_text(encoding="utf-8")), step, source)
    return step, _head(evidence)


def prepare(root: Path, output: Path, evidence: Path | None) -> None:
    """Build, inspect and install the two distributions before allowing publication."""
    project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    version = project["version"]
    if (
        project["name"] != "cbpf"
        or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version)
        or project.get("license") != "MIT"
        or project.get("license-files") != ["LICENSE"]
        or project.get("dependencies") != []
    ):
        raise ValueError("Unexpected CBPF release package metadata")
    source = _head(root)
    release = request()
    step, evidence_sha = None, None
    if release is not None:
        if release != (version, source) or evidence is None:
            raise ValueError("Requested version/source differs from the checked-out Stable source")
        step, evidence_sha = primary_evidence(root, evidence.resolve(), source)
    notes = release_notes(root, version, release is not None)
    if output.exists():
        raise ValueError("Release output already exists")
    output.mkdir(parents=True)
    env = {**os.environ, "SOURCE_DATE_EPOCH": _git(root, "show", "-s", "--format=%ct", source)}
    subprocess.run(
        [sys.executable, "-m", "build", "--outdir", str(output)],
        cwd=root,
        env=env,
        check=True,
    )
    wheel = output / f"cbpf-{version}-py3-none-any.whl"
    sdist = output / f"cbpf-{version}.tar.gz"
    if {path.name for path in output.iterdir()} != {wheel.name, sdist.name}:
        raise ValueError("Unexpected release artifact inventory")
    validate_distributions(root, version, wheel, sdist)
    for artifact in (wheel, sdist):
        verify_install(root, version, artifact)
    hashes = {path.name: _sha256(path) for path in (wheel, sdist)}
    (output / "SHA256SUMS").write_text(_checksums(hashes), encoding="utf-8")
    (output / "release.json").write_text(
        json.dumps(
            {
                "schema": 1,
                "version": version,
                "source_sha": source,
                "step": step,
                "evidence_sha": evidence_sha,
                "assets": hashes,
            },
            sort_keys=True,
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    identity = (
        f"Primary qualification: {step} at {evidence_sha}"
        if release is not None
        else "Read-only package preparation; not a Stable release."
    )
    (output / "release-notes.md").write_text(
        notes + f"\nSource: {source}\n\n{identity}\n",
        encoding="utf-8",
    )
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as handle:
        handle.write(f"source_sha={source}\n")
    print(f"Verified wheel and sdist for cbpf {version} at {source}", flush=True)


def release_notes(root: Path, version: str, publishing: bool) -> str:
    """Read the versioned changelog entry and reject a stale publication date."""
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(
        rf"^## \[{re.escape(version)}\] - (\d{{4}}-\d{{2}}-\d{{2}})\n",
        changelog,
        re.MULTILINE,
    )
    if match is None:
        raise ValueError("Missing versioned changelog entry")
    if publishing and match.group(1) != datetime.now(UTC).date().isoformat():
        raise ValueError("Changelog date differs from the actual UTC release date")
    section = changelog[match.end():].split("\n## ", 1)[0].strip()
    if not section:
        raise ValueError("Empty versioned release notes")
    return f"# CBPF {version}\n\n{section}\n"


def validate_distributions(root: Path, version: str, wheel: Path, sdist: Path) -> None:
    """Verify license, package metadata and product source bytes in both artifacts."""
    license_bytes = (root / "LICENSE").read_bytes()
    source_root = root / "src"
    sources = {
        path.relative_to(source_root).as_posix(): path.read_bytes()
        for path in (source_root / "cbpf").rglob("*.py")
    }
    dist_info = f"cbpf-{version}.dist-info"
    prefix = f"cbpf-{version}"
    with ZipFile(wheel) as archive:
        _validate_metadata(archive.read(f"{dist_info}/METADATA"), version)
        if archive.read(f"{dist_info}/licenses/LICENSE") != license_bytes:
            raise ValueError("Wheel license differs from the approved source")
        names = {name for name in archive.namelist() if not name.endswith("/")}
        if {name for name in names if name.startswith("cbpf/")} != sources.keys():
            raise ValueError("Wheel product inventory differs")
        if any(not name.startswith(("cbpf/", f"{dist_info}/")) for name in names):
            raise ValueError("Unexpected wheel package")
        for name, content in sources.items():
            if archive.read(name) != content:
                raise ValueError(f"Wheel source differs: {name}")
    with tarfile.open(sdist, "r:gz") as archive:
        def read(name: str) -> bytes:
            member = archive.getmember(name)
            if not member.isfile():
                raise ValueError(f"Expected regular sdist file: {name}")
            file = archive.extractfile(member)
            if file is None:
                raise ValueError(f"Missing sdist file: {name}")
            with file:
                return file.read()

        _validate_metadata(read(f"{prefix}/PKG-INFO"), version)
        if read(f"{prefix}/LICENSE") != license_bytes:
            raise ValueError("Source distribution license differs")
        for name, content in sources.items():
            if read(f"{prefix}/src/{name}") != content:
                raise ValueError(f"Source distribution file differs: {name}")


def verify_install(root: Path, version: str, artifact: Path) -> None:
    """Install each artifact outside the source tree and verify its public Box CLI."""
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        prefix = work / "venv"
        venv.EnvBuilder(with_pip=True).create(prefix)
        python = str(prefix / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
        subprocess.run(
            [python, "-I", "-m", "pip", "install", "--no-deps", str(artifact)],
            cwd=work,
            check=True,
        )
        subprocess.run([python, "-I", "-m", "pip", "check"], cwd=work, check=True)
        code = (
            "from importlib.metadata import metadata, version; "
            "from cbpf import Box; "
            f"assert version('cbpf') == {version!r}; "
            "assert metadata('cbpf')['License-Expression'] == 'MIT'; "
            "assert Box(60, 40, 10).to_ir().geometry.length == 60"
        )
        subprocess.run([python, "-I", "-c", code], cwd=work, check=True)
        result = subprocess.check_output(
            [python, "-I", "-m", "cbpf", str(root / "examples/model.py")],
            cwd=work,
            text=True,
        )
        expected = {
            "type": "model",
            "objects": [
                {
                    "geometry": {
                        "type": "box",
                        "length": 60.0,
                        "width": 40.0,
                        "height": 10.0,
                    },
                    "position": [0, 0, 0],
                }
            ],
        }
        if json.loads(result) != expected:
            raise ValueError(f"Installed CLI output differs for {artifact.name}")
    print(f"Clean installation and CLI passed: {artifact.name}", flush=True)


def publish(root: Path, output: Path) -> None:
    """Publish the exact owner-requested source and verified distribution artifacts."""
    release = request()
    if release is None:
        raise ValueError("PR preparation must never publish a release")
    version, source = release
    record = json.loads((output / "release.json").read_text(encoding="utf-8"))
    hashes = record["assets"]
    if (
        _head(root) != source
        or record["schema"] != 1
        or record["version"] != version
        or record["source_sha"] != source
        or not re.fullmatch(r"step[0-9]{4}", str(record["step"]))
        or not re.fullmatch(r"[a-f0-9]{40}", str(record["evidence_sha"]))
        or set(hashes) != {f"cbpf-{version}-py3-none-any.whl", f"cbpf-{version}.tar.gz"}
        or any(_sha256(output / name) != digest for name, digest in hashes.items())
        or (output / "SHA256SUMS").read_text(encoding="utf-8") != _checksums(hashes)
    ):
        raise ValueError("Release artifact identities differ from the qualified preparation")
    notes = release_notes(root, version, True) + (
        f"\nSource: {source}\n\nPrimary qualification: "
        f"{record['step']} at {record['evidence_sha']}\n"
    )
    if (output / "release-notes.md").read_text(encoding="utf-8") != notes:
        raise ValueError("Release notes differ from the qualified source")
    repository = os.environ["GITHUB_REPOSITORY"]
    result = publish_exact_release(
        repository,
        version,
        source,
        os.environ["GH_TOKEN"],
        notes=notes,
    )
    files = [output / name for name in (*hashes, "SHA256SUMS", "release.json")]
    ensure_assets(repository, result.tag, files)
    print(f"Published and verified {result.tag} at {source}: {result.url}", flush=True)


def ensure_assets(repository: str, tag: str, files: list[Path]) -> None:
    """Attach missing assets and reject any conflicting existing asset."""
    expected = {path.name: f"sha256:{_sha256(path)}" for path in files}
    existing = _assets(repository, tag)
    for name in expected.keys() & existing.keys():
        if existing[name] != expected[name]:
            raise ValueError(f"Existing release asset differs: {name}")
    for path in files:
        if path.name in existing:
            continue
        subprocess.run(
            ["gh", "release", "upload", tag, str(path), "--repo", repository],
            check=True,
        )
    final = _assets(repository, tag)
    if any(final.get(name) != digest for name, digest in expected.items()):
        raise ValueError("Published release assets failed digest verification")


def _assets(repository: str, tag: str) -> dict[str, str]:
    data = json.loads(
        subprocess.check_output(
            ["gh", "api", f"repos/{repository}/releases/tags/{tag}"],
            text=True,
        )
    )
    if (
        data.get("tag_name") != tag
        or data.get("draft") is not False
        or data.get("prerelease") is not False
    ):
        raise ValueError("GitHub release is not the expected published Stable release")
    return {asset["name"]: asset.get("digest", "") for asset in data["assets"]}


def _validate_metadata(content: bytes, version: str) -> None:
    metadata = BytesParser().parsebytes(content)
    if (
        metadata["Name"] != "cbpf"
        or metadata["Version"] != version
        or metadata["License-Expression"] != "MIT"
        or "LICENSE" not in (metadata.get_all("License-File") or [])
        or metadata.get_all("Requires-Dist")
    ):
        raise ValueError("Distribution version, license or dependency metadata differs")


def _checksums(hashes: dict[str, str]) -> str:
    return "".join(f"{digest}  {name}\n" for name, digest in sorted(hashes.items()))


def _sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def _head(root: Path) -> str:
    return _git(root, "rev-parse", "HEAD")


if __name__ == "__main__":
    main()
