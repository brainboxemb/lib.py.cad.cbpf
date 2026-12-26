# Change Request 0466 — Restore the closed S0185 release boundary

Status: maintainer-approved rollback on 2026-12-26.
Issue: [#1170](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1170).

## Objective

CR 0464 changed observable pattern behavior after S0185 was accepted.
It was incorrectly integrated as an ordinary change and published as
v0.2.1. Restore the last correctly published product and release metadata;
do not alter the accepted S0185 snapshot or pretend that the withdrawn
package was never published.

## Source and release boundaries

- Incorrect MAIN/DEV: `928937c59a9fb01b8537c7e97be6fa7c65012a38`
  (v0.2.1; CR 0464 and 0465).
- Correct product baseline: `65940a99031c01b5792153838997848739eaa6a1`
  (v0.2.0).
- Immutable S0185 snapshot:
  `3177c3db440c8f46563b26f11a132bf37f90311f`.

Use an ordinary forward rollback commit on an issue branch. Restore the
entire pre-release product tree, API specifications, test assertions,
verification declarations, version, changelog and installation guidance.
Only this recovery record, the maintainer's step rule, plan sequencing
and a README withdrawal notice differ from the correct baseline.
CR 0464/0465 and their exact evidence remain available at the published
historical revision and PRs #1165–#1169. Do not move or replace published
tags, archived snapshots or historical evidence.

## Process correction

A functional bug fix after an accepted milestone requires a new approved
numbered step even when method signatures do not change. Pure
documentation and internal changes without observable CAD behavior
changes retain the ordinary integration process. The rollback restores
existing behavior and does not advance S0185.

## Acceptance and sequence

1. Compare the rollback tree with the correct baseline. Require no
   differences in product code, tests, API, qualification configuration,
   package metadata or versioned changelog.
2. Run current-source Ready qualification and package checks. Integrate
   DEV and verify the restored source, then promote DEV to MAIN through
   the existing policy; verify exact permanent MAIN/DEV evidence. Do not
   bypass required checks.
3. Withdraw v0.2.1 from recommended use and mark the GitHub release
   itself withdrawn or unpublished using an authorized release action.
   Keep the historical tag and published version identity; never reuse it.
   Record any unavailable release-management capability explicitly.
4. Only after rollback acceptance, reapply the already reviewed CR 0464
   product and test changes on a separate S0186 candidate, not S0185.
   Write the step design and compatibility comparison, update ci.yml
   and the design log, qualify and archive the exact accepted step,
   update the step changelog and completion review. The previous
   unallocated Sweep/Pipe/Coil plan moves to the next available step.
5. The replacement package must use an unused version (proposed v0.2.2)
   after S0186 acceptance and explicit MAIN promotion. The broader
   geometry-independent composition design remains separately tracked
   under #475. No catalog, runtime, license or external changes.
