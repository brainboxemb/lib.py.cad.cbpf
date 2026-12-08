# Change 0327 — I006: implement qualification order (#698)

Status: maintainer-approved implementation, 2026-12-08. Design: Change 0326 (I005, #696), accepted into DEV at 2448bcda. The work follows Q01–Q09 of that design. No new modeling step, workflow, runtime or public CAD API.

## Work plan

1. Preserve the existing check construction and executor; order the active-root checks by configured layer priority, with setup and final evidence handled explicitly. Reject backend before any other selected source layer. Keep legacy execution unchanged. A full automatic draft can represent Ready scope only if its ordered selection is identical; otherwise it is exploratory.
2. Move the source-only part of the existing mixed docs test to the preflight entry point. Keep the final evidence expectations and the existing independent raw operation inventory check (Change 0300 guards a different representation). No assertion-value change.
3. Bind actual Ready/adoption evidence to the exact ordered check plan, dependencies and overlap attributes; require the source contract JUnit report when selected. Existing Git-tree and environment proof remains mandatory.
4. Add selection, real check-dispatch, dependency/failure and reuse regression tests. Run a deliberate source geometry inventory mismatch through full selection, then restore and qualify. Record actual elapsed time and native dispatch count.
5. Coordinate #694 (S129) and #691 (I004 Pages correction) before accepting. Keep active_step unchanged and preserve accepted history. After permanent acceptance, record actual qualification, consumer outcomes, limitations and execution efficiency in the final I006 report.

Design impact: REQ-004/022/023/024 (qualification) and REQ-005/018/020/021/025 (documentation). Existing check inventory, native gates and evidence integrity remain the baseline. Configuration schema remains 1. No source or history migration of historical snapshots. See Change 0326 for measurable acceptance criteria.
