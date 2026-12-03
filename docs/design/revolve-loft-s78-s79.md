# S78–S79 — native Revolve and Loft preparation

Status: technical proposal for review; roadmap priority already accepted.
No new public signatures or implementation authorized by this document alone.
Dependencies: accepted S76 Sketch Transformations, S77 Tube family; actual
HUB75 Center Coupler #180 is proposed S81 after new #333 S80. Native Pipe and general open paths remain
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
standalone plane displacement. S78 shifted axes and S79 distinct loft
sections require this. Propose a narrowly scoped `Sketch(plane=Plane.XZ,
offset=length)` for standard planes only. Define offset in DEV's existing
right-handed local normal, not production's raw native XZ convention.
DEV XZ maps local (u,v) to physical (X,Z); its normal is -Y. Preserve symbolic
offsets through explicit component-local origin, never freeze to current
numeric coordinates. No new arbitrary plane/rotation API. Reject offset on
Face/Reference initially rather than silently ignoring it. Confirm via native
saved edits and component placement. The existing face-support path stays
unchanged.

## S78 — bounded revolve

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

## S79 — bounded loft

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
not all source size/wall expressions. The actual center parameter graph
still needs length-squared sqrt normalization or a separate reviewed
parameter contract. Preserve that as a full HUB75 consumer risk. Tube remains a simple
composition of existing Shell. Complete S76 and S77 qualification before
merging S78. Prepare native probe on a new branch only; do not change
historical snapshots or production/catalog source.

## Exploratory evidence branch

PR #336 starts raw native probes on the S77 candidate. It is explicitly not mergeable as a step: shifted symbolic revolve cut, exact circular two-section loft join, independent analytic volume, bounds, cylindrical center and native saved edits. This does not authorize public signatures or count as the real HUB75 consumer qualification. Native probe 47172628721 passed all 384 primary native cases, including both new direct native tests (shifted symbolic revolve cut and two-section loft join, saved edits). Static also passed. This is not a public API qualification.

Maintainer requests #333 for the coupler; [change 0102](../changes/0102-reusable-hole-compositions.md) proposes a separate composition-first slice before full consumer qualification. Native revolve/loft are still required.
