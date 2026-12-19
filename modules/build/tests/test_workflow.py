"""Test the workflow adapter without starting a CAD runtime."""

import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest
import yaml

from forge_dev_tools import runner, workflow
from forge_dev_tools.selection import RunSelection


@pytest.fixture
def inputs() -> dict[str, str]:
    return {
        "SOURCE_BRANCH": "issue/773",
        "RUN_MODE": "auto-focus",
        "SELECTED_STEP": "",
        "SELECTED_LAYER": "all",
        "RUN_STRATEGY": "default",
    }


@pytest.mark.parametrize(
    ("mode", "flags"),
    [
        ("auto-focus", ["--auto-focus"]),
        ("active-step", ["--active-step"]),
        ("focused", ["--focus"]),
        ("all-steps", ["--all-steps"]),
        ("qualification", []),
    ],
)
def test_qualification_modes(inputs, mode, flags):
    inputs["RUN_MODE"] = mode
    assert workflow.qualification_args(inputs) == ["--branch", "issue/773", *flags]


def test_focused_selection_and_strategy(inputs):
    inputs.update(
        RUN_MODE="focused",
        SELECTED_STEP="step0133",
        SELECTED_LAYER="backend",
        RUN_STRATEGY="continue-on-error",
    )
    assert workflow.qualification_args(inputs) == [
        "--branch",
        "issue/773",
        "--focus",
        "--step",
        "step0133",
        "--layer",
        "backend",
        "--run-strategy",
        "continue-on-error",
    ]


@pytest.mark.parametrize(
    "mode", ["auto-focus", "active-step", "all-steps", "qualification"]
)
@pytest.mark.parametrize(
    ("key", "value"), [("SELECTED_STEP", "step0133"), ("SELECTED_LAYER", "backend")]
)
def test_only_focused_mode_accepts_explicit_selection(inputs, mode, key, value):
    inputs.update(RUN_MODE=mode)
    inputs[key] = value
    with pytest.raises(ValueError, match="requires focused mode"):
        workflow.qualification_args(inputs)


def test_unknown_mode_is_rejected(inputs):
    inputs["RUN_MODE"] = "invalid"
    with pytest.raises(ValueError, match="Invalid qualification mode"):
        workflow.qualification_args(inputs)


def test_runner_failure_remains_a_workflow_failure(inputs, monkeypatch):
    for key, value in inputs.items():
        monkeypatch.setenv(key, value)
    run = Mock(side_effect=subprocess.CalledProcessError(1, ["python"]))
    monkeypatch.setattr(workflow.subprocess, "run", run)
    with pytest.raises(subprocess.CalledProcessError):
        workflow.main()
    run.assert_called_once_with(
        [
            sys.executable,
            "-m",
            "forge_dev_tools",
            "--branch",
            "issue/773",
            "--auto-focus",
        ],
        check=True,
    )


def test_runner_prints_actual_requested_layers(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["forge_dev_tools", "--branch", "issue/773"])
    selection = RunSelection(
        {"step0185": ["static", "unit", "docs"]},
        "fail-fast",
        "automatic draft default",
        "focused",
        "selected",
    )
    monkeypatch.setattr(runner, "select", Mock(return_value=selection))
    monkeypatch.setattr(
        runner.subprocess, "check_output", Mock(return_value="a" * 40)
    )
    execute = Mock(return_value=True)
    monkeypatch.setattr(runner, "run", execute)
    runner.main()
    output = capsys.readouterr().out
    assert "Verification mode: focused; scope: selected" in output
    assert "Requested checks: step0185: static, unit, docs" in output
    execute.assert_called_once_with(Path.cwd(), selection, "a" * 40, "issue/773")


def test_workflow_wiring_has_no_inline_implementation():
    root = Path(__file__).resolve().parents[3]
    action = yaml.safe_load(
        (root / ".github/actions/qualify/action.yml").read_text(encoding="utf-8")
    )
    extended = yaml.safe_load(
        (root / ".github/workflows/extended-models.yml").read_text(encoding="utf-8")
    )
    steps = extended["jobs"]["extended"]["steps"]
    for step in [*action["runs"]["steps"], *steps]:
        if "run" in step:
            assert len(step["run"].splitlines()) == 1
            assert "python -c " not in step["run"]
    assert extended["permissions"] == {"contents": "read"}
    owner, _, identity, source, evidence = steps[:5]
    assert owner["with"]["ref"] == "${{ github.sha }}"
    assert identity["run"].endswith("extended_workflow.py identity")
    assert source["with"]["ref"] == "${{ inputs.source_sha }}"
    assert evidence["with"]["ref"] == "${{ inputs.evidence_sha }}"
    assert all(
        step["with"]["persist-credentials"] is False
        for step in (owner, source, evidence)
    )
    assert evidence["with"]["sparse-checkout-cone-mode"] is False
    assert len(evidence["with"]["sparse-checkout"].splitlines()) == 6
    runtime = next(step for step in steps if "runtime matches" in step.get("name", ""))
    assert runtime["if"] == "always()"
    assert steps[-1]["with"]["path"] == "qualified-source/build/"
    assert steps[-1]["if"] == "always()"
