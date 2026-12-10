# Change 0399 — Developer workflow pilot test identities

Issue: [#913](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/913). Promotion: #909 / #912.

## Problem and scope

The source-only developer workflow pilot failed in run 48628491892 after the Box and BoxIR dimension tests were split into separate modules. Both modules detected the deliberately introduced zero-dimension regression, producing twelve failures with six repeated case names. The pilot still expected the old parameter IDs ending in `-Box` and `-BoxIR`. Its comparison must identify each failure by its JUnit class and test name, rather than expecting the removed owner parameter.

## Plan and acceptance

1. Preserve exact baseline and restored test counts, the twelve expected failures, the required `DID NOT RAISE` messages and the rejection of unexpected cases and errors.
2. Use the complete JUnit module/class name and case name together. Cover both modules, all three dimensions and literal/symbolic zero. Keep the existing product tests and their independent assertions unchanged.
3. Add a focused unit test that parses a JUnit report containing identical case names in different modules. Verify that both cases are retained distinctly. Check the full developer source-route pilot in CI, including the deliberate regression and restored source, and the ordinary current-head qualification.
4. Review the exact DEV integration and permanent evidence before refreshing the promotion resolution tree. Preserve the active milestone and accepted snapshots. No new public API, CAD behavior, workflow, qualification gate or test framework.

Dependencies: existing split Box tests, developer guide commands, and current DEV S0137. This is a tooling bug fix within stable-promotion preparation, not a new numbered step.
