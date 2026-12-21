# P3 — Complete-set operand contract: first implementation candidate

Maintainer continuation at 20:02 UTC, 2026-12-13. Refs #947/#948, #1026.
S161 remains accepted; S162 remains parked. No milestone allocated.
Run 49154741719 measured dynamic nested body-pattern replay on the pinned
SolidCraft release at initial 2x2 and 1x1, through count, pitch, size
changes, sentinel preservation and saved reopening.

## First real caller

```python
group = Box(6, 6, 6).move(x=20, y=5).rectangular_pattern(
    count=(2, 2), spacing=(10, 10),
)
model = group.circular_pattern(count=2, angle=360)
```

This candidate uses a complete result as an operand of the existing
ordinary pattern call. No BodyGroup, new public signature or IR node.
Initially review a root-owner rectangular body pattern followed by a
two-copy full turn about Z (original plus 180-degree copy), without
feature selection, annotation, suppression or transforms of the set.
Do not generalize to other modes until measured. Seed shape family is
not the architectural boundary. Root-only is a temporary evidence
boundary, not a second ownership model.

Separate result kind from operand demand. A terminal body-pattern
result remains ineligible for scalar operations regardless of count.
A complete-set demand resolves the exact ordered nonempty prior tuple
only when every member is live. Missing, empty or partially consumed
results fail closed; no first-member selection or filtering. Reuse
the existing BodyExecution ledger. The first caller binds the exact
observed producer feature, not a snapshot of body names; names are used
only for response validation. Transfer all previous result handles to
the new result tuple together with all newly created members; this is
ledger ownership transfer, not physical removal. Validate exact effects,
no unexpected removals or changes, no foreign or completed member,
and the expected initial cardinality independently of the response.
Verify that all unrelated live bodies survive. No changes to existing
scalar, applied feature, ordinary tool, independent text or assembly
behavior. Member reference identity and dynamic material participants
remain subsequent architecture obligations.

## Ordered work

1. Reuse BodyExecution and existing command plan / response validation;
   add complete-set demand and bind the actual first caller.
2. Test missing/empty/partially consumed/foreign references and atomic
   ledger transitions, exact initial effects, feature binding, and
   continued scalar refusal even at count one.
3. Execute neutral and public nested pattern cases; independently
   verify count/size/pitch changes, saved replay, unrelated body and
   identity. Review actual SolidCraft responses before acceptance.
4. Review the resulting architectural contract in #948. Only after
   explicit scope review choose an active milestone and complete the
   normal acceptance cycle. This draft must not be merged as research.

Pinned production Forge parity has not been established for the nested
ordinary body-pattern contract; no production changes are proposed.

## Separate member-name evidence

The follow-up direct probe 49155824826 failed its newly added persistent
name expectation: the same station (-20, -5, 3) changed from Seed (5)
to Seed (5) (2). The preceding volume, bounds, count, sentinel and
physical station assertions passed. The original failing probe is
retained on #1026. Generated names must not become persistent authored
member selectors. The complete-set candidate deliberately verifies
physical set membership, exact producer binding and live handle
effects instead. Its geometry and feature assertions remain intact;
it does not claim individual member persistence or enable individual
member selection. The exploratory name assertion copied from #1026
into the first unexecuted candidate test was separated before geometry
execution. No accepted assertion, tolerance or snapshot was changed.

## First implementation feedback and ownership review

Source 49157793545 passed 1871 unit tests (21 additional), 479 scripted
integration tests, seven architecture tests, static checks and API
documentation. Focused 49157984771 passed seven cases (29.5 s):
two neutral and one public whole-set replay, four existing scalar/body
and applied-feature controls. The emitted second command selects the
observed producer feature. Count-one, both count and pitch edits,
independent sizes, physical stations, sentinel and saved reopening
passed. This is draft evidence, not permanent acceptance.

Review of the first implementation found a further ownership question:
the prior producer or seed must not also be an independent authored
root, tool/copy or face-support reference. Reuse the existing material
path and incoming-reference audit across roots and definitions, without
a second ownership registry. Require the exact planned producer index
at execution as well. Equal independently authored shapes are not aliases.
This is an additional preflight obligation for the first caller, not
general authorization for arbitrary set consumers or references.

The ledger currently treats body handles as owner-local observations,
and transfers the previous result to a new result on a retained-body
operation. It does not distinguish an old result version from a later
physical body reusing the same display handle. Do not expose persistent
member references or general split/consume authoring before P3b/P3c
establishes that identity and replay contract. Keep scalar behavior and
the existing result ledger unchanged outside the new complete-set demand.

## Exact inventory review correction

The review of #1027 identified that a subset check on the returned body
inventory accepted missing completed-group bodies and undeclared extra
bodies. The complete-set repeat must account for the exact document
inventory: current live bodies, completed groups and declared new copies.
This is the existing candidate's effect contract, not a new operand or
public behavior. Add independent negative cases for a missing completed
body and an unexplained additional body, retaining all prior assertions.
Run source feedback before repeating the measured complete-set cases.
The candidate remains draft; no new milestone or merge is authorized.

The first source run 49160387288 stopped at formatting in the earlier
independent-set test. No test assertion changed when correcting it.
Source run 49160572361 on 3554bb35 passed 1880 unit tests, 479 integration
and seven architecture tests, static checks and API documentation.

## Independent orientation witness

The existing cubes prove member count, centers and volume, but their
symmetry cannot establish a half turn of the individual body. Add one
neutral test of the same bounded complete-set caller using an existing
cut solid: 10 x 6 x 4 mm box with a through hole offset (+3,+1) from its
center. Each original grid member has that relative hole offset; the
half-turn copies must have (-3,-1). Verify measured cylinder axes,
body bounds and analytic volume 240 - 4*pi*r^2, editable source count,
pitch and hole diameter and saved reopening. This is a new independent
oracle for the existing candidate, not another public operation or
primitive-specific implementation. Keep the prior cube tests.

