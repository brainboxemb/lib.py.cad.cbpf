"""Ensure Pages previews never substitute evidence from another attempt."""

import json
import subprocess
from pathlib import Path
from unittest.mock import patch

from forge_dev_tools.pages.workflow import preview


def test_preview_uses_exact_parent_attempt(monkeypatch, tmp_path: Path):
    sha = "a" * 40
    repository = "owner/repo"
    monkeypatch.setenv("PARENT_RUN", "123:2")
    monkeypatch.setenv("PR_HEAD_SHA", sha)
    metadata = {
        "id": 123,
        "run_attempt": 2,
        "path": ".github/workflows/ci.yml",
        "head_sha": sha,
        "head_repository": {"full_name": repository},
        "event": "pull_request",
        "status": "completed",
    }
    with (
        patch.object(
            subprocess, "check_output", side_effect=lambda *a, **k: json.dumps(metadata)
        ),
        patch.object(subprocess, "run") as download,
        patch.object(preview, "step_name", return_value="step0185"),
    ):
        download.return_value.returncode = 0
        args = preview._candidate_evidence(tmp_path, repository, tmp_path)
        assert args == ["--evidence", str(tmp_path / "step0185"), "--run-id", "123"]
        assert download.call_args.args[0] == [
            "gh",
            "run",
            "download",
            "123",
            "--repo",
            repository,
            "--name",
            "step-evidence-a2",
            "--dir",
            str(tmp_path),
        ]
        download.reset_mock()
        metadata["run_attempt"] = 3
        assert preview._candidate_evidence(tmp_path, repository, tmp_path) == []
        download.assert_not_called()
        metadata["run_attempt"] = 2
        download.return_value.returncode = 1
        assert preview._candidate_evidence(tmp_path, repository, tmp_path) == []
        assert download.call_count == 1
