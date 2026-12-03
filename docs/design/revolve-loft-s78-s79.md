# Native Revolve and Loft preparation — proposed S79/S80

Status: technical proposal for review; roadmap priority already accepted.
No new public signatures or implementation authorized by this document alone.
Dependencies: accepted S76 Sketch Transformations, S77 Tube family; actual
HUB75 Center Coupler #180 remains proposed S81; independent #333 implementation candidate #341 precedes Revolve/Loft as proposed S78. Native Pipe and general open paths remain
deferred. No dependency on Sweep.

## Consumer and runtime evidence

Catalog `models/components/hub75_frame_coupler/scpf/center_family.py` blob
`6daa068b0182cbe94a2c6b49b50fd154a3d1aff9` and retained native JSON
`a33efc1531e6e14116bd667f584ff9bb5659c0a7`: mounting bores 72/74 are
two identical stepped revolve cuts; locator stacks 76/78 are two native
revolve joins. The mounting pair is a linear repeat on X, the locator pair
is 180-degree symmetry about Y, not a 90-degree repeat. Center seam foot/tip
sketches 79/80 and loft feature 81 use one exact native join. The catalog
currently builds three coaxial cut tools per bore, separate locator cylinders
and eight tapered seam slices. Shared `features.py` blob
`434a3eb7539e89ef14936a774e67b21045d37a28` also approximates the Edge/Corner
rail relief with twelve overlapping slices. These are consumer-specific
workarounds, not the desired Forge DEV API.

Production parity references (read-only): `models/native-revolve/scpf/model.py`
blob `9fc95f90afccd6732d624c14fb531c81fd0076e4`;
`models/shifted-axis-revolve/scpf/model.py`
`b90d36e31f3daa1fa61209c50f49cac13b474e9c`;
`cadlib/tests/backends/solidcraft/test_revolve.py`
`d41f8b1229280b58c87c10d4b4d774970bf0b1f2`.
Production Sketch.revolve accepts keyword-only axis, angle=360, sym=False,
with one standalone closed profile. Production shifted AxisLine can carry
symbolic origin coordinates and fixed direction. There is no public
production solid-loft authoring API for the seam.

SolidCraft 0.54.1 describe registry (tool.cad.reference):
- `solid.revolve` blob `6ceb1ac53ab100374fcddfa0d6f7ceed46b6c6ef`:
  exact sketch/profile, world axis or explicit origin/dir (origin can carry
  length expressions), angle expression, symmetric direction, native
  operation, explicit targets, feature/body names; native feature identity.
- `solid.loft` blob `77f24ca7b95e55fa86a235cfc0f6915698c0fbf9`:
  2–50 ordered sections of sketch/profile or planar face, optional rails/
  centerline/tips, operation and targets. Only two closed sections needed now.
- `sketch.create` blob `736a920d95531a786a951d64adf07d069c486e4e`:
  explicit plane origin supports length expressions, fixed numeric in-plane
  directions and component frame; offset expression moves along normal.

Describe is capability evidence, not execution qualification.

## Shared prerequisite: associative plane displacement

DEV S76 Sketch supports Plane | Reference | Face, but not a symbolic
standalone plane displacement. S79 shifted axes and S80 distinct loft
sections require this. Propose a narrowly scoped `Sketch(plane=Plane.XZ,
offset=length)` for standard planes only. Define offset in DEV's existing
right-handed local normal, not production's raw native XZ convention.
DEV XZ maps local (u,v) to physical (X,Z); its normal is -Y. Preserve symbolic
offsets through explicit component-local origin, never freeze to current
numeric coordinates. No new arbitrary plane/rotation API. Reject offset on
Face/Reference initially rather than silently ignoring it. Confirm via native
saved edits and component placement. The existing face-support path stays
unchanged.

## S79 — bounded revolve

Proposed public syntax, pending review:

    with Sketch("Turned profile", plane=Plane.XZ) as profile:
        Polygon2D([(0, 0), (0, 4), (10, 4), (10, 0)])
    body = profile.revolve(axis=Axis.X, angle=360)

