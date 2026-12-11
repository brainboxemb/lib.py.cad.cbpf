"""Retain the history workflow's read/write separation and command contracts."""

import json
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
    inventory = Mock(return_value=json.dumps(_tree(100)))
    monkeypatch.setattr(hosting.subprocess, "check_output", inventory)
    if failure is OSError:
        run.side_effect = OSError("gh unavailable")
    elif failure is subprocess.CalledProcessError:
        run.side_effect = subprocess.CalledProcessError(1, command)
    monkeypatch.setattr(hosting.subprocess, "run", run)
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")

    hosting.main()

    inventory.assert_called_once_with(
        ["gh", "api", "repos/owner/repo/git/trees/gh-pages?recursive=1"], text=True
    )
    run.assert_called_once_with(command, check=True)
    output = capsys.readouterr().out
    assert ("::warning::" in output) is (failure is not None)
    assert ("deployment success is not verified" in output) is (failure is None)


@pytest.mark.parametrize(
    ("size", "warn", "requested"),
    [
        (900_000_000, False, True),
        (900_000_001, True, True),
        (1_000_000_000, True, True),
        (1_000_000_001, True, False),
    ],
)
def test_hosting_capacity_thresholds(monkeypatch, capsys, size, warn, requested):
    inventory = Mock(return_value=json.dumps(_tree(size)))
    run = Mock()
    monkeypatch.setattr(hosting.subprocess, "check_output", inventory)
    monkeypatch.setattr(hosting.subprocess, "run", run)

    hosting.request_hosting_refresh("owner/repo")

    assert run.called is requested
    assert ("::warning::" in capsys.readouterr().out) is warn


def test_hosting_capacity_counts_every_published_path():
    inventory = _tree(10)
    inventory["tree"].extend(
        [
            {"path": "dev", "mode": "040000", "type": "tree"},
            _file("history/step0001/index.html", 20),
            _file("steps/step0001/index.html", 2),
            _file("dev/index.html", 30),
            _file("dev/history/step0001/index.html", 20),
            _file("dev/steps/step0001/index.html", 2),
            _file("test/index.html", 40),
            _file("pr/index.html", 3),
        ]
    )
    assert hosting._measure_tree(inventory) == (
        127,
        8,
        {"main": 10, "main history": 22, "dev": 30, "dev history": 22, "test": 43},
    )


def _file(path, size):
    return {
        "path": path,
        "type": "blob",
        "mode": "100644",
        "sha": "b" * 40,
        "size": size,
    }


def _tree(size):
    return {"sha": "a" * 40, "truncated": False, "tree": [_file("index.html", size)]}


@pytest.mark.parametrize(
    "inventory",
    [
        {"truncated": True, "tree": [], "sha": "a" * 40},
        {"truncated": False, "tree": [], "sha": "a" * 40},
        {**_tree(10), "sha": ""},
        {**_tree(10), "tree": [_file("index.html", 10)] * 2},
        _tree(-1),
        _tree(True),
        _tree(None),
        {**_tree(10), "tree": [{"path": "index.html", "type": "commit"}]},
    ],
)
def test_hosting_rejects_unverifiable_capacity(monkeypatch, capsys, inventory):
    run = Mock()
    monkeypatch.setattr(
        hosting.subprocess, "check_output", Mock(return_value=json.dumps(inventory))
    )
    monkeypatch.setattr(hosting.subprocess, "run", run)

    hosting.request_hosting_refresh("owner/repo")

    run.assert_not_called()
    assert "refresh not requested" in capsys.readouterr().out


@pytest.mark.parametrize("failure", [OSError, subprocess.CalledProcessError])
def test_hosting_inventory_failure_is_optional(monkeypatch, capsys, failure):
    error = OSError() if failure is OSError else subprocess.CalledProcessError(1, "gh")
    run = Mock()
    monkeypatch.setattr(hosting.subprocess, "check_output", Mock(side_effect=error))
    monkeypatch.setattr(hosting.subprocess, "run", run)

    hosting.request_hosting_refresh("owner/repo")

    run.assert_not_called()
    assert "refresh not requested" in capsys.readouterr().out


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
    assert "issue/936-pages-footprint" not in json.dumps(workflow)
    assert workflow["permissions"] == {"contents": "read"}
    assert jobs["prepare"]["permissions"] == {"contents": "read"}
    assert jobs["publish"]["needs"] == "prepare"
    assert jobs["publish"]["permissions"] == {
        "contents": "write",
        "pages": "write",
    }
    assert not any(
        "gh workflow run" in step.get("run", "") for step in jobs["publish"]["steps"]
    )
    assert jobs["bootstrap"]["permissions"] == {"contents": "write"}
    assert jobs["verify-history"]["permissions"] == {"contents": "read"}
    for name, job in jobs.items():
        steps = job["steps"]
        commands = [step["run"] for step in steps if "run" in step]
        assert all(len(command.splitlines()) == 1 for command in commands)
        assert not any("pip install ./modules" in command for command in commands)
        if name == "verify-history-browser":
            assert job["permissions"] == {"contents": "read"}
            assert job["needs"] == "verify-history"
            assert steps[0]["with"]["persist-credentials"] is False
            assert not any("source_setup.py" in command for command in commands)
            continue
        assert sum("source_setup.py" in command for command in commands) == 1
        if name == "verify-history-corpus":
            assert job["permissions"] == {"contents": "read"}
            assert steps[0]["with"]["persist-credentials"] is False
            assert job["if"] == (
                "github.event_name == 'workflow_dispatch' && "
                "inputs.mode == 'validate' && inputs.step == 'capacity-all'"
            )
            continue
        if name == "verify-history-gzip-candidate":
            assert job["permissions"] == {"contents": "read"}
            assert steps[0]["with"]["persist-credentials"] is False
            assert job["if"] == (
                "github.event_name == 'workflow_dispatch' && "
                "inputs.mode == 'validate' && inputs.step == 'storage-all'"
            )
            continue
        if name == "verify-history-inline-candidate":
            assert job["permissions"] == {"contents": "read"}
            assert steps[0]["with"]["persist-credentials"] is False
            assert job["if"] == (
                "github.event_name == 'workflow_dispatch' && "
                "inputs.mode == 'validate' && inputs.step == 'storage-inline-all'"
            )
            continue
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
    assert len(checks) == 7
    assert checks[0].endswith("--scratch build/history-proof/main --lane main")
    assert checks[1].endswith("--scratch build/history-proof/dev --lane dev")
    assert checks[2].endswith("--accepted-step step0113")
    assert checks[3].endswith("--legacy-step step0040")
    assert checks[4].endswith("--source-only-step step0040")
    assert checks[5].endswith("--shared-step step0137")
    assert checks[6].endswith("--shared-step all")
    capacity = [
        step["run"]
        for step in jobs["verify-history"]["steps"]
        if "history_capacity" in step.get("run", "")
    ]
    assert len(capacity) == 1
    assert capacity[0].endswith("--output build/history-capacity")
    bulk = jobs["verify-history"]["steps"][-3]
    assert "github.event_name == 'workflow_dispatch'" in bulk["if"]
    assert "inputs.mode == 'validate'" in bulk["if"]
    assert "inputs.step == 'shared-all'" in bulk["if"]
