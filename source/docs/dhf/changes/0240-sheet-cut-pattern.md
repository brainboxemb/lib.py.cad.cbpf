# Change 0240 — Physical sheet cut and pattern composition (#413)

Maintainer approval 2026-12-06 15:06 UTC: two separate modeling steps,
S109 sheet composition, S110 associative plastic placement; write one final
numbered DHF review after each completed and archived step.
Accepted S108 snapshot 8beff013; catalog pin-only full 43 variants passed.
Production Forge pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, original
MountingRailM8 model in brainboxemb/2026-011-02.cad.solidcraft at
02cda9b13966053e248c0cd2316a713636918cd5, path
models/components/mounting_rail_m8/scpf/model.py (see #413 consumer evidence
for actual source and native trace). Four physical extrude cuts, one
rectangular pattern of the four observed features, then four folds.
Native S107 unperforated rail probe already passed; metadata perforation
is not a physical hole. Existing direct detached multi-profile cut (#440)
and exact applied cut pattern are qualified separately.

## Ordered work and acceptance

1. Reuse root neutral sheet history and exact receiver validation. Qualify
   a bounded flat standalone base with one detached XY finite negative
   multi-profile cut (round and slot entities), followed by an immediate
   rectangular pattern of that exact cut, then native fold continuation.
   One cut for the repeat unit is the existing CBPF idiom, not production's
   tuple-selector API. Keep disjoint physical geometry, pitch/count and
   native receiver identity. Reject arbitrary joins, solid tools, whole
   body patterns and unproven cut-after-bend histories; no new API.
2. Share sheet-history validation between IR and backend preflight; allow
   only direct native cut/pattern command transitions on the one linear
   receiver. Reuse existing Boolean planner, native feature-span binding,
   pattern planner, sheet translator and response validation. No duplicate
   sheet-specific pattern engine, no metadata-only holes.
3. Cheap negative and planning tests first, plus one neutral native
   mixed round/slot case: check independent actual volume, bore locations,
   native sheet rule/flat dimensions, one fold, and saved count/pitch edits.
   Use existing sheet-metal collection, branch-local build.yml, existing
   runner; keep all old assertions. If grouping profiles fails, investigate
   actual existing feature-span mechanism. Do not mask failures or claim
   full rail qualification based on a reduced example.
4. Update relevant specifications/API docs/verification. Full current
   head/base ci.yml qualification uses three parallel native workers;
   owner-authorized merge, permanent accepted evidence and immutable
   snapshot. Final DHF review step0109-sheet-cut-pattern.md only afterward.
   Catalog actual rail independent STEP and edit verification remains a
   separate consumer gate. S110 starts only after S109 archive.

Non-scope: general sheet Boolean/assembly combinations, new Manufacturing
API, DXF, unfold/refold, plastic placement, CI or release redesign.

## Acceptance and changed next priority

Accepted 2026-12-06: PR #552, source `6a0d6e2f`, permanent primary
47667958572 and extended 47668503075 passed. Immutable `snapshot/step0109`
`2b5ebfea` has the exact accepted tree. [Completion review](../history/reviews/step0109-sheet-cut-pattern.md).
The 15:34 UTC maintainer decision supersedes the earlier S110 reservation:
#210 is deferred, not production parity. S110 is now configurable imports,
approved at 15:48 UTC. Actual Mounting Rail consumer qualification is separate.
