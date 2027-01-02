# Change Request 0484 — S0201 test execution efficiency

| Item | Definition |
| --- | --- |
| Status | Approved scope, implementation candidate |
| Baseline | Accepted S0200 DEV `6d2b76301be9a7c050006934770d679d36d46f5e` |
| Category | Test infrastructure and execution efficiency |
| Request | [#1216](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1216) |
| Related | #374, #622, CR 0296, CR 0313 |

## Problem and objective

S0200 DEV integration took 405 seconds; the backend check took 310.2 seconds
and launched 1,140 CLI processes in four containers (run 53314332647).
Source integration took 4.1 seconds and unit tests took 14.5 seconds.
The existing 120-second full PR budget is not met. A CAD test must justify
its runtime with a behavior that cannot be checked on a cheaper layer.

## Design and boundaries

No changes to the CBPF API, neutral IR, CAD lowering, geometry tolerances,
or accepted snapshots. The same full primary and Extended gates and exact
evidence rules apply. This explicitly requested numbered milestone is
an infrastructure step; existing models need no migration.

Use existing fixtures in tests/conftest.py, primary inventory, scheduler,
and JUnit/CLI timing evidence. Do not introduce a second scheduler or
test framework. Keep isolation for restart, failure, permission, and
process-lifecycle tests. For ordinary successful model tests, consider
existing independent build and verification role reuse only where reset,
workspace and actual trace checks can be retained. No shared mutable
model across independent cases.

Separate geometry after parameter changes from saved-model persistence.
Every existing edit and its independent geometry and identity assertions
remain; repeat save/open/measurement at chosen meaningful checkpoints
rather than at every intermediate edit where the verification record does
not explicitly require that frequency. Keep nominal reopen in a separate
role, changed states (including count growth, shrink, position/dimension
changes and restoration), and subsequent editing after reopening.
Do not reduce checks where a specific saved state is itself the contract.
Document checkpoint choices by family and compare test IDs and assertions.

## Implementation and tests

1. Use retained S0200 timings to identify costly test families and stale
   scheduling weights. No new full run for profiling.
2. First migrate ordinary, attached and symbolic pattern tests to explicit
   persistence checkpoints; retain all parameter edits and the independent
   geometric oracles. Verify a small explicit selection before expanding.
3. Review cold session use in the remaining costly families. Reuse existing
   reset-checked role sessions only with a focused lifecycle and geometry
   witness. Record and preserve distinct test obligations; move source-only
   assertions to a cheaper owner only if their coverage is demonstrated.
4. Refresh the existing scheduling weights from measured module durations.
   Keep current worker limits until a controlled benchmark supports change.
5. Update development guidance to require test-layer and runtime review for
   each change. Record actual before/after scope and duration.
6. Run exact full acceptance once the candidate is stable, then controlled
   DEV integration and immutable S0201 archive. Do not use partial evidence
   to pass the gate. Full PR target <=120 seconds; if unmet, record the
   remaining cost and do not claim the budget is achieved.

## Acceptance

- No lost test IDs, model variants, edits, independent geometric expectations,
  or unique persistence assertions. Explain any intentional checkpoint
  reduction; preserve the full inventory and accepted earlier evidence.
- All focused lifecycle/source tests and selected real CAD cases pass.
- Report actual CLI launches, worker times, full PR elapsed, and remaining
  bottlenecks against S0200. Distinguish observed savings from estimates.
- Exact full Ready/DEV and Extended acceptance, with no change to merge
  authorization or stable MAIN.
