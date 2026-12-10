"""Validate pilot command extraction and isolated mutation boundaries."""

from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools import developer_smoke
from forge_dev_tools.developer_smoke import _command, _seed_zero_regression


def test_command_uses_authored_section():
    guide = (
        "## Setup\n\n```sh\npython -m pip install .\n```\n\n"
        "### Targeted feedback\n```sh\npython -m pytest -q 'tests/a b.py'\n```\n"
    )
    assert _command(guide, "Setup") == ["python", "-m", "pip", "install", "."]
    assert _command(guide, "Targeted feedback")[-1] == "tests/a b.py"
    with pytest.raises(ValueError, match="Missing workflow heading"):
        _command(guide, "Verify")


def test_regression_requires_exact_boundary():
    original = b"if dimension <= 0:\n    raise ValueError()\n"
    assert _seed_zero_regression(original) == original.replace(b"<=", b"<")
    for invalid in (b"unrelated", original + original):
        with pytest.raises(ValueError, match="boundary changed"):
            _seed_zero_regression(invalid)


def test_disposable_route_does_not_inherit_launcher_import_paths(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PYTHONPATH", "/launcher/src")
    monkeypatch.setenv("PYTHONHOME", "/launcher")
    monkeypatch.setenv("KEEP_ME", "yes")
    execute = Mock(return_value=Mock(returncode=0))
    monkeypatch.setattr(developer_smoke.subprocess, "run", execute)
    stages: dict = {}
    python = tmp_path / "venv/bin/python"
    developer_smoke._execute(
        tmp_path, tmp_path, python, "setup", ["python", "-m", "pip"], stages
    )
    assert execute.call_args.args[0] == [str(python), "-m", "pip"]
    assert execute.call_args.kwargs["cwd"] == tmp_path
    env = execute.call_args.kwargs["env"]
    assert "PYTHONPATH" not in env
    assert "PYTHONHOME" not in env
    assert env["KEEP_ME"] == "yes"
    assert stages["setup"]["returncode"] == 0


def test_expected_regression_cases_cover_literal_and_symbolic_zero():
    cases = developer_smoke._expected_zero_failures()
    assert len(cases) == 12
    assert "tests.unit.frontend.test_box::test_invalid_dimensions[0-0]" in cases
    assert (
        "tests.unit.ir.test_box_dimensions::test_invalid_dimensions[symbolic-zero-2]"
        in cases
    )
    assert not any("negative" in case for case in cases)


def test_junit_failure_cases_include_module_identity(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    report = tmp_path / "seeded-regression.xml"
    report.write_text(
        '<testsuite tests="2" failures="2">'
        '<testcase classname="tests.unit.frontend.test_box" '
        'name="test_invalid_dimensions[0-0]">'
        '<failure message="DID NOT RAISE"/></testcase>'
        '<testcase classname="tests.unit.ir.test_box_dimensions" '
        'name="test_invalid_dimensions[0-0]">'
        '<failure message="DID NOT RAISE"/></testcase>'
        "</testsuite>",
        encoding="utf-8",
    )
    monkeypatch.setattr(developer_smoke, "_execute", Mock())
    stages: dict = {"seeded-regression": {}}
    result = developer_smoke._run_test(
        tmp_path,
        tmp_path,
        tmp_path / "python",
        ["python", "-m", "pytest"],
        "seeded-regression",
        stages,
        expected=1,
    )
    assert result["tests"] == result["failures"] == 2
    assert result["errors"] == 0
    assert result["failure_cases"] == [
        "tests.unit.frontend.test_box::test_invalid_dimensions[0-0]",
        "tests.unit.ir.test_box_dimensions::test_invalid_dimensions[0-0]",
    ]
    assert result["failure_messages"] == ["DID NOT RAISE", "DID NOT RAISE"]
    assert set(result["failure_cases"]) <= developer_smoke._expected_zero_failures()
