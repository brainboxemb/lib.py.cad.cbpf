# Change 0267 — Sheet consumer parity (#594, #603)

Approved by maintainer 2026-12-07. S115 accepted source
9f75c238bffd6df3d69f52ba80d0880a03876b96, permanent qualification
47789764267 passed, immutable snapshot
5664127525446fa4bc0b79365acf988a2e35e331 exact tree
c9e77d42b7d34b51937e2df5106d4bcd370271be verified. Extended
qualification is independent. Keep the 0.57.0 runtime and S115 font
scope unchanged.

## Ordered implementation

1. Reuse existing sketch.linear_pattern and native extrusion on a
   flat SheetBase receiver, with independent original-inclusive
   positive counts in one sketch and direct cut, then native folds.
   Confirm both IR and Boolean planner constraints; use existing
   ExtrudeTranslator all-profiles mechanism and exact observed target.
   Bound the initial change to supported linear patterns, full-depth
   cuts on original flat blanks, no arbitrary CSG or new public API.
   First qualify minimal neutral IR and native saved count edits,
   then actual length-driven rail opening groups.
2. Extend explicit existing conditional feature suppression to the
   optional transverse cut before folds, including initially absent
   creation and component-local linked occurrence edits. No count=0,
   no fractional pattern, no Python replay, no silent clamp/suppression.
   Qualify 50–2000 mm, opening endpoints and all four folds; preserve
   existing explicit-repeat reference variant. See #594.
3. Support independent native sheet histories and ordinary solid roots
   in one functional component with qualified final rigid placement.
   Validate per receiver chain, not whole command list; retain strict
   rule/body/owner binding, no arbitrary sheet combines or continuation
   after rigid placement without evidence. Test two distinct sheets
   and solid, final move/rotate, saved/reopened rule edits, flat pattern
   per sheet and linked occurrences. Actual Latch #92 keeps eight
   physical bodies in three functional groups; no fusion. See #603.
4. Full exact-head qualification, review, governed merge, permanent
   qualification and archive. Coordinate downstream pin/actual consumer
   qualification separately; never change accepted reference geometry.
   Architecture audit #597 follows; #595 remains deferred.

Production parity: existing SCPF reference uses native sheet feature
patterns and component placement (pinned production baseline
538faa7e999b5b40c111d1a7c105bbceb15c7ce5, #413). Preserve existing
public shape, sketch and component syntax and sheet material/rule
identity. This extends CBPF's bounded combinations, not production
SCPF or new public pattern semantics. Recheck exact production parity
and native 0.57.0 constraints per slice; no general claim of all
sheet-metal operations or mixed configurations.

## First native checkpoint — 2026-12-07

Candidate 6858772b passed qualification 47794314347: 1521 unit,
93 source integration, 418 tooling, 509 primary native. The new
three-pattern sheet cut/fold test passed independent count edits,
exact circle/slot geometry, flat size and bend verification after
native reopen. Two earlier attempts were blocked by witness format
and missing sketch binding; no native failure. Existing oracles
unchanged. Mixed-sheet placement candidate developed independently
while this run completed; now integrate as a separate S116 slice
with per-body plan flags and new unit/native witnesses. Conditional
absence and actual consumer integration remain open.

## Mixed sheet receiver checkpoint

Candidate 141105da passed qualification 47795667561: 1522 unit,
93 source integration, 510 native. New grouped-body witness passed
exact two sheets and cylinder in one definition, linked occurrence,
180 degree final rotation and translation, distinct native sheet rule
names and saved/reopened thickness edits. Both sheet flat patterns
and six physical occurrence bodies retained. Actual Latch #92 still
requires consumer pin and native STEP qualification; no claim of
consumer acceptance. Next slice extends existing automatic suppression
of exact applied cuts to pre-fold sheet histories, including one local
switch propagated through a linked component to the final document.
First test nominal present -> absent -> restored. Direct initially
absent construction and full-length rail acceptance remain required.

## Conditional cut and integration checkpoint — 2026-12-07

Candidate ec45b6ac passed primary qualification 47798312805: 1522
unit, 95 source integration, 418 tooling, 512 native. Both initial
length cases of the optional cut before a fold passed, including
native feature identity, direct short-stock construction, linked
occurrences, closed volume and exact restored openings after reopen.
These are bounded generic witnesses, not the actual four-fold rail.
Integrate prepared contract documentation and observation checks from
365e6c29. Refresh against dev 91843912 (#602 independent history
publication), preserving its exact infrastructure. Incorporate the
separately qualified #601 test migration payload at 3c1d87e3
(47799517213 passed), with no overlapping changed paths or product
changes from that payload. Requalify the combined source before
acceptance; do not close the test-track PR until combined evidence
has been checked. Actual consumer witnesses remain required.

## Accepted S116 — 2026-12-07

Final ready qualification 47802119959 passed at faa58cb3; governed
squash #606 accepted at a0ad4a9671e7a16ed09b910b6077c0315fe8f391. Permanent primary
47802869980 passed and published evidence 6679dab108674d6f9d8dcdcf4aab2ac23f398cee.
Immutable snapshot/step0116 516e7a0a8566bd3cfc1756946e321bea00ebd79c has the exact source tree.
The maintainer clarified that actual consumer rail/MFT/Latch qualification
follows accepted dev and is not a library pre-merge gate. This supersedes
earlier candidate-pin suggestions and scope wording. The actual catalog
models remain independent; do not rewrite the accepted S116 snapshot.
See the [completion review](../history/reviews/step0116-sheet-consumer-parity.md).
