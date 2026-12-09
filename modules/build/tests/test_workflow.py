"""Test the workflow adapter without starting a CAD runtime."""

import subprocess
import sys
from unittest.mock import Mock

import pytest

from forge_dev_tools import workflow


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


@pytest.mark.parametrize("mode", ["auto-focus", "active-step", "all-steps", "qualification"])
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
