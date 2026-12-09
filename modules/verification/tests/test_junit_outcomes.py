"""Verify the split pytest failure/teardown report without CAD."""

import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from forge_dev_tools.verification_links import (
    _junit_results,
    collect_results,
    declarations,
)

SHA = "a" * 40


def test_failed_call_and_teardown_preserve_both_causes(tmp_path: Path) -> None:
    (tmp_path / "tests").mkdir()
    (tmp_path / "docs/dhf/specifications").mkdir(parents=True)
    (tmp_path / "step.txt").write_text("step0101\n")
    (tmp_path / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\nmarkers = ["verifies: verification"]\n'
    )
    (tmp_path / "tests/test_case.py").write_text(
        "import os\n"
        "from pathlib import Path\n"
        "import pytest\n"
        "from forge_dev_tools.verification_artifacts import record_native_workspace\n"
        "@pytest.fixture\n"
        "def broken_teardown():\n"
        "    yield\n"
        "    raise RuntimeError('teardown cause')\n"
        "def emit_and_fail(name):\n"
        "    folder = Path(os.environ['FORGE_EVIDENCE']) / 'examples' / name\n"
        "    folder.mkdir(parents=True)\n"
        "    record_native_workspace(folder)\n"
        "    (folder / 'wire.json').write_text("
        "'[{\"request\":{\"jsonrpc\":\"2.0\",\"id\":1}}]')\n"
        "    assert False, 'call cause'\n"
        '@pytest.mark.verifies("VER-BOX", id="TEST-BOX")\n'
        "def test_marked(broken_teardown): emit_and_fail('marked')\n"
        "def test_unmarked(broken_teardown): emit_and_fail('unmarked')\n"
    )
    output = tmp_path / "out"
    xml = output / "tests/backend.xml"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.verification_collection",
            "tests",
            "-q",
            f"--junitxml={xml}",
        ],
        cwd=tmp_path,
        env={
            **os.environ,
            "FORGE_STEP": str(tmp_path),
            "FORGE_EVIDENCE": str(output),
            "FORGE_VERIFICATION_SOURCE": SHA,
            "FORGE_NATIVE_SCOPE": "primary",
        },
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == pytest.ExitCode.TESTS_FAILED
    original = xml.read_bytes()
    for name in ("test_marked", "test_unmarked"):
        records = [
            case
            for case in ET.fromstring(original).iter("testcase")
            if case.get("name") == name
        ]
        assert len(records) == 2
        failure = records[0].find("failure")
        error = records[1].find("error")
        assert failure is not None and "call cause" in failure.get("message", "")
        assert error is not None and "teardown cause" in error.get("message", "")

    report = collect_results(
        tmp_path,
        output,
        declarations(tmp_path, {"VER-BOX"}),
        source_sha=SHA,
        exploratory=True,
        source_clean=True,
        native_scope="primary",
    )
    (marked,) = report["tests"][0]["cases"]
    (unmarked,) = report["diagnostic_cases"]
    for case, name in ((marked, "marked"), (unmarked, "unmarked")):
        assert case["status"] == "error"
        assert case["nodeid"] == f"tests/test_case.py::test_{name}"
        assert case["report"] == "tests/backend.xml"
        assert case["artifacts"][0]["path"] == f"examples/{name}/wire.json"
    assert xml.read_bytes() == original


@pytest.mark.parametrize(
    "records",
    [
        ("", ""),
        ("<failure/>", "<failure/>"),
        ("<failure/>", '<error message="failed on setup with cause"/>'),
        ("<failure/>", '<error message="other error"/>'),
        ("<failure/>", '<error message="failed on teardown with cause"/>', ""),
        ("<failure/>", '<error message="failed on teardown with cause"/><failure/>'),
        ('<error message="failed on teardown with cause"/>', "<failure/>"),
    ],
)
def test_other_duplicate_junit_records_are_rejected(
    tmp_path: Path, records: tuple[str, ...]
) -> None:
    xml = tmp_path / "report.xml"
    xml.write_text(
        "<testsuite>"
        + "".join(_case(record) for record in records)
        + "</testsuite>"
    )
    with pytest.raises(ValueError, match="Ambiguous JUnit"):
        _junit_results(xml, {"test_case::test_model"})


def test_duplicate_across_suites_is_rejected(tmp_path: Path) -> None:
    xml = tmp_path / "report.xml"
    xml.write_text(
        "<testsuites><testsuite>"
        + _case("<failure/>")
        + "</testsuite><testsuite>"
        + _case('<error message="failed on teardown with cause"/>')
        + "</testsuite></testsuites>"
    )
    with pytest.raises(ValueError, match="Ambiguous JUnit"):
        _junit_results(xml, {"test_case::test_model"})


def _case(body: str) -> str:
    return f'<testcase classname="test_case" name="test_model">{body}</testcase>'
