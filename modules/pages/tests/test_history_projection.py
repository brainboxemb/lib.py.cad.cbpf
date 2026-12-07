"""Prove incremental history input identity and single-step projection."""

import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages.history_projection import (
    append_record,
    project_accepted_step,
)


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def _commit(repo: Path, files: dict[str, str]) -> str:
    for name, content in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", "test input")
    return _git(repo, "rev-parse", "HEAD")


def _archive(repo: Path, step: str) -> tuple[str, str, str]:
    source = _commit(repo, {"step.txt": step, "README.md": f"# {step} - Example"})
    manifest = {
        "step": step,
        "source_sha": source,
        "branch": "dev",
        "exploratory": False,
        "result": "passed",
        "native_scope": "primary",
        "gates": dict.fromkeys(
            ("static", "unit", "integration", "docs", "backend"), "passed"
        ),
    }
    evidence = _commit(repo, {f"{step}/manifest.json": json.dumps(manifest)})
    tree = _git(repo, "rev-parse", f"{source}^{{tree}}")
    snapshot = _git(
        repo,
        "commit-tree",
        tree,
        "-p",
        source,
        "-m",
        f"Archive {step}\n\nAccepted source {source}\nEvidence {evidence}",
    )
    _git(repo, "tag", f"snapshot/{step}", snapshot)
    return snapshot, source, evidence


def test_only_new_step_is_projected_and_old_record_is_immutable(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    first = _archive(repo, "step0113")
    second = _archive(repo, "step0114")
    # The current checkout contains both evidence manifests.
    old = project_accepted_step(
        repo, "owner/repo", "step0113", *first, tmp_path / "first"
    )
    new = project_accepted_step(
        repo, "owner/repo", "step0114", *second, tmp_path / "second"
    )
    output = tmp_path / "second"
    assert [path.name for path in (output / "content").iterdir()] == ["step0114"]
    page = (output / "content/step0114/_index.md").read_text()
    assert second[1] in page and second[2] in page
    assert "step0113" not in page
    assert json.loads((output / "record.json").read_text()) == new
    initial = append_record({}, old)
    final = append_record(initial, new)
    assert final["step0113"] == initial["step0113"]
    assert set(initial) == {"step0113"}
    assert append_record(final, new) is final
    with pytest.raises(ValueError, match="Existing history identity differs"):
        append_record(final, {**old, "evidence": second[2]})
    with pytest.raises(ValueError, match="does not bind"):
        project_accepted_step(
            repo,
            "owner/repo",
            "step0113",
            first[0],
            first[1],
            second[2],
            tmp_path / "wrong-evidence",
        )
    assert not (tmp_path / "wrong-evidence").exists()


def test_development_history_cannot_skip_accepted_steps():
    def record(step):
        return {
            "step": step,
            "snapshot": "a" * 40,
            "source": "b" * 40,
            "evidence": "c" * 40,
            "row": "Scope | passed | 1 | 0 | 0",
        }

    prior = {"step0113": record("step0113")}
    with pytest.raises(ValueError, match="missing accepted step"):
        append_record(prior, record("step0115"), contiguous=True)
    assert "step0115" in append_record(prior, record("step0115"))
    parked = {"step0090": record("step0090")}
    assert "step0092" in append_record(parked, record("step0092"), contiguous=True)
