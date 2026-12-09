"""Retain the history workflow's read/write separation and command contracts."""

import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest
import yaml

from forge_dev_tools.pages import history_update, hosting


@pytest.mark.parametrize("failure", [None, OSError, subprocess.CalledProcessError])
def test_hosting_refresh_is_optional(monkeypatch, capsys, failure):
    command = ["gh", "api", "--method", "POST", "repos/owner/repo/pages/builds"]
    run = Mock()
    if failure is OSError:
        run.side_effect = OSError("gh unavailable")
    elif failure is subprocess.CalledProcessError:
        run.side_effect = subprocess.CalledProcessError(1, command)
    monkeypatch.setattr(hosting.subprocess, "run", run)
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")

    hosting.main()

    run.assert_called_once_with(command, check=True)
    assert ("::warning::" in capsys.readouterr().out) is (failure is not None)


@pytest.mark.parametrize("step", ["", "step0133"])
def test_bootstrap_rejects_nonempty_step(tmp_path, monkeypatch, step):
    publish = Mock(return_value=False)
    monkeypatch.setattr(history_update, "publish_bootstrap", publish)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "history_update",
            "bootstrap",
            "--root",
            str(tmp_path),
            "--repository",
            "owner/repo",
            "--lane",
            "dev",
            "--step",
            step,
        ],
    )
    if step:
        with pytest.raises(SystemExit) as exc:
            history_update.main()
        assert exc.value.code == 2
        publish.assert_not_called()
    else:
        history_update.main()
        publish.assert_called_once_with(tmp_path.resolve(), "dev")


def test_history_workflow_has_single_commands_and_preserves_trust_boundaries():
    root = Path(__file__).resolve().parents[3]
    workflow = yaml.safe_load(
        (root / ".github/workflows/history.yml").read_text(encoding="utf-8")
    )
    jobs = workflow["jobs"]
    assert workflow["permissions"] == {"contents": "read"}
    assert jobs["prepare"]["permissions"] == {"contents": "read"}
    assert jobs["publish"]["needs"] == "prepare"
    assert jobs["publish"]["permissions"] == {
        "contents": "write",
        "pages": "write",
        "actions": "write",
    }
    followup = jobs["publish"]["steps"][-1]
    assert followup["if"] == (
        "inputs.lane == 'dev' && (inputs.step == 'step0134' || inputs.step == 'step0135')"
    )
    assert followup["env"]["STEP"] == (
        "${{ inputs.step == 'step0134' && 'step0135' || 'step0136' }}"
    )
    assert jobs["bootstrap"]["permissions"] == {"contents": "write"}
    assert jobs["verify-history"]["permissions"] == {"contents": "read"}
    for name, job in jobs.items():
        steps = job["steps"]
        commands = [step["run"] for step in steps if "run" in step]
        assert all(len(command.splitlines()) == 1 for command in commands)
        assert sum("source_setup.py" in command for command in commands) == 1
        assert not any("pip install ./modules" in command for command in commands)
        if name != "verify-history":
            assert steps[0]["with"]["ref"] == "${{ github.sha }}"
            assert "github.ref_name == 'main'" in job["if"]
        if name in {"prepare", "verify-history"}:
            assert steps[0]["with"]["persist-credentials"] is False
    bootstrap = jobs["bootstrap"]["steps"][-1]
    assert bootstrap["run"].endswith('--lane "$LANE" --step "$STEP"')
    assert bootstrap["env"]["STEP"] == "${{ inputs.step }}"
    checks = [
        step["run"]
        for step in jobs["verify-history"]["steps"]
        if "history_verify" in step.get("run", "")
    ]
    assert len(checks) == 3
    assert checks[0].endswith("--scratch build/history-proof/main --lane main")
    assert checks[1].endswith("--scratch build/history-proof/dev --lane dev")
    assert checks[2].endswith("--accepted-step step0113")
