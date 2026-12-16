# P5 — Associative references: remaining functional contracts

Design for review, 2026-12-16. Refs #947/#948, accepted S128, S147,
S152/S153, S169 and S180. Source base: merged S182 8794bff5.
Follow public sketch relations #1115 for receiving-sketch handles.
No product change, numbered allocation or new public API approval.

## 1. Functional objective

Create references which follow their source geometry after a parameter edit,
instead of computing the initial XYZ location and losing the dependency.
Keep the existing parameterized explicit construction planes, named body
datums and face selection. These are already useful; this package is not
a rewrite of their architecture.

| Group | Existing behavior | Remaining functional intent |
| --- | --- | --- |
| Sketch projection | Internal S152/S153 exact earlier original circle/line, same standard plane, linked construction curve | Public authoring; additional selected edge, face, vertex and supported frame variants |
| Construction plane | Standard basis, symbolic move/rotate; exact supported face/cardinal support | Offset from an actual plane/face, through point, midplane, three-point, axis-point, perpendicular, tangent and along-path constructions |
| Construction axis | Principal directions and existing rigid placement | Positioned edge axis, two points, cylindrical face, intersecting planes, normal at selected point |
| Construction point | Named body reference, authored sketch vertex/center | Actual selected vertex or analytic center, average, path station and intersections |
| Reusable selections | Declarative named edges, faces and exact authored references | Evaluate exact reusable selection sets, not interactive saved-set CRUD |

Select supported source/consumer pairs from completed audit #1106 sections
13–14 at 71216210cf6db52f4c117e7ad00c58a73ecfb252. Do not start a new
inventory or infer support solely from a command name.

## 2. Concrete existing owners

- shared/geometry/plane.py already owns Plane and ConstructionPlane:
  immutable explicit standard base and symbolic move/rotate.
  frontend/construction_plane.py normalizes scalars and
  ir/construction_plane.py retains the authored expressions.
  Keep explicit-frame basis, normal and reflect behavior intact.
  A topology-derived plane cannot be replaced by a frozen initial frame.
- ir/shape.py Face and Reference retain exact ShapeIR owner snapshots and
  enforce supported result roles. Reuse existing ownership and material
  eligibility; no silent selection from a stale or aggregate result.
- ir/sketch_reference.py SketchProjectionIR retains the exact earlier
  independent extrusion and original member. ProjectedCurveReferenceIR
  is a target-local slot separate from original entity indices.
  backend/solidcraft/sketch_projection.py resolves the observed sketch
  and curve IDs and verifies the live link, fixed construction geometry
  and material-profile exclusion. Preserve those checks and the lost
  or frozen link refusal.
- Review actual support, pattern, mirror and datum consumers before
  choosing representation. Do not add a second universal reference
  registry, result ledger or generic topology fallback. Backend feature
  identifiers are observations, not neutral authoring addresses.

## 3. Public design direction

Prefer explicit semantic construction operations rather than an automatic
picker that guesses a method from an arbitrary set of inputs. Exact method
spellings and accepted combinations require review. Existing
Plane.XY.move(...), Shape.top and Shape.face(...) remain unchanged.

For public projection, the author provides the exact earlier retained
source Shape and the original curve handle from that Shape's authored
Sketch. The receiving Sketch validates ownership, source membership,
earlier-root ordering and supported geometry. It returns a receiver-local
projected curve handle, usable in the existing point-on-curve relation.
The link is nonconsuming and excluded from the material boundary.
The public sketch relations contract #1115 supplies the local handle
mechanism; do not introduce a second handle type for the same role.

Construction entities should expose explicit selected dependencies.
For example, a plane halfway between two parallel faces is not equivalent
to Plane.XY.move(z=initial_midpoint). The modeler must retain both source
references, and the receiving sketch must follow later changes.

Do not approve new constructor spellings in this proposal. Review each
candidate using the same-source and same-owner semantics already used by
the consuming operation. Preserve the difference between a positioned
axis, a direction and a local orientation frame.

## 4. Selected pinned evidence and independent acceptance

Pinned SolidCraft 0.61.0 at
4779e45a4dc7e81bded1b43a708281fc55cd3988.
Audit #1106 section 13.1 identifies these exact upstream tests in
crates/engine/tests/unit/construct_tests.rs:

| Intent | Existing upstream assertion | Required CBPF witness |
| --- | --- | --- |
| Offset / through point | 1465–1484, 1943–1978 | Normal offset remains editable; selected point moves 20→50 and dependent plane follows; invalid dual input refused |
| Midplane | 772–783, 2635–2645 | Parallel planes z=0 and z=10 produce z=5; edit upper to 20 produces z=10. Intersecting case retains bisector direction |
| Three-point plane | 794–805, 2404–2464 | Exact three noncollinear points; attached sketch normal and origin change when a point moves; reject collinear set |
| Axis + point plane | 235–277 | Contains selected axis and point; point edit rotates normal Y→X; rename/reopen retains association; point on axis refused |
| Along-path plane / point | 746–771, 936–973 | Normalized arc-length station, not parameterized chord interpolation; reject out-of-range station |
| Tangent plane | 806–820 | Cylinder/sphere analytic tangent position and normal; qualify only supported face/reference combinations |
| Point average | 643–677 | Average of independent selected points is order-independent; source edit changes exact dependent coordinates |
| Plane intersection point | 678–688 | Three planes give (40,30,20), edited plane changes the relevant coordinate; parallel/singular refusal |
| Axis two points | 472–479, 250–277 | Positioned axis through two exact points; downstream construction follows both |
| Construction projection | accepted S152/S153 adapter tests | Two independent source edits, exact curve/link IDs, receiving-circle geometry and separate volumes |

These are upstream source assertions or existing CBPF internal evidence;
they are not a new qualified public contract. Start with representative
simple supported geometries, then add compositions with the real consumers
rather than testing every pair in isolation.

### Observable behavior

For a plane halfway between z=0 and z=20, the initial height is 10 mm.
If the upper face moves to z=30, the same plane must be at 15 mm. A
radius-5 circle extruded 4 mm from that plane should retain volume
100*pi mm³, while its Z bounds change from 10..14 to 15..19 (assuming
positive normal). The source bodies remain unchanged by the construction
operation. Verify the actual plane reference and the receiving model's
saved dependency as well as the bounding box.

For projected construction geometry, verify the curve is excluded from
the closed material profile, while a driving relation follows the
projection after a source edit. Same-topology edits and cold reopening
are required; topology replacement is a separate capability.

## 5. Ordered work and limitations

1. Confirm the public sketch handle contract from #1115. Select the
   actual associative datum and projection combinations from the
   original matrix; document the exact owner, reference roles, consumer
   and supported SolidCraft operation for each.
2. Inspect pinned command fields and the current adapter construction
   and material paths. Test only missing feasibility questions on
   isolated research branches; reuse accepted S152/S153 and S128 cases.
3. Review public spelling and source eligibility. Use the existing
   neutral and observed reference paths wherever their semantics match.
   Implement new reference-bearing intent only where necessary.
4. Verify source-level ownership, units, invalid combinations and
   compatibility, then representative measured consumer geometry,
   independent edits, exact identities and reopening.
5. Accept the approved coherent functional package through normal
   qualification and archive. No per-constructor mini steps.

Do not infer arbitrary topology selection, mixed occurrence references,
link repair/freeze, interactive selection CRUD or all downstream
operation compatibility from the above witnesses. Keep #1030, #1032
and #1033 as explicit existing result/occurrence boundaries. Do not
reopen R1–R5. No runtime, production SCPF or MAIN changes.
