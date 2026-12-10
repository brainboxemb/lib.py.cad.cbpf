# Change 0379 — I042 qualification report readability

Issue [#851](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/851), #374 P1. Baseline DEV `1484efd9`. This is a reporting correction, not a performance optimization.

## Problem and design

The existing qualification manifest already records the twenty longest reported JUnit case durations. The job summary does not display them. Its CAD batch duration is also labeled as session wall time, although the parallel batch includes collection, worker execution and evidence merging.

Use the existing report writer and retained fields. Add a table of exact case identities, report names and seconds in recorded order. Escape Markdown table separators. Explain that case times are not additive wall time. Use accurate CAD batch wording; retain the original execution versus validation distinction for reused evidence. Historical reports lacking the optional rows remain readable.

No new report, schema, runtime command, test selection, gate, test framework or qualification phase. Preserve all test assertions, current evidence and accepted snapshots.

## Work and acceptance

1. Review the existing manifest and report writer; verify actual timing sources.
2. Update the existing writer and existing report test. Preserve fresh and adopted evidence coverage, verify optional historical data, exact case identities and escaped table separators.
3. Run the existing independent build checks and exact full Ready qualification. Check the actual summary, compare test inventory and outcomes, and use the governed DEV merge only when eligible.
4. Record the observed result separately from the I041 documentation work. Do not claim a performance improvement.

The full-primary performance target remains 120 seconds. See #851 for the measured critical path of Ready run 48393512897; no new performance experiment is part of this change.

## Accepted result

[PR #852](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/852) merged at `1a1a0795`. Independent build owner 392 tests passed. Ready [48496718984](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48496718984) passed all five layers and displayed the twenty measured cases. Permanent 48497675795 adopted the original execution (build `e0ff210b`, 28.945 s validation, zero executions); Extended 48497909444 passed. All eight JUnit report identities and outcomes matched the preceding build exactly: 2,934 cases. The full manifest elapsed time was 229.629 s (backend 151.434 s); job summary 230.5 s. No speedup is claimed. Issue #851 closed.
