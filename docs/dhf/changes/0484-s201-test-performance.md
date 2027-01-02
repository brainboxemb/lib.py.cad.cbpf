# Change Request 0484 — S0201 test execution efficiency

| Item | Definition |
| --- | --- |
| Status | Maintainer-approved scope |
| Baseline | Accepted S0200 DEV `6d2b76301be9a7c050006934770d679d36d46f5e` |
| Category | Test infrastructure milestone, explicitly requested by maintainer |
| Request | [#1214](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1214) |

## Problem

The S0200 DEV workflow took 405 seconds (run 53314332647). SolidCraft
tests took 310.2 seconds with four workers and 1140 CLI starts. The
existing ordinary full PR target of 120 seconds (CR 0296) is not met.
Pattern tests repeatedly save, open and measure a model after each
individual edit, including intermediate and restored values. This
conflates continuous editing with saved-model verification.

## Design and scope

Keep the existing test runner, worker scheduler, neutral IR fixtures and
separate build/verify sessions. Do not change product source, runtime,
model geometry, test tolerances, test identities or merge policy.
Allocate S0201 as expressly requested, without modifying S0200 evidence.

First migrate the ordinary, attached and symbolic pattern tool families.
Every existing edit remains in its original order, with the original
independent measurement immediately after it. Use explicit persistence
checkpoints for growth, the combined changed dimensions, reduction to a
single station/row, and the final restored or regrown state. Retain the
initial save and independent-session reopen for every variant. Check
geometry again after each checkpoint reopen. Intermediate states outside
these checkpoints will no longer be individually saved and reopened:
this is a deliberate reduction in persistence repetition, not equivalent
per-state persistence coverage. The verification descriptions must state
this distinction. Keep dedicated every-state persistence tests elsewhere.

Review cold CLI launches and the measured cost of further families before
migrating them. Reuse the existing opt-in role fixture for cases that do
not require process isolation, preserving reset checks, separate reopen
roles and wire evidence. Keep tests requiring actual process isolation
cold. Prefer source-only tests for scheduling or translation assertions
when independent CAD measurements are not needed. Do not move or remove
a unique assertion without a reviewed mapping. New test additions must
explain the test layer, incremental cost and why an existing case cannot
cover the obligation.

## Implementation and verification

1. Establish the exact S0200 baseline using retained CI logs and reports.
2. Apply the bounded pattern checkpoint change; use the existing focused
   library_tests request and original node IDs. Do not run all backend
   tests for each implementation iteration.
3. Compare selected case identities, edits, geometry assertions, selected
   persistence checkpoints and durations. Investigate actual CLI and
   command counts before the next migration.
4. Review the remaining expensive cases, worker balance and test budget.
   Use controlled small tests for infrastructure changes, and document
   observed limitations instead of assuming speedups.
5. Restore the complete request before Ready, verify the full primary
   inventory, follow the controlled DEV merge, permanent and Extended
   checks, and archive S0201 separately.

## Acceptance

All retained edits, independent geometry checks and selected saved states
pass; existing test IDs and tolerances remain. No production API or
runtime change. Document the changed persistence coverage explicitly.
Compare actual full workflow elapsed against the 120-second target;
record any remaining blocker in the PR and completion review. Do not
present a focused or reused run as a fresh full verification. No change
to accepted snapshots or publication rules.
