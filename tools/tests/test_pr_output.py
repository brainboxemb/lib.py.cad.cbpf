import io
import json
import subprocess
import zipfile
from pathlib import Path

import pytest

from forge_dev_tools.pr_output import (
    PROutput,
    StaleEvidence,
    extract_evidence,
    resolve_claim,
)

REPO = "owner/repo"
SHA = "a" * 40


def test_claim_validation() -> None:
    pr = {
        "number": 7,
        "state": "open",
        "labels": [{"name": "pr-output"}],
        "head": {"repo": {"full_name": REPO}, "sha": SHA},
        "base": {"ref": "dev", "sha": SHA},
    }
    assert resolve_claim(pr, REPO, SHA)["status"] == "claimed"
    assert resolve_claim(pr, REPO, "")["status"] == "waiting"
    pr["head"]["repo"]["full_name"] = "fork/repo"
    assert resolve_claim(pr, REPO, SHA)["status"] == "ineligible"
    pr["head"]["repo"]["full_name"] = REPO
    pr["state"] = "closed"
    assert resolve_claim(pr, REPO, SHA)["status"] == "ineligible"


def test_exclusive_claim(monkeypatch, tmp_path: Path) -> None:
    publisher = PROutput(REPO, tmp_path)
    monkeypatch.setattr(publisher, "_api", lambda *a, **k: [[]])
    assert publisher.claim() == {"status": "unclaimed", "claims": []}
    monkeypatch.setattr(
        publisher,
        "_api",
        lambda *a, **k: [
            [
                {"number": 1, "pull_request": {}},
                {"number": 2, "pull_request": {}},
            ]
        ],
    )
    assert publisher.claim() == {"status": "conflict", "claims": [1, 2]}


def test_evidence_revision_and_path_validation(tmp_path: Path) -> None:
    entries = {
        "summary.json": json.dumps({"source_sha": SHA, "mode": "qualification"}),
        "step0001/manifest.json": json.dumps({"source_sha": SHA}),
        "step0001/tests/unit.xml": "<testsuite/>",
    }
    extract_evidence(_archive(entries), tmp_path, SHA)
    assert (tmp_path / "step0001/tests/unit.xml").is_file()
    with pytest.raises(StaleEvidence):
        extract_evidence(_archive(entries), tmp_path, "b" * 40)
    with pytest.raises(ValueError, match="Unexpected evidence path"):
        extract_evidence(
            _archive({**entries, "step0001/../../outside": "unsafe"}), tmp_path, SHA
        )
    with pytest.raises(ValueError, match="Unexpected evidence path"):
        extract_evidence(
            _archive({**entries, "step0001/.git/config": "unsafe"}), tmp_path, SHA
        )


def test_replacement_isolated_and_claim_guard(monkeypatch, tmp_path: Path) -> None:
    origin = tmp_path / "origin.git"
    root = tmp_path / "source"
    output = tmp_path / "evidence"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(root))
    _git(root, "config", "user.name", "Test")
    _git(root, "config", "user.email", "test@example.invalid")
    (root / "source.txt").write_text("source", encoding="utf-8")
    _git(root, "add", ".")
    _git(root, "commit", "-m", "source")
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "push", "origin", "HEAD:main", "HEAD:build/main", "HEAD:build/dev")
    output.mkdir()
    (output / "owner.json").write_text("first", encoding="utf-8")
    (output / "old.json").touch()
    publisher = PROutput(REPO, root)
    claim = {"status": "claimed", "pr": 1}
    monkeypatch.setattr(publisher, "claim", lambda: claim)
    publisher.replace(output, claim)
    assert _git(origin, "show", "build/pr:owner.json") == "first"
    (output / "old.json").unlink()
    (output / "owner.json").write_text("second", encoding="utf-8")
    publisher.replace(output, claim)
    assert _git(origin, "show", "build/pr:owner.json") == "second"
    assert "old.json" not in _git(origin, "ls-tree", "--name-only", "build/pr")
    for lane in ("main", "dev"):
        assert _git(origin, "show", f"build/{lane}:source.txt") == "source"
    monkeypatch.setattr(publisher, "claim", lambda: {"status": "unclaimed"})
    (output / "owner.json").write_text("rejected", encoding="utf-8")
    with pytest.raises(RuntimeError, match="claim changed"):
        publisher.replace(output, claim)
    assert _git(origin, "show", "build/pr:owner.json") == "second"


def _archive(entries: dict[str, str]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for path, content in entries.items():
            archive.writestr(path, content)
    return buffer.getvalue()


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()
