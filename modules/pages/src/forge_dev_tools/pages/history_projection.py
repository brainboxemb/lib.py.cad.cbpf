"""Project one accepted archive step without revisiting historical snapshots."""

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from forge_dev_tools.archive import INVESTIGATIONS, PARKED_STEPS, validate_investigation
from forge_dev_tools.pages.evidence_fetch import evidence_blobs, prefetch_evidence_text
from forge_dev_tools.pages.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.markdown import write_page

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


def investigation_row(step: str) -> str:
    """Describe archived research without asserting software qualification."""
    status = INVESTIGATIONS[step].status.capitalize()
    return f"{status} closure | Not qualified | — | — | —"


def project_investigation_step(
    repo: Path,
    repository: str,
    step: str,
    snapshot: str,
    source: str,
    evidence: str,
    output: Path,
) -> dict[str, str]:
    """Project the exact closure and retained original exploratory artifacts."""
    if output.exists() or output.is_symlink() or step not in INVESTIGATIONS:
        raise ValueError("Invalid investigation projection")
    record = INVESTIGATIONS[step]
    reader = GitSource(repo)
    if (
        reader.revision(f"refs/tags/snapshot/{step}") != snapshot
        or source != record.source
        or validate_investigation(repo, step, snapshot) != evidence
    ):
        raise ValueError("Investigation projection identity differs")
    root = f"https://github.com/{repository}"
    lines = [
        f"**{record.status.capitalize()} closure — not qualified software.**",
        "",
        "This is the original historical closure, not an accepted software milestone.",
        "The original source tree and active step marker have not been changed.",
        "",
        f"- [Integrated closure source]({root}/commit/{source}): `{source}`",
        f"- [Immutable archive]({root}/commit/{snapshot}): `{snapshot}`",
        f"- [Retained evidence]({root}/tree/{evidence}): `{evidence}`",
        "",
        "## Original research evidence",
        "",
        "| Run | Result | Tested checkout | Original artifact |",
        "| --- | --- | --- | --- |",
    ]
    for item in record.artifacts:
        filename = f"run-{item.run}-artifact-{item.artifact}.zip"
        lines.append(
            f"| [Run {item.run}]({root}/actions/runs/{item.run}) | {item.result} | "
            f"[{item.checkout[:12]}]({root}/commit/{item.checkout}) | "
            f"[ZIP {item.artifact}]({root}/blob/{evidence}/{filename}) |"
        )
    lines.extend(
        [
            "",
            "All retained ZIP digests were verified against the original evidence.",
            "Focused passes and failed/incomplete runs are not primary qualification.",
        ]
    )
    row = {
        "step": step,
        "snapshot": snapshot,
        "source": source,
        "evidence": evidence,
        "row": investigation_row(step),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".history-investigation-", dir=output.parent
    ) as directory:
        staged = Path(directory) / "projection"
        write_page(
            staged / "content" / step / "_index.md",
            f"{step} — {record.status.capitalize()} closure",
            "\n".join(lines),
        )
        (staged / "record.json").write_text(
            json.dumps(row, sort_keys=True, indent=2) + "\n", encoding="utf-8"
        )
        if output.exists() or output.is_symlink():
            raise ValueError("History step destination appeared during projection")
        shutil.move(str(staged), str(output))
    return row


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
    if not _STEP.fullmatch(step) or step in PARKED_STEPS or step in INVESTIGATIONS:
        raise ValueError("Invalid accepted history step")
    if any(not _SHA.fullmatch(sha) for sha in (snapshot, source, evidence)):
        raise ValueError("Invalid accepted history identity")
    if any(reader.revision(sha) != sha for sha in (snapshot, source, evidence)):
        raise ValueError("Accepted history input is unavailable")
    if (
        reader.revision(f"refs/tags/snapshot/{step}") != snapshot
        or reader.root_tree(snapshot) != reader.root_tree(source)
        or reader.active_step(source) != step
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
    if step in INVESTIGATIONS and (
        record["source"] != INVESTIGATIONS[step].source
        or record["row"] != investigation_row(step)
    ):
        raise ValueError("Investigation history must not claim qualification")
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


def fill_records(
    records: dict[str, dict[str, str]], additions: list[dict[str, str]]
) -> dict[str, dict[str, str]]:
    """Fill stable history gaps without changing any published record."""
    updated = dict(records)
    for record in additions:
        append_record({}, record)
        step = record["step"]
        if step in updated and updated[step] != record:
            raise ValueError(f"Existing history identity differs: {step}")
        updated[step] = dict(record)
    return records if updated == records else updated