For the real shifted cuts/joins, propose production-compatible AxisLine
with fixed Axis/Vector direction and symbolic component-local origin.
Review exact public name and signature (including sym vs dir) before coding.
Require a completed standalone sketch, exactly one selected closed region,
coplanar axis and positive sweep <= 360 degrees. Reject ambiguous regions,
unsupported axes and crossing-axis invalid geometry; preserve native
solver/feature diagnostic. No approximate tessellation or sampled rotational
extrusions. Start with one region and no topological axis selection.

Neutral RevolveIR owns sketch, axis and angle intent. Reuse existing sketch
translation, scalar lowering and body result identity validation. Native
new/join/cut must each be one solid.revolve command; when applied to a body,
explicit target identity is required rather than temporary tool+combine.
Operation naming and direct feature patterns must reuse existing applied
feature provenance, not a parallel operation history. Qualify mount cut and
locator join pattern source on real geometry before the HUB75 consumer gate. Avoid adding
generic feature grouping solely for revolve.

Qualification order: native raw probe (0.54.1), frontend validation and IR,
stub command/identity proof, native rectangular profile around X (analytic
cylinder), partial/symmetric sweep and editable angle, shifted stepped
bore (analytic coaxial volumes), locator stepped join, exact named native
feature linear/circular repeat, save/reopen and independent dimension/axis
origin edits. Verify closed one-body geometry and named feature provenance;
test component-local frame and unsupported axis/profile errors. Preserve
native history/commands and preview. No full configuration work here.

## S80 — bounded loft

Proposed public syntax, pending review: `Loft([foot, tip])` where foot and tip
are completed standalone sketches on distinct parallel standard planes
with explicit offset. Alternative `foot.loft(tip)` remains a syntax review
decision. Use existing exact profile picks/curve identities if needed;
initial contract one closed region per section, ordered two sections, no
holes/rails/centerline/apex or open paths. No sampling or interpolated slices.
Same-owner checks and consumption of both sketch roots prevent accidental
standalone duplicate sketch output. Neutral LoftIR holds ordered immutable
sections. Reuse native sketch lowering and exact result/target lifecycle.
Do not invent backend-neutral surface approximation.

Native acceptance: simple similar rectangular sections, analytic
prismoid/frustum volume; circular sections, analytic conical frustum;
distinct section offset/dimension edit and save/reopen; two exact retained
center seam sections (79/80) with one native join (81), independent reference
comparison and explicit target. Named history and cut form are required for
Edge/Corner rail relief later, not a reason to add rails. Compare actual
source and candidate geometry, command and feature counts; use no relaxed
tolerance or approximation to claim parity.

## Limits and sequencing

The existing S76 guide fixture proves exact closed arcs and native mirrors,
not all source size/wall expressions. The actual center parameter graph is now independently exercised in #338: length ratios normalize the square roots to existing unitless cadmath.sqrt. The native three-size guide probe passed; this does not establish full coupler parity or a general squared-length unit contract. Tube remains a simple
composition of existing Shell. Complete S76 and S77 qualification before
merging the Revolve step. Prepare native probe on a new branch only; do not change
historical snapshots or production/catalog source.

## Exploratory evidence branch

PR #336 starts raw native probes on the S77 candidate. It is explicitly not mergeable as a step: shifted symbolic revolve cut, exact circular two-section loft join, independent analytic volume, bounds, cylindrical center and native saved edits. This does not authorize public signatures or count as the real HUB75 consumer qualification. Native probe 47172628721 passed all 384 primary native cases, including both new direct native tests (shifted symbolic revolve cut and two-section loft join, saved edits). Static also passed. This is not a public API qualification.

Maintainer requests #333 for the coupler; [change 0102](../changes/0102-reusable-hole-compositions.md) proposes a separate composition-first slice before full consumer qualification. Native revolve/loft are still required.

## Follow-up native evidence and implementation boundaries (2026-12-03)

- S77 is accepted and permanent Primary/Extended are green.
- #336 run 47182870676 proves the actual retained mounting profile on
  synthetic support, with native linear cut pattern, and actual locator
  profile with native 180-degree circular join pattern. Saved edits and
  analytic volumes passed. This is stronger evidence than generic cylinders,
  but not a full consumer comparison.
