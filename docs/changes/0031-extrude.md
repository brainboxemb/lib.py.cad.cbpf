# Change 0031 — S12 Extrude

Status: maintainer approved the public direction on 2026-11-30; detailed
native lowering and acceptance remain to be qualified. Issue #67.
Depends on qualified S11 (#64, PR #66). This design can be reviewed
in parallel; no historical snapshot is frozen from a failing candidate.

## Public modeling contract

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
profile = rectangle - circle
model = profile.extrude(40)
```

```python
from forge import Circle2D, Direction, Plane, Sketch

with Sketch(name="Tube", plane=Plane.XY) as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40, dir=Direction.BOTH)
```

Both Shape2D and completed Sketch accept extrude(distance, *, dir=...).
Return a 3D Shape, not a second unrelated feature hierarchy.
A raw planar value uses an implicit XY sketch; explicit Sketch owns
the named plane and local coordinates. No public point-pick selector,
sym flag, native profile IDs, or separate extrude factory.

| Input | Signed interval relative to sketch normal | Native intent |
| --- | --- | --- |
| 40 | [0, 40] | positive, distance 40 |
| -40 | [-40, 0] | negative, distance 40 |
| 40, dir=Direction.BOTH | [-20, 20] | symmetric, distance 40 |
| (-20, 20) | [-20, 20] | positive 20, distance2 20 |
| (-10, 30) | [-10, 30] | positive 30, distance2 10 |

Proposed Direction enum members POSITIVE, NEGATIVE, BOTH; declare exact
values and meanings in geometry/direction.yml and validate against source.
Default direction is inferred from signed scalar. Explicit POSITIVE or
NEGATIVE requires positive magnitude. BOTH requires positive total
thickness. A tuple denotes independently authored bounds, not a symmetric
constraint. Accept ordered finite bounds spanning the plane (including
zero at one end); reject zero thickness, reversed bounds, same-side
offset intervals and an explicit direction combined with a tuple in
this slice. Same-side intervals need a reviewed start-offset contract.
Reject booleans, NaN and infinity. Keep signed scalar, explicit symmetric
and independent-bounds intent distinguishable in IR.

## Architecture and feature identity

Shape2D and Sketch supply immutable source intent. ExtrudeIR retains
the original source, extent intent and plane; it is a solid geometry
node reachable through ShapeIR. No frontend backend dependencies.
Reuse existing Shape Boolean and placement contracts only where tested;
never model an explicit extrusion as an approximate Box or Cylinder.

ExtrudeTranslator owns ordered dependencies: sketch creation and authored
entities, finish, actual sketch ID, native solid.extrude. Reuse
SketchTranslator and native command objects. Observe native identities;
do not predict names or use the latest sketch implicitly. Do not extend
the old body-only result-index protocol by stuffing a sketch integer
into a body-name string. Review the smallest typed plan extension for
sketch/feature results. Preserve original feature identity for later
native patterns. No speculative registry or generic expression interpreter.

For explicit sketches, preserve native drawn-profile nesting semantics.
For independent planar expressions, set semantics are different:
A+B retains both materials even for nested contours, A-B removes only B,
A&B retains common material. Never interpret all three operators as the
same list of sketch contours.

## Native qualification before broad Boolean claims

SolidCraft 0.50.0 solid.extrude supports positive, negative, symmetric,
distance2 and profiles selected by outer-loop curve identities.
sketch.inspect reports profile index, outer curves, holes, area_mm2
and centroid_sketch. The centroid is not guaranteed interior to a
region (e.g. annulus), so do not select by centroid. sketch.cut is
clipboard deletion, and sketch.intersect creates section curves; neither
is a planar material Boolean.

Start with standalone rectangle/circle and explicit named sketch, then
contained difference (rectangle minus circle, concentric annulus),
contained union and contained intersection. Native region selection must
be proven using observed curve and hole identities; if the native
selection semantics cannot produce the requested material without losing
the authored source, report unsupported rather than silently fall back
to multiple solid features or guessed selection points. Overlapping,
tangent, empty and disconnected results must fail closed until a verified
general strategy exists. No claim that every frontend Boolean tree
is already realizable. Avoid building a second geometric kernel.

## Acceptance

- Unit: signed scalar, explicit direction, independent bounds, source
  identity, mixed 2D/3D rejection and invalid extents; immutable IR
  serialization and composition. Test backend-independent intent before
  native translation.
- Scripted connector: actual observed sketch ID is passed to extrusion;
  independently authored expected command fixtures; failure propagation
  and missing/ambiguous native identities.
- Native: rectangle 60 x 40 extruded 40 (96000 mm3); negative and
  symmetric extents; asymmetric [-10,30]; named XZ sketch with correct
  normal; nested annulus; rectangle minus circle d20 (area
  2400 - 100*pi); contained union equals rectangle; intersection equals
  circle. Compare analytic volume/bounds, native sketch and one extrusion
  feature history, save/reopen and screenshot; inspect observed curves.
  Test Boolean composition with one solid where representable. Separate
  observed successes from explicitly unsupported cases.
- Docs: Features peer category; Extrude contract with runnable examples
  for both receivers; Direction enum contract; evidence and comparison
  with old Forge. Shared runner and earlier snapshots remain unchanged.

## Compatibility and deferred work

Production Forge supports explicit Sketch.extrude(distance, sym=...,
profiles=..., exact_regions=...) and attached through-all; new S12 omits
those selection arguments and uses explicit direction/interval semantics.
Standalone 2D Boolean-to-Extrude is new public functionality, but must be
qualified, not inferred from old Shape operators. Production behavior is
not modified. Attached sketches, through-all, to-object, offsets not
spanning the plane, taper, constraints, generalized planar regions,
feature patterns and #44 multi-body/empty-result semantics remain
separate reviewed slices. SolidCraft pin stays 0.50.0.
