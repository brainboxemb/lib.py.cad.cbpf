"""Bounded read-only extraction of exact qualification evidence."""

import hashlib
import io
import json
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath

MAX_BYTES = 100 * 1024 * 1024
# Bound expansion separately from the compressed archive download.
MAX_UNPACKED_BYTES = 256 * 1024 * 1024


class StaleEvidence(ValueError):
    """The evidence was produced for a different tested revision."""


def plan_digest(plan: dict) -> str:
    """Hash the canonical JSON representation of an exact test plan."""
    data = json.dumps(plan, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return "sha256:" + hashlib.sha256(data.encode("utf-8")).hexdigest()


def step_evidence_name(attempt: int) -> str:
    """Keep the original first-attempt name and distinguish later attempts."""
    if type(attempt) is not int or attempt < 1:
        raise ValueError("Invalid evidence attempt")
    return "step-evidence" if attempt == 1 else f"step-evidence-a{attempt}"


def extract_evidence(
    archive: bytes, output: Path, source: str, *, publication: bool = False
) -> None:
    """Validate archive paths, size and provenance before writing data only."""
    if publication and output.exists() and any(output.iterdir()):
        raise ValueError("Publication evidence destination must be empty")
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        members = bundle.infolist()
        if sum(item.file_size for item in members) > MAX_UNPACKED_BYTES:
            raise ValueError("PR evidence exceeds unpacked size limit.")
        names = set()
        for item in members:
            path = PurePosixPath(item.filename)
            if (
                path.is_absolute()
                or ".." in path.parts
                or "\\" in item.filename
                or any(
                    part.startswith(".") or part != part.strip() for part in path.parts
                )
                or item.filename != path.as_posix() + ("/" if item.is_dir() else "")
                or stat.S_ISLNK(item.external_attr >> 16)
                or item.filename in names
                or not (
                    item.filename == "summary.json"
                    or re.fullmatch(r"step[0-9]{4}/[A-Za-z0-9_./(), -]+", item.filename)
                )
            ):
                raise ValueError(f"Unexpected evidence path: {item.filename}")
            names.add(item.filename)
        if "summary.json" not in names:
            raise StaleEvidence("No qualification summary.")
        summary = json.loads(bundle.read("summary.json"))
        execution = summary["source_sha"]
        if summary["mode"] != "qualification":
            raise StaleEvidence("Different tested revision.")
        if publication:
            adoption = [name for name in names if name.endswith("/adoption.json")]
            if execution != source:
                if len(adoption) != 1 or not re.fullmatch(r"[a-f0-9]{40}", execution):
                    raise StaleEvidence("No exact adopted execution for publication.")
                receipt = json.loads(bundle.read(adoption[0]))
                binding = receipt["binding"]
                if (
                    binding["accepted_sha"] != source
                    or binding["source_sha"] != execution
                    or receipt["validation"]["accepted_source_sha"] != source
                    or receipt["validation"]["execution_source_sha"] != execution
                ):
                    raise StaleEvidence("Different adopted publication source.")
            elif adoption:
                raise StaleEvidence("Unexpected adoption for identical source.")
        elif execution != source:
            raise StaleEvidence("Different tested revision.")
        for name in names:
            if name.endswith("/manifest.json"):
                manifest = json.loads(bundle.read(name))
                if manifest["source_sha"] != execution:
                    raise StaleEvidence("Mixed evidence revisions.")
        for item in members:
            if item.is_dir():
                continue
            target = output / item.filename
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(bundle.read(item))


def run_artifact(
    artifacts: list[dict],
    run: dict,
    name: str,
    *,
    max_bytes: int,
    allow_fork_plan: bool = False,
) -> dict:
    """Bind a named artifact to authenticated workflow-run metadata."""
    matches = [item for item in artifacts if item.get("name") == name]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one {name} artifact")
    artifact = matches[0]
    origin = artifact.get("workflow_run") or {}
    repository = (run.get("repository") or {}).get("id")
    head_repository = (run.get("head_repository") or {}).get("id")
    size = artifact.get("size_in_bytes")
    identifier = artifact.get("id")
    digest = artifact.get("digest")
    if (
        artifact.get("expired") is not False
        or type(identifier) is not int
        or identifier < 1
        or type(size) is not int
        or not 0 < size <= max_bytes
        or not isinstance(digest, str)
        or not re.fullmatch(r"sha256:[a-f0-9]{64}", digest)
        or type(repository) is not int
        or repository < 1
        or type(head_repository) is not int
        or head_repository < 1
        or (
            repository != head_repository
            and not (
                allow_fork_plan
                and run.get("event") == "pull_request"
                and re.fullmatch(r"test-plan-a[1-9][0-9]*", name)
            )
        )
        or origin.get("id") != run["id"]
        or origin.get("repository_id") != repository
        or origin.get("head_repository_id") != head_repository
        or origin.get("head_branch") != run.get("head_branch")
        or not run.get("head_branch")
        or not re.fullmatch(r"[a-f0-9]{40}", run.get("head_sha") or "")
        or origin.get("head_sha") != run.get("head_sha")
    ):
        raise ValueError("Artifact service provenance differs")
    return artifact


def verify_artifact_bytes(artifact: dict, archive: bytes) -> None:
    """Verify the service-provided byte count and digest before parsing."""
    if (
        len(archive) != artifact["size_in_bytes"]
        or "sha256:" + hashlib.sha256(archive).hexdigest() != artifact["digest"]
    ):
        raise ValueError("Artifact byte count or digest differs")


def read_artifact_files(
    artifact: dict, archive: bytes, allowed: set[str], *, max_bytes: int
) -> dict[str, bytes]:
    """Read only permitted, bounded regular file entries without extraction."""
    verify_artifact_bytes(artifact, archive)
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        members = bundle.infolist()
        names = {member.filename for member in members}
        if (
            not names
            or len(names) != len(members)
            or not names <= allowed
            or sum(member.file_size for member in members) > max_bytes
            or any(
                member.is_dir()
                or stat.S_ISLNK(member.external_attr >> 16)
                or member.file_size == 0
                for member in members
            )
        ):
            raise ValueError("Unexpected report artifact contents")
        return {member.filename: bundle.read(member) for member in members}


def read_json_artifact(
    artifact: dict, archive: bytes, filename: str, *, max_bytes: int
) -> dict:
    """Read one bounded JSON file without extracting or executing archive content."""
    files = read_artifact_files(artifact, archive, {filename}, max_bytes=max_bytes)
    value = json.loads(files[filename])
    if not isinstance(value, dict):
        raise ValueError("Expected a JSON object")
    return value