- #338 run 47184158921 proves the source guide point expressions, exact arcs,
  native mirrored guide contours and 60/80/100 size, 2/4/6 wall, 4/6/10 guide
  saved edits against an independently evaluated retained-source fixture.
  Algebraic length-ratio normalization avoids adding a new unit system.
- #337 run 47182672511 proves the source-equivalent straight and tapered
  reference hole from one sketch: flat diameter 2 tip, diameter 3 entry,
  distinct axial start/extent, native cut and five saved edits. This is not
  a pointed drill. A bounded extrusion start-offset/taper contract and exact
  sketch reuse remain separate review items before optional reference-hole
  parity; no reason to replace the native mounting revolve with a group.
- #337 also proves 16 native holes on orthogonal synthetic L support,
  local rotated entries and directions, all four ordered seat operations,
  analytic volume and eight saved edits. See change 0102 for public proposal.

### Specific S77 architecture impact to review

1. Preserve existing default-plane Sketch IR serialization. Add only a
   standard-plane length offset (zero default omitted), with symbolic
   lowering in the component frame; no changes to historic snapshots.
   AxisLine origin is length-valued, direction fixed numeric, angle degrees.
2. A standalone Revolve owns exactly one completed sketch. Direct
   application of an untransformed Revolve operand via the existing shape
   add/subtract path must lower to one native command with explicit live
   target, not a new tool body and Boolean combine. A transformed operand
   must not silently enter this direct path. Confirm owner and target
   lineage, and reject unsupported cases.
3. S77 ShapeIR.cut_history and BodyPatternIR.feature_source deliberately
   describe applied cuts; source_step indexes this cut list. The locator
   requires one applied native join as a pattern source. Review a narrowly
   typed applied-join identity path without changing existing cut indices
   or legacy serialized expectations. Do not count arbitrary Boolean joins
   as patternable native features. Reuse existing backend applied_results
   provenance and timeline inspection. No separate generic feature manager.
4. S77 PlannedCommand.extrusion owns a single sketch/profile plan. Loft
   requires an ordered pair of sketch/profile plans, exact native section
   identities, one command and normal result validation. Keep its explicit
   operation plan separate from extrusion, sharing qualified sketch lowering
   and lifecycle; do not pretend two sections are one extrusion. Validate
   completed, same-owner sketches, parallel distinct planes and one closed
   region each. Verify no independent duplicate sketch roots are emitted.

The design remains a proposal, not authorization for new public signatures.

### Retained seam evidence and optional reference patterns

#336 exact head d583ef44a334ce6d60cc8c64da524a0c6ad84d7e, focused
47184304720: 80 native selected tests, 312 deselected; all 80 passed,
94 static/tool checks and 26 composition cases green. The rounded
79/80 seam sections match the independently generated retained-source
STEP comparison at existing 0.05 mm / 0.05 mm³ limits and pass saved size,
fit and height edits. This qualifies the isolated native loft feasibility,
not the full Forge public API or actual Center body.

The retained Center optional reference sketches (145 and 153, same pinned
source blob) have fixed expanded slots, with inactive slots displaced
by 2*mid_size off the body. Prefer a native associative count rather than
replicating this off-body workaround in Forge. Independently derived counts
for the supported size rows (pitch 10, margin 4, mark width 0.8, hole d 3):

| Size | Mark inset k | Active marks incl. center cross | Active holes |
|---:|---:|---:|---:|
| 60 | 5 | 13 | 8 |
| 80 | 7 | 21 | 16 |
| 100 | 9 | 29 | 24 |

Marks: on four half-axes, half-pitch indices k=3 through
floor((size/2-margin-mark_width/2)/(pitch/2)), bounded by retained max 10.
Separate even/odd indices for major/minor length, preserve center cross.
Holes: eight symmetric lanes with pitch indices k=2 through
floor((size/2-margin-d/2)/pitch), bounded by retained max 4. Each lane
begins at 20 mm. Orthogonal lane coordinates are source-derived
round(mid_z/2/2.5)*2.5 and round(mid_x/2/2.5)*2.5 respectively.
These are expected geometric counts from the pinned expressions, not yet
a native pattern qualification. DEV S77 sketch patterns already accept
dimensionless Scalar counts and original-inclusive count 1 in rectangular
IR. Test native 1→2→3→1 count changes, repeated mirror/row identity, exact
profile selection when curve counts change, and both straight/taper cuts
following the same live sketch. A separate bounded test must prove those
native semantics before claiming optional mark/hole parity. No new public
general feature-group pattern contract is implied by #333.