Run 49160920527 on c7548fe4 passed 1880 unit, 479 integration,
seven architecture, static/API checks and 9/9 focused SolidCraft cases.
The asymmetric seed retained the measured signed bore offset at every
station, including after count, pitch, diameter edits and saved reopening.

The candidate's prior rectangular producer is not restricted to XY by
its plan. Add one independent vertical XZ grid witness using the same
asymmetric seed, reversed X/start and Z/end alignment. The expected
stations are (60-i*pitch,15,30-j*12) and their half-turn counterparts;
check the same signed hole offsets, bounds, volume and saved edits.
Retain the original XY/start witness unchanged in meaning. This tests
the existing candidate source domain without changing its planner or
introducing another consumer-specific feature.

## Completed execution-group witness

The exact inventory check includes completed groups, but the prior measured
cases all execute in a single root group. Verify a root-owned complete-set
repeat after an independent root and component and before another component
and root. Check every fixed body, exact component membership, root inventory,
producer identity and saved count growth/shrink. This exercises the existing
root-only contract in a mixed model, not component-local set consumption.

## Annotation scope review

The existing first caller excludes named or annotated set results. The
outer repeat already rejects a body name and the presentation guard rejects
appearance/material on a set. The earlier rectangular producer's authored
name was not checked and could be ignored by pattern lowering. Refuse that
name before execution and verify independent name/appearance cases on both
producer and repeat. The original seed may still have its own body name.
No change to the standalone rectangular pattern or existing scalar path.

The completed-group measured run 49228257603 at 39a35a3c passed 1880
unit, 479 source integration, seven architecture and 11/11 focused
SolidCraft cases, including exact root/component inventory after reopening
and count changes. This is draft feedback, not full acceptance.


## Shared result lifetime integration (2026-12-14)

The maintainer approved continuation of the existing architecture
program. #1028 was integrated through the trusted owner merge route
at `7b177e6d655ae8ccb9b2839d631ab430e3983e0e`. Its complete source tree matches the tested
candidate. Permanent run 49248759089 passed and published the current
evidence; no new milestone or archive was requested.

The test-only #1027 commit `241f0b250a6bea21e34a79a2bafe397b3f9fa965` reproduced
all four stale complete-operand counterexamples in run 49246914636.
The unit failures blocked measured backend evidence, and subsequent
API evidence validation also failed. No test assertion was removed.

Reconcile this draft with the exact accepted DEV source. Preserve the
shared owner-index mapping, the distinction between empty and absent
material, and both feature-history binding paths. Change complete-set
resolution to require that every ordered member belongs to the exact
requested result index. Add controls for empty and absent material,
invalid transfer, nonconsuming copy and separately bound feature
history. No frontend or IR change, no additional registry, no
backend-specific data in the shared ledger. Preserve the existing
narrow adapter scope and all measured geometry assertions. Replay
the previous 11 measured cases with source checks before wider
acceptance. This is draft feedback, not a new numbered step.
S161 remains the accepted milestone; S162 remains parked.

## Focused integration and proposed contract review

Reconciled draft `ee86a24721fbe61072766272b404e7dfeee8b574`, run 49249520862:
1901 unit, 479 source integration, seven architecture and all 11
selected measured SolidCraft cases passed. All four prior lifetime
counterexamples now pass without changing their assertions.

Prepare the bounded functional and backend specification, public
description and explicit verification links for the existing behavior.
Keep the broad complete-set semantics distinct from the first supported
SolidCraft scope. No new operation, signature or neutral representation.
The existing terminal scalar test remains valid. Run the full draft
regression before any readiness or scope decision. Do not equate this
single composition family with general set transforms, arbitrary
patterns, member selectors or multi-body Booleans.


## Remove the experimental outer-quantity restriction

Full draft 49250200128 at `8def18e823e08c8d0f88a45c10d06f6bf06cb7ff` passed all configured
layers: 1901 unit, 479 source integration, 539 tooling, seven
architecture, 748 measured SolidCraft cases and API evidence.

Independent direct-engine research 49250878240 passed editable
outer count and angle separately. Run 49251257198 passed both
together on a two-axis set. Run 49251556649 at 763a4625 passed
the same three cases including negative partial and full angle,
count growth/shrink, both inner counts and pitches, source size,
exact stations, rotated bounds, volumes, feature identity, and
saved reopening. The research branch was synchronized to the
accepted DEV lifetime change without removing older failed
oracles. The stale-base and formatting failures were corrected
without weakening geometry assertions.

Remove only the experimental literal count-two and full-turn
predicates. Retain all other adapter scope guards. The former
wrong-count and wrong-angle planning cases now assert supported
complete-set lowering, backed by measured direct IR and public
replay with symbolic outer quantities. Keep the unsupported axis,
reversal and scalar guards and all earlier geometry tests.
No neutral IR, new signature, new framework or consumer code.
First rerun the source checks and 13 measured focused cases.

## Formal acceptance candidate

Focused run 49252053832 on `8782557a1da72af4ead072268c6201f7b482f35f`
passed 1904 unit, 479 source integration, seven architecture and all
13 selected measured SolidCraft cases, including the new symbolic
outer count and signed extent via both neutral and public authoring.
The existing source/feature distinction and exact producer binding
are verified through saved edits. The only production change from
the previous full-green draft is removal of the two experimental
quantity predicates in the SolidCraft translator. Restore the
inherited build request and submit the bounded candidate to the
normal full Ready gate. No new milestone, owner merge request or
broader member/Boolean/transform contract is implied. Issue #1030
tracks the separate persistent logical member selection limitation.
