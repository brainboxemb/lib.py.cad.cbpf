from forge_dev_tools.pages.test_reports import TestReport as JUnitReport
from forge_dev_tools.pages.test_reports import coverage_percent


def test_junit_totals() -> None:
    report = JUnitReport.parse(
        '<testsuites><testsuite tests="4" failures="1" errors="1" skipped="1" time="1.5">'
        '<testcase classname="a" name="success" time="0.1"/>'
        '<testcase name="fail"><failure>actual failure</failure></testcase>'
        '<testcase name="error"><error>setup error</error></testcase>'
        '<testcase name="skip"><skipped message="not configured"/></testcase>'
        "</testsuite></testsuites>"
    )
    assert report.passed == 1
    assert report.failures == report.errors == report.skipped == 1
    assert report.seconds == 1.5
    assert [case.status for case in report.cases] == [
        "passed",
        "failed",
        "error",
        "skipped",
    ]
    assert report.cases[1].detail == "actual failure"


def test_coverage() -> None:
    assert coverage_percent('<coverage line-rate="0.925"/>') == "92.5%"
    assert coverage_percent("<coverage/>") == "Unavailable"