Maintainer clarification 2026-12-03: stop additional standalone dynamic-count
investigations and reuse established MFT/pattern evidence. Qualify actual
consumer geometry with the new feature APIs; only reopen a specific pattern
limitation if the consumer demonstrates one. #333 #341 is the immediate
implementation candidate; do not merge probe branches as production steps.


## S79 implementation candidate — production-compatible bounded contract

2026-12-03: S78 is accepted on dev (e402dc8c7adfc4d0448b8d6194b174804d0603b2)
and is consumed by the permanently qualified catalog exp. The maintainer
requested proceeding with the next step. Prepare the following bounded public
candidate for native qualification; do not extend speculative pattern probes.

- `Sketch(name="Sketch", plane=Plane.XY, *, offset=0)`: length along the
  right-handed standard plane normal. Only standard planes accept nonzero
  offset; retain the default serialized intent. Offset follows parameter edits.
- `AxisLine(direction, *, origin=(0, 0, 0))`: principal Axis or fixed
  Vector, with three symbolic owner-local length coordinates, matching the
  production constructor convention.
- `sketch.revolve(*, axis, angle=360, sym=False, name=None)`: one completed
  standalone sketch, exactly one authored closed profile, no sketch patterns
  initially. Axis is Axis or AxisLine; normal component of direction must be
  zero, normal coordinate must equal the authored plane offset (including
  symbolic dependency, not merely current numeric equality). Positive angle
  up to 360; native symmetric direction if requested. Optional body name
  follows DEV extrude naming. Axis/offset use owner-local coordinates.
- Direct `body +/- tool` uses one native revolve join/cut for an untransformed
  unnamed revolve tool. Reject incompatible source poses or intersection in
  the direct route rather than silently pretending it is a native feature.
  Normal standalone revolve body transforms remain ordered material operations.
- Keep existing cut history indices unchanged. Extend pattern lookup narrowly
  to include native untransformed revolve joins; the exact applied source is
  selected through the existing `source=tool` API (or existing feature context
  for one native revolve join). No new feature group or pattern vocabulary.
  Retain observed feature name binding and exact target/result identity.

Design impact: REQ-001/002/003/010/011/013/014/018/021/024/025/027.
Separate neutral RevolveIR from native RevolveCommand; the SolidCraft adapter
owns sketch creation and native execution; parameter unit traversal marks
angle as degrees and offset/origin as lengths. No backend imports in frontend.
Do not implement Loft or generic plane transforms in S79. Reuse #336's
independent mount and locator geometric predictions, not a second speculative
pattern investigation. Preserve S1–S78.


## S80 dependent candidate — two-section Loft

Prepare a dependent review candidate while S79 qualifies; do not merge it
before S79 acceptance or explicit Loft public contract approval. Prefer
`Loft([foot, tip], name=None)` as the sole initial spelling. Both arguments
are completed standalone Sketch objects from the active owner; consume
both roots on successful construction. Require exactly two distinct
sketches on the same principal Plane with different initial signed normal
offsets. Each must contain exactly one authored closed region, with no
patterns or Text2D. Validate exactly one native profile per section.
Sections retain their authored order; do not sort offsets or freeze lengths.
`body + loft_tool` and `body - loft_tool` lower to one native join or cut
with an explicit live target; standalone new body supports an optional
name. Reuse S79's native sketch identity lifecycle; no new general feature
manager, rails, arbitrary frames, apex sections, or feature grouping.

Native seam qualification transplants the pinned independent retained-source
fixture and the existing 0.05 mm / 0.05 mm³ limits from #336; the candidate
must use only public Forge Sketch, RoundedRectangle2D and Loft APIs.
A circular frustum exercises new body and independent symbolic height/radius
edits. Keep S79 implementation and test corrections synchronized when
rebasing the dependent snapshot. This is a review candidate, not an accepted
S80 or a consumer release.
