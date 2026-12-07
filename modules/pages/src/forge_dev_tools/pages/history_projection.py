"""Project one accepted archive step without revisiting historical snapshots."""

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from forge_dev_tools.archive import PARKED_STEPS
from forge_dev_tools.pages.evidence_fetch import evidence_blobs, prefetch_evidence_text
from forge_dev_tools.pages.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource

_SHA = re.compile(r"[0-9a-f]{40}")
_STEP = re.compile(r"step[0-9]{4}")
_GATES = {"static", "unit", "integration", "docs", "backend"}


def project_accepted_step(
    repo: Path,
    repository: str,
    step: str,
    snapshot: str,
    source: str,
    evidence: str,
    output: Path,
) -> dict[str, str]:
    """Generate only the newly archived milestone from exact local Git objects.

    The caller obtains the single accepted tag and immutable source/evidence
    commits from the trusted archive event. This projection has no write
    authority over publication refs.
    """
    if output.exists() or output.is_symlink():
        raise ValueError("History step destination must not exist")
    reader = GitSource(repo)
    validate_accepted_step(reader, repo, step, snapshot, source, evidence)
    # Read the selected step only. Previous history is neither read nor rendered.
    files = set(reader.files(source))
    artifacts = set(evidence_blobs(repo, evidence, step))
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".history-step-", dir=output.parent
    ) as directory:
        staged = Path(directory) / "projection"
        staged.mkdir()
        row = SiteGenerator(reader, repository)._step(
            step, source, evidence, files, artifacts, staged / "content", section=""
        )
        record = {
            "step": step,
            "snapshot": snapshot,
            "source": source,
            "evidence": evidence,
            "row": row,
        }
        (staged / "record.json").write_text(
            json.dumps(record, sort_keys=True, indent=2) + "\n", encoding="utf-8"
        )
        if output.exists() or output.is_symlink():
            raise ValueError("History step destination appeared during projection")
        shutil.move(str(staged), str(output))
    return record


def prefetch_step_evidence(repo: Path, evidence: str, step: str) -> None:
    """Batch-fetch only missing selected-step text, not the historic build corpus."""
    if not _STEP.fullmatch(step):
        raise ValueError("Invalid history evidence selection")
    prefetch_evidence_text(repo, evidence, step)


def validate_accepted_step(
    reader: GitSource,
    repo: Path,
    step: str,
    snapshot: str,
    source: str,
    evidence: str,
) -> None:
    """Verify exact archive identity and all primary acceptance gates."""
    if not _STEP.fullmatch(step) or step in PARKED_STEPS:
        raise ValueError("Invalid accepted history step")
    if any(not _SHA.fullmatch(sha) for sha in (snapshot, source, evidence)):
        raise ValueError("Invalid accepted history identity")
    if any(reader.revision(sha) != sha for sha in (snapshot, source, evidence)):
        raise ValueError("Accepted history input is unavailable")
    if (
        reader.revision(f"refs/tags/snapshot/{step}") != snapshot
        or reader.root_tree(snapshot) != reader.root_tree(source)
        or reader.read(source, "step.txt").strip() != step
    ):
        raise ValueError("Archive snapshot differs from accepted source")
    message = subprocess.check_output(
        ["git", "show", "-s", "--format=%B", snapshot], cwd=repo, text=True
    ).strip()
    if message != f"Archive {step}\n\nAccepted source {source}\nEvidence {evidence}":
        raise ValueError("Archive commit does not bind the exact evidence")

    manifest = json.loads(reader.read(evidence, f"{step}/manifest.json"))
    if (
        manifest.get("step") != step
        or manifest.get("source_sha") != source
        or manifest.get("branch") != "dev"
        or manifest.get("exploratory") is not False
        or manifest.get("result") != "passed"
        or manifest.get("native_scope") != "primary"
        or set(manifest.get("gates", {})) != _GATES
        or set(manifest["gates"].values()) != {"passed"}
    ):
        raise ValueError("Only fully accepted archive evidence may be projected")


def append_record(
    records: dict[str, dict[str, str]],
    record: dict[str, str],
    *,
    contiguous: bool = False,
) -> dict[str, dict[str, str]]:
    """Append an immutable overview row, or accept an identical retry."""
    step = record["step"]
    if (
        set(record) != {"step", "snapshot", "source", "evidence", "row"}
        or not _STEP.fullmatch(step)
        or step in PARKED_STEPS
        or not all(
            _SHA.fullmatch(record[key]) for key in ("snapshot", "source", "evidence")
        )
        or not record["row"]
        or "\n" in record["row"]
    ):
        raise ValueError("Invalid history record")
    if step in records:
        if records[step] != record:
            raise ValueError(f"Existing history identity differs: {step}")
        return records
    if records and step <= max(records):
        raise ValueError("History update must append a new accepted step")
    if contiguous and records:
        number = int(max(records)[4:]) + 1
        while f"step{number:04d}" in PARKED_STEPS:
            number += 1
        if step != f"step{number:04d}":
            raise ValueError("Development history has a missing accepted step")
    return {**records, step: dict(record)}
