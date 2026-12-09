# Change 0361 — Qualification responsibilities

Issue #792; parent #374. Baseline DEV e62b46ba. Independent of I030/I031.

## Audit and design

The active runner is 1439 lines, including a 490-line block constructing
the check graph, its package and source paths, and its API test selection.
A separate block reads measured reports and formats the job summary.
These responsibilities are distinct from running checks, accepting
qualification reuse, and orchestrating one selected step. The Pages
generator (88,693 bytes) and merge policy (40,988 bytes) also warrant
review; size alone does not establish a defect or justify splitting.

Extract check planning and report presentation into two modules of the
existing build owner. Move function bodies unchanged wherever possible,
rename only the moved entry points to describe their responsibilities,
and update direct callers and tests. Retain the same runner CLI, package
installation, check graph, ordered layers, interpreter paths, evidence
fields, summary text and original/adopted result identity. Keep the
common check execution module as-is. Do not introduce new distribution
dependencies, forwarding wrappers, or performance claims.

## Ordered acceptance

1. Preserve exact planning and report logic and redirect direct callers.
   Keep current and historical layout branches; public runner entry
   points main/run/run_step and historical runner invocation unchanged.
2. Run existing check graph, test-layout, reuse and summary tests. Add
   focused report tests for ranking actual JUnit durations, dependency
   and runtime summaries and append-only Markdown output.
3. Compare the moved functions against the pinned source by normalized
   names; exercise the original and new check plans on representative
   current and legacy scenarios. Preserve all original assertions.
4. Qualify affected modules and the current Ready candidate before
   governed integration. No active milestone or snapshot changes.
