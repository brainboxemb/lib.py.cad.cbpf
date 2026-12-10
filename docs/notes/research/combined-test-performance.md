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

## Combined full evidence

PR #672, tested head `5d3ef22f18f482e910440ecee13425aea1e0ec2f`,
[run 48038207591](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48038207591),
artifact 16157442084, all five gates passed. DEV advanced to
20b29090 before PR creation through an ancestry-only commit: comparison
against 0363e7357 has zero changed paths, so the exact payload is unchanged.

Independent artifact comparison with accepted S125 16156033329:
- 1599 unit / 525 native / 150 integration (one new lifecycle regression);
  exact old JUnit node identities and outcomes, static 6, tooling 310,
  docs 1 and active API 1 unchanged.
- 305 TEST IDs and all 700 VER/case/status/native/trace-path mappings
  identical. All 689 trace references have matching actual SHA-256;
  all 165 modeling operations' support and evidence links identical
  and every linked target exists.
- 821 -> 811 native launches, same runtime digest, both shared roles
  exit zero, no incomplete/preparation/cleanup errors. Canonical traces
  712 -> 712, all exact JSON-RPC request/response ID multisets match.
- 583 -> 530 save calls; 635 -> 582 .sc files (2,264,890 fewer uncompressed
  bytes). All 274 doc.open requests and exact opened path strings retained.
  522 -> 516 parameter.change calls. The only other command count
  differences are the 84 reset calls in 12 role phases: 12 each of
  file.new, measure, parameters.list, document.inspect, component.list
  and 24 document.revision. No other canonical command changes.
- Full runner 131.16 s, native 81.09 s, four workers. Accepted S125
  permanent 159.49 s / 106.08 s. Cross-host and different failure policy;
  not a controlled causal speedup. The 120 s fresh goal is not reached.
  Candidate runtime health alone 12.26 s; no CAD initialization before
  required source checks is a current explicit contract.

No site publication was performed. Actual API evidence links are valid
and conditional native-file links remain the generator contract; full
rendered-site link audit is outstanding. Do not merge on a frozen step.
