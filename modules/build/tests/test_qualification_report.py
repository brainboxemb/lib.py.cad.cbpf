"""Verify the qualification report reads evidence without altering it."""

import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest

from forge_dev_tools.qualification_report import (
    installed_dependencies,
    native_batch_summary,
    slowest_tests,
    write_job_summary,
)


def test_slowest_tests_ranks_actual_testcases_across_reports(tmp_path: Path) -> None:
    tests = tmp_path / "tests"
    tests.mkdir()
    for layer, durations in (("unit", range(1, 21)), ("backend", range(21, 26))):
        suite = ET.Element("testsuite")
        for duration in durations:
            ET.SubElement(
                suite,
                "testcase",
                classname=f"tests.{layer}",
                name=f"test_{duration}",
                time=str(duration),
            )
        ET.ElementTree(suite).write(tests / f"{layer}.xml", encoding="utf-8")
    (tests / "coverage.xml").write_text(
        '<testcase classname="ignored" name="coverage" time="900"/>'
    )
    (tests / "broken.xml").write_text("<not-closed")
    rows = slowest_tests(tmp_path)
    assert len(rows) == 20
    assert [row["duration_seconds"] for row in rows] == list(range(25, 5, -1))
    assert rows[0] == {
        "layer": "backend",
        "test": "tests.backend::test_25",
        "duration_seconds": 25.0,
    }
    assert rows[-1]["test"] == "tests.unit::test_6"


def test_report_reads_only_retained_dependency_and_runtime_fields(tmp_path: Path):
    assert installed_dependencies(tmp_path) == []
    assert native_batch_summary(tmp_path) == {}
    logs = tmp_path / "logs"
    logs.mkdir()
    (logs / "versions.log").write_text("command header\ncbpf==1.0\npytest==8.3.5\n")
    assert installed_dependencies(tmp_path) == ["cbpf==1.0", "pytest==8.3.5"]
    expected = {
        "mode": "batch",
        "batch_container_starts": 3,
        "container_start_seconds": 1.5,
        "observed_cli_launches": 8,
        "completed_cli_launches_by_role": {"test": 8},
        "completed_cli_seconds": 4.5,
        "isolated_session_container_starts": 0,
        "duration_seconds": 6.0,
    }
    path = tmp_path / "runtime-batch.json"
    original = json.dumps({**expected, "raw_exchanges": ["not in summary"]})
    path.write_text(original)
    assert native_batch_summary(tmp_path) == expected
    assert path.read_text() == original


@pytest.mark.parametrize("adopted", [False, True])
def test_summary_appends_without_rewriting_original_evidence(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    adopted: bool,
) -> None:
    destination = tmp_path / "summary.md"
    destination.write_text("Existing job output\n", encoding="utf-8")
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(destination))
    summary = {
        "mode": "qualification",
        "result": "passed",
        "run_strategy": "continue-on-error",
        "strategy_source": "default",
        "duration_seconds": 10.1,
        "steps": [
            {
                "step": "step0133",
                "layer_status": {"backend": "passed"},
                "result": "passed",
            }
        ],
    }
    original = json.dumps(summary)
    receipt = {
        "run_id": 41,
        "validation_seconds": 2.3,
        "execution_source_sha": "a" * 40,
        "accepted_source_sha": "b" * 40,
    }
    write_job_summary(summary, reuse=receipt if adopted else None)
    observed = capsys.readouterr().out
    assert destination.read_text() == "Existing job output\n" + observed
    assert "| step0133 | not_applicable | not_applicable |" in observed
    if adopted:
        assert "Adopted qualification from run 41." in observed
        assert "Original execution: " + "a" * 40 in observed
        assert "Accepted source: " + "b" * 40 in observed
    else:
        assert "Adopted qualification" not in observed
    assert json.dumps(summary) == original
