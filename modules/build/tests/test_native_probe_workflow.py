"""The impossible-shell diagnostic must fail with exactly the original exit code."""

import sys
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools import native_probe_workflow


@pytest.mark.parametrize("status", [0, 1, 2, -9])
def test_probe_requires_exact_failure_exit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, status: int
) -> None:
    execute = Mock(return_value=Mock(returncode=status))
    monkeypatch.setattr(native_probe_workflow.subprocess, "run", execute)
    if status == 1:
        native_probe_workflow.reproduce_impossible_shell(tmp_path)
    else:
        with pytest.raises(RuntimeError, match=f"got {status}"):
            native_probe_workflow.reproduce_impossible_shell(tmp_path)
    execute.assert_called_once_with(
        [
            sys.executable,
            "-m",
            "forge_dev_tools.model_probe",
            "modules/build/tests/fixtures/probe_impossible_shell.py",
            "--out",
            "build/developer/impossible-shell",
            "--native",
        ],
        cwd=tmp_path,
        check=False,
    )
