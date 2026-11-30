"""Interpret JUnit and coverage evidence for human readers."""

import xml.etree.ElementTree as ET
from dataclasses import dataclass


@dataclass(frozen=True)
class TestCase:
    """One observed JUnit test case."""

    name: str
    status: str
    seconds: str
    detail: str


@dataclass(frozen=True)
class TestReport:
    """Observed counts and cases from a JUnit report."""

    tests: int
    failures: int
    errors: int
    skipped: int
    seconds: float
    cases: tuple[TestCase, ...]

    @property
    def passed(self) -> int:
        """Number of successful cases, excluding failures and skips."""
        return self.tests - self.failures - self.errors - self.skipped

    @classmethod
    def parse(cls, xml: str) -> "TestReport":
        """Read leaf suites without double-counting nested suite totals."""
        root = ET.fromstring(xml)
        suites = [s for s in root.iter("testsuite") if s.find("testsuite") is None]
        if not suites:
            raise ValueError("No JUnit test suites")
        totals = dict.fromkeys(("tests", "failures", "errors", "skipped"), 0)
        cases = []
        seconds = 0.0
        for suite in suites:
            for field in totals:
                totals[field] += int(suite.get(field, "0"))
            seconds += float(suite.get("time", "0"))
            for case in suite.findall("testcase"):
                name = ".".join(
                    filter(None, (case.get("classname"), case.get("name")))
                )
                status = "passed"
                detail = ""
                for tag, outcome in (
                    ("error", "error"),
                    ("failure", "failed"),
                    ("skipped", "skipped"),
                ):
                    node = case.find(tag)
                    if node is not None:
                        status = outcome
                        detail = node.text or node.get("message", "")
                        break
                cases.append(TestCase(name, status, case.get("time", "0"), detail))
        report = cls(
            totals["tests"],
            totals["failures"],
            totals["errors"],
            totals["skipped"],
            seconds,
            tuple(cases),
        )
        if report.passed < 0:
            raise ValueError("Inconsistent JUnit totals")
        return report


def coverage_percent(xml: str) -> str:
    """Read the recorded line coverage, without estimating missing data."""
    root = ET.fromstring(xml)
    rate = root.get("line-rate")
    if rate is None:
        return "Unavailable"
    value = float(rate)
    if not 0 <= value <= 1:
        raise ValueError("Invalid line coverage rate")
    return f"{100 * value:.1f}%"
