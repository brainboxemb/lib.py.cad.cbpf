"""Verify the read-only TEST claim and exact evidence selection."""

import io
import json
import subprocess
import zipfile
from pathlib import Path

from forge_dev_tools.pages.inputs.test_evidence import (
    ClaimEvidenceSource,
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
    source = ClaimEvidenceSource(REPO, tmp_path)
    monkeypatch.setattr(source, "_api", lambda *a, **k: [[]])
    assert source.claim() == {"status": "unclaimed", "claims": []}
    monkeypatch.setattr(
        source,
        "_api",
        lambda *a, **k: [
            [
                {"number": 1, "pull_request": {}},
                {"number": 2, "pull_request": {}},
            ]
        ],
    )
    assert source.claim() == {"status": "conflict", "claims": [1, 2]}


def test_collect_uses_matching_completed_evidence(monkeypatch, tmp_path: Path) -> None:
    claim = {"pr": 7, "head_sha": SHA, "merge_sha": SHA}
    source = ClaimEvidenceSource(REPO, tmp_path)

    def run(number, conclusion="success"):
        return {
            "id": number,
            "run_attempt": 1,
            "status": "completed",
            "conclusion": conclusion,
            "head_repository": {"full_name": REPO},
            "pull_requests": [{"number": 7}],
        }

    unrelated = {**run(4), "pull_requests": [{"number": 8}]}
    pending = {**run(3), "status": "in_progress"}

    def api(path, **kwargs):
        if "/workflows/ci.yml/runs?" in path:
            return {"workflow_runs": [unrelated, pending, run(2), run(1, "failure")]}
        if path.endswith("/runs/2/artifacts"):
            return {
                "artifacts": [
                    {
                        "id": 20,
                        "name": "step-evidence",
                        "expired": False,
                        "size_in_bytes": 100,
                    }
                ]
            }
        assert path.endswith("/runs/1/artifacts")
        return {
            "artifacts": [
                {
                    "id": 10,
                    "name": "step-evidence",
                    "expired": False,
                    "size_in_bytes": 100,
                }
            ]
        }

    downloads = []

    def download(command, *, cwd):
        assert cwd == tmp_path
        downloads.append(command[-1])
        revision = SHA if command[-1].endswith("/10/zip") else "b" * 40
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as archive:
            archive.writestr(
                "summary.json",
                json.dumps({"source_sha": revision, "mode": "qualification"}),
            )
            archive.writestr(
                "step0001/manifest.json", json.dumps({"source_sha": revision})
            )
        return stream.getvalue()

    monkeypatch.setattr(source, "_api", api)
    monkeypatch.setattr(subprocess, "check_output", download)
    assert source.collect(claim, tmp_path) == {
        "status": "published",
        "run_id": 1,
        "conclusion": "failure",
    }
    assert downloads == [
        f"repos/{REPO}/actions/artifacts/20/zip",
        f"repos/{REPO}/actions/artifacts/10/zip",
    ]
    assert json.loads((tmp_path / "step0001/manifest.json").read_text()) == {
        "source_sha": SHA
    }


def test_collect_returns_waiting_without_matching_run(
    monkeypatch, tmp_path: Path
) -> None:
    source = ClaimEvidenceSource(REPO, tmp_path)
    monkeypatch.setattr(source, "_api", lambda path: {"workflow_runs": []})
    assert source.collect({"pr": 7, "head_sha": SHA, "merge_sha": SHA}, tmp_path) == {
        "status": "waiting",
        "conclusion": "unavailable",
    }
    assert not list(tmp_path.iterdir())


def test_collect_uses_only_exact_attempt_or_no_product_evidence(
    monkeypatch, tmp_path: Path
) -> None:
    claim = {"pr": 7, "head_sha": SHA, "merge_sha": SHA}
    source = ClaimEvidenceSource(REPO, tmp_path)
    run = {
        "id": 8,
        "run_attempt": 2,
        "status": "completed",
        "conclusion": "success",
        "head_repository": {"full_name": REPO},
        "pull_requests": [{"number": 7}],
    }
    artifacts = [
        {"id": 10, "name": "step-evidence", "expired": False, "size_in_bytes": 100}
    ]

    def api(path, **kwargs):
        if "/workflows/ci.yml/runs?" in path:
            return {"workflow_runs": [run, {**run, "id": 7, "run_attempt": 1}]}
        assert path.endswith("/runs/8/artifacts")
        return {"artifacts": artifacts}

    downloads = []

    def download(command, *, cwd):
        downloads.append(command[-1])
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as archive:
            archive.writestr(
                "summary.json",
                json.dumps({"source_sha": SHA, "mode": "qualification"}),
            )
        return stream.getvalue()

    monkeypatch.setattr(source, "_api", api)
    monkeypatch.setattr(subprocess, "check_output", download)
    assert source.collect(claim, tmp_path)["status"] == "waiting"
    assert not downloads
    artifacts.append({**artifacts[0], "id": 11, "name": "step-evidence-a2"})
    assert source.collect(claim, tmp_path)["run_id"] == 8
    assert downloads == [f"repos/{REPO}/actions/artifacts/11/zip"]
