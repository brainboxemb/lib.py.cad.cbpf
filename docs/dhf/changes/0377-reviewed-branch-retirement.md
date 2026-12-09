# Change 0377 — Reviewed branch retirement through existing cleanup workflow

Issue #374, P0. The maintainer directed completion of the existing branch cleanup.
Run 48389075867 passed but deleted no branches: open PR heads and unique/unmerged
tips are protected by the conservative shared contract. A closed PR can be
superseded by an accepted replacement without its original tip being merged.

## Design and scope

The pinned tool.cad.ci v0.36.1 already implements explicit exact-SHA retirement
(tool.cad.ci #140). Expose that reviewed command in the existing
branch-cleanup.yml workflow; keep the automatic cleanup job unchanged.
Use the same pinned revision, owner check, stable/development/permanent
branch roles and minimal job permissions. The shared implementation
preflights the entire reviewed list, refuses open PR heads and protected refs,
and rechecks each expected SHA immediately before deletion. No local deletion
code, new workflow file, broad automatic retirement, external repository
change, product change, or change to accepted snapshots.

## Ordered work and acceptance

1. Review the existing shared implementation and match the released caller
   contract. Keep both owner commands distinct and the same permanent refs.
2. Run current-head primary qualification for the trusted MAIN wrapper;
   synchronize the exact wrapper to DEV after acceptance.
3. Review the old branch inventory against accepted replacement PRs,
   preserved archival evidence or explicit retirement decisions. Closed state
   alone is not proof; preserve any unreviewed branch and all backups.
4. Execute the existing exact-SHA command for reviewed candidates only.
   Verify the audit and current branch inventory; retain the exact SHA and
   replacement evidence in #374. Do not mark cleanup complete merely because
   an Actions job succeeded.

Status: proposed implementation within approved P0; no retirement executed
by this change until the wrapper has been accepted and candidates reviewed.

## Observed MAIN acceptance and initial retirement

MAIN #844 accepted at c1968a4b; exact Ready 48391131100 and eight
independent module jobs in draft 48390713232 passed. The shared retirement
run 48392102593 retired all 24 reviewed refs, none moved or missing.
Branch inventory readback was 80 to 56. Exact candidate-to-replacement
proof and ref/SHA pairs are in #844 and #374. No automatic-policy change
or local retirement code. DEV synchronization is pending acceptance.
