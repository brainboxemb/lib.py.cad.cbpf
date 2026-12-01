# Change 0046 — Proposed Step0022 Shape rotation

Status: public contract and authored-origin pivot approved by maintainer
2026-12-01 (#120). Implementation authorized after S21 acceptance.

## Public contract

Reuse the existing occurrence XYZ syntax, in degrees:

~~~python
from forge import Box

plate = Box(60, 40, 10, name="Plate")
plate = plate.rotate(y=45)
~~~

Proposed: rotate around the Shape's authored origin, in its owner's
coordinate system, applying X then Y then Z about parent axes. The
origin stays fixed. A primitive with an explicit corner or bottom
anchor uses that datum; a translated shape rotates about its moved
origin. Chaining applies rotations in authored order. Use a new
immutable Shape handle; replace the consumed root inside authoring
contexts. Preserve name and native body identity. Zero angles are a
no-op. The maintainer approved this pivot choice; do not add a separate origin, axis-angle or at(rotation=...) option now.

Example distinction: rotating a shape in Component("Part") alters the
definition geometry; rotating the Component or Occurrence changes only
its placement. No linked occurrence semantics or mirror change.

## Native lowering

SolidCraft 0.50.0 solid.move accepts a rigid matrix in row-major order,
translation in the last column. A body move with axis/angle is also
available. Prefer one matrix operation for a combined XYZ rotation
after proving coordinates in a moved/nested owner. For pivot p,
R = Rz Ry Rx and t = p - R p. Reuse shared rigid rotation math from
S18 Pose where appropriate, without importing component placement
semantics into the Shape IR. Store typed ordered rotation intent and
angles/pivot semantics; never store backend handles in IR.
The backend binds the observed source and validates unchanged body
identity, native history, and geometry. No mesh/CSG re-creation.
Do not collapse moves or rotations that represent distinct history.

## Reference and scope considerations

Origin remains a meaningful authored datum. Rotated cardinal primitive
references need review: preserve rotated local frames if supported;
do not pretend a rotated face is an owner-axis-aligned bounds anchor.
Composite topology references remain deferred. No arbitrary AxisLine,
face rotation, sketch rotation, Euler API expansion, or MitCAD adapter
implementation in this slice. Coordinate with copy dependency
limitations (#122) and result cardinality (#44).

## Qualification

- Validate degree inputs, immutable roots, zero rotation, ordering,
  anchored and moved shape pivots, name propagation and neutral IR.
- Scripted exact native matrix and observed identity for a rotation
  after a Boolean or native copy; one source realization.
- Native asymmetric shape and off-center hole, 90 and 45 degree cases,
  noncentral anchor, chained noncommuting angles, subsequent Boolean
  and move, component-local rotation with separately placed occurrence,
  unchanged volume, measured bounds, identity, feature and save/reopen.
- Compare existing production Forge at pinned revision
  538faa7e999b5b40c111d1a7c105bbceb15c7ce5, including its transform
  entry point; retain explicitly deferred compatibility gaps.

The origin/pivot semantics and scope were approved on 2026-12-01.
Do not select an arbitrary pivot because the native command has a default.

## Production compatibility clarification

At pinned production revision 538faa7e999b5b40c111d1a7c105bbceb15c7ce5,
Shape exposes transform(*, translate=(0,0,0), axis=Axis.Z, angle=0,
origin=(0,0,0)), not Shape.rotate(x,y,z). Its explicit pivot defaults to
(0,0,0), not the moved authored Shape origin. Both express native rigid
body motion; the proposed XYZ convenience API is an extension and is
not a signature-compatible replacement for transform(). Combined
translation/rotation, explicit pivot and axis-angle compatibility remain
separate review items. Production Forge is unchanged.

## Approved alternative call forms (2026-12-01)

The maintainer approved both equivalent public call forms:

~~~python
shape.rotate(Axis.Z, 45)
shape.rotate(axis=Axis.Z, angle=45)
shape.rotate(z=45)
shape.rotate(x=30, y=45, z=90)
~~~

Use a single method with typed overloads: axis and angle together, or
keyword-only XYZ degrees (defaults to zero). Reject mixed forms, missing
axis/angle, and positional numeric XYZ. Axis is the existing principal
Axis enum; arbitrary vectors and explicit pivots remain deferred. Both
forms normalize to identical BodyRotateIR and native matrix commands.
Keep both signatures in generated reference, Shape overview and
cheatsheet; prove equivalence with executable examples and tests.
This is approved within S22, before snapshot acceptance. Component and
Occurrence rotation signatures are unchanged; consistency review is
separate, not a silent change to earlier API.
