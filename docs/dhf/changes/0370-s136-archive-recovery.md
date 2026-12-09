# Change 0370 — S136 archive recovery (MAIN policy)

Issue: #816. Companion DEV recovery: #817. Review-only proposal.

## Problem and scope

S134 (#752 / #781) was research and S135 (#784 / #786) was architecture documentation. Neither produced an accepted product milestone. S136 is qualified and integrated on DEV, but its archive cannot advance from S133 until these two non-accepted steps are recorded. The independently dispatched history workflow runs from MAIN and must use the same explicit order policy as the archive writer.

## Change

Record S134 and S135 in the existing `PARKED_STEPS` set and test the actual S133-to-S136 transition. Trigger the existing read-only history qualification when this policy changes. Do not change product source, active step, published evidence, tags, or automatic publication rules. This is not a promotion of DEV product changes.

## Acceptance

Review the narrow policy diff, pass archive tests and existing history checks, and use normal exact-head/base qualification and governed merge. Recover the S136 snapshot only after the DEV recovery and MAIN policy changes are accepted. Preserve all exact-source, evidence, ancestry, ordering and immutability guards.
