# Change Request 0484 — S0201 test execution efficiency

Status: approved scope, implementation candidate. Issue #1218.
Baseline: S0200 DEV `6d2b76301be9a7c050006934770d679d36d46f5e`. Permanent run 53314332647:
405 seconds workflow, 310.2 seconds backend, 1140 CLI launches, four workers.
Draft run 53312844362: 352 seconds workflow, 267.7 seconds backend.
The existing CR 0296 target is 120 seconds for fresh full PR verification.

## Design and scope

No public API, IR, runtime pin or geometry tolerance changes. Keep the
existing scheduler, qualification inventory, evidence formats and merge
gates. Preserve immutable snapshots. Allocate S0201 as explicitly requested.

Parameter editing and model persistence are distinct test obligations.
Measure every existing edited geometry state. In pattern replay tests,
retain independent initial reopen and explicitly chosen edited persistence
states covering count growth, suppression/restoration, pitch and geometry
changes. Avoid repeating save/open and the same measurement for every
intermediate edit unless its specific contract requires persistence there.
Keep dedicated persistence, isolation, failure and migration tests intact.
Review linked verification specifications before changing a checkpoint.

Reuse the existing controlled build/verify session roles for eligible
successful tests; retain cold sessions where isolation is the behavior
under test. Do not retry failed assertions. Review measured worker costs
and refresh existing weights from comparable complete evidence. Prefer
source-only checks for command translation and parameter validation; do
not remove a measured geometry obligation without an explicit equivalent
coverage mapping.

## Implementation and acceptance

1. Measure prior run logs and inventory; identify expensive repeated work.
2. Implement a bounded pattern replay pilot using existing fixtures and
   synthetic source tests for checkpoint selection. Verify selected cases
   only during iteration; record exact before/after command counts.
3. Extend only to reviewed families, preserving all edit measurements,
   independent expected results, test IDs, and required persistence states.
4. Document the cheapest reliable layer and expected duration impact for
   future changes. Keep the full Ready gate and exact evidence checks.
5. Compare complete S0201 verification against S0200, including wall
   time, worker balance, CLI launches, and test identities. Target 120
   seconds. If not achieved, record the remaining bottleneck; do not
   declare the budget met, weaken gates or hide runtime in another job.
6. Controlled DEV integration and permanent verification, Extended and
   immutable S0201 archive. MAIN promotion remains separate.

Use the existing test runner and role reset checks, not a second framework.
A focused result cannot satisfy full acceptance. Record implementation
progress and measured evidence in the PR and completion review.
