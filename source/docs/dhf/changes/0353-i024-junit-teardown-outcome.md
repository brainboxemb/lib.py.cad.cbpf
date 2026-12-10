# Change 0353 — Preserve failed test evidence after a teardown error

Issue #767, parent #374, S134 #752. Baseline DEV 39417edc.
No product change or modeling milestone.

## Problem

Run 48288904640 reported a failed SolidCraft test call and a fixture
teardown error for the same node. Pytest xunit2 emitted two testcase
elements. The verification collector rejected the second element as
ambiguous and interrupted the qualification failure report.

## Decision and impact

Recognize only pytest's split failure followed by an explicitly labelled
teardown error for the same identity within the same suite. Retain one
nonpassing case with status error (existing precedence), and retain the
unchanged JUnit report containing both causes. Continue rejecting all
other duplicate outcomes, including across suites or workers. The
existing qualification failure and successful-result acceptance rules
remain unchanged. No additional report schema or test runner.

## Work and acceptance

1. Reproduce the two-record XML with actual pytest, without SolidCraft.
2. Correct the existing verification collector, not the test execution.
3. Prove marked and unmarked trace-bearing cases retain both causes and
   their exact report and artifact links; verify unsupported duplicates
   remain errors, and the original XML is unchanged.
4. Run independent affected module checks and primary draft feedback.
   Integrate at the coordinated S134 / I020–I023 boundary; no historical
   evidence or product changes.
