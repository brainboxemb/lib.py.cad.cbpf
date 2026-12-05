"""Source-only checks for exact native reproduction selection."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

from forge_dev_tools.developer_evidence import validate_output
from forge_dev_tools.native_case import _outcome, _scope

ROOT = Path(__file__).resolve().parents[3]
BOX = "tests/integration/backend/solidcraft/test_adapter_box.py"


def test_scope_and_output_guard(tmp_path):
    assert _scope(ROOT, BOX + "::test_adapter_box_geometry") == "primary"
    for node in (
        BOX,
        "../other.py::test_case",
        "tests/unit/test_box.py::test_box_intent",
    ):
        with pytest.raises(ValueError):
            _scope(ROOT, node)
    with pytest.raises(ValueError):
        validate_output(ROOT, ROOT / "build/step0103")
    with pytest.raises(ValueError):
        validate_output(ROOT, tmp_path)
    validate_output(ROOT, tmp_path / "new")


def test_exact_parameter_case_collection(tmp_path):
    (tmp_path / "test_demo.py").write_text(
        "import pytest\n@pytest.mark.parametrize('n', [1, 2])\n"
        "def test_demo(n): assert n > 0\n"
    )
    env = dict(os.environ)
    env.pop("PYTEST_ADDOPTS", None)
    for node, success in (
        ("test_demo.py::test_demo", False),
        ("test_demo.py::test_demo[1]", True),
    ):
        env["FORGE_DEV_NATIVE_NODE"] = node
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "--collect-only",
                "-q",
                "-p",
                "forge_dev_tools.native_case",
                node,
            ],
            cwd=tmp_path,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert (result.returncode == 0) is success, result.stdout + result.stderr


def test_outcome_does_not_treat_skip_as_native_pass(tmp_path):
    report = tmp_path / "report.xml"
    node = "tests/test_demo.py::test_demo[1]"
    report.write_text(
        '<testsuite><testcase classname="tests.test_demo" name="test_demo[1]">'
        "<skipped/></testcase></testsuite>"
    )
    assert _outcome(report, 0, node)["result"] == "skipped"
    assert _outcome(report, 0, node.replace("[1]", "[2]"))["result"] == (
        "case_identity_mismatch"
    )
    report.write_text("<testsuite><testcase/><testcase/></testsuite>")
    assert _outcome(report, 0, node)["result"] == "case_count_mismatch"
