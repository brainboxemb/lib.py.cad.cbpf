# Combined test performance candidate (#622 / #374)

Independent test/build track. 2026-12-08. Base accepted DEV S125
`0363e7357bba5a17574c57e182ca84b06226802d`. Modeling owns step numbers,
snapshot and stable promotion; this is a temporary test-only candidate,
not the next numbered modeling step. Do not merge on a frozen milestone.
Maintainer explicitly requested the test/build track continue independently.

## Scope and evidence

Carry the exact disjoint payloads of #651 (composed saved-edit batch),
#664 (53 optional saves) and #667 (persistent fixture pilot) onto this
base for combined qualification. Git tree comparison confirmed all eleven
paths' original base blobs equal the current DEV blobs; there are no
overlapping payload paths. Exclude temporary build.yml overrides, preserve
production source/API, examples, step.txt, ci.yml and accepted snapshots.
Existing branches remain evidence sources until combined acceptance.

#667 full run 48029374915 / artifact 16152768441: 1599 unit, 150 integration,
525 primary native, 811 actual CLI launches, all gates passed. Independent
comparison against S125 permanent artifact 16156033329: same unit,
native, static, tooling and docs JUnit identities/outcomes; the only
additional integration node is the source-only lifecycle regression.
Active API test parameter changes from step0124 to step0125 by design.
Both use the same pinned runtime digest. Exactly two persistent role
processes exited zero. Backend wall time 100.1 s in the candidate vs
106.1 s S125 permanent; distinct runners and policies, not causal proof.

## Ordered checkpoints

1. Copy the eleven exact qualified blobs, no arbitrary cherry-pick or
   change to source contracts. Use branch-local full primary request for
   this combined diagnostic candidate.
2. Run full static/unit/integration/docs/backend, inspect actual JUnit,
   verification mappings, native launch records, wire trace integrity and
   saved-file presence. The combined expected launch count is 811 given
   unchanged six-case role reuse; count actual saves and parameter requests
   rather than extrapolate.
3. Review current Pages artifact links against actual retained files. No
   historical rebuild, no publication from this diagnostic.
4. Only after a compatible integration boundary is agreed by the modeling
   owner, refresh exact base, restore inherited selection and requalify
   under the proper numbered milestone. Keep the existing source/test
   contract and independent measurements. No promotion or direct merge.
5. Further role migration and qualification reuse (#623) are separate
   work packages; do not silently alter accepted behavior.

The 120-second full fresh qualification objective remains unproven;
same-host comparison is required for causal timing claims.
