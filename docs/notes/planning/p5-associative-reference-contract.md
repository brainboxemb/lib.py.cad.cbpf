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


## Direct consumer replay evidence (16 December 2026)

Research #1121, revision 8242b51a, [run 49784863653](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49784863653), passed all nine focused cases. Independent stock height and plane offsets, three-plane intersection and point average, positioned axis and point-derived plane, and subsequent source renames were verified through actual sketch and solid consumers, analytic cylinder volumes/bounds and cold reopening. The degenerate axis/point request leaves the timeline, bodies and parameters unchanged.

A particularly relevant identity witness uses two distinct faces initially sharing the exact same pick point. Each face has an independently observed persistent name; the construction command accepts a saved GeoRef with type face, at and name. The two midplanes follow their respective independently edited faces (both cases passed), not the initially coincident XYZ point. Pinned construct.rs fills missing names but retains supplied names; the saved-face resolver requests reselection when the named face cannot be located, rather than reverting to an arbitrary raw pick. This is stronger than the raw point accepted by Extrude To Object and must not be generalized to that separate command or to arbitrary occurrence references.

### Existing plane and axis contracts

The current Plane and Axis enums are principal selectors. ConstructionPlane and ConstructionPlaneIR represent a standard basis and authored translation/rotation, and their basis/normal/reflect computations depend on that explicit frame. An associated plane defined by selected geometry is not interchangeable with an evaluated explicit frame. Introduce only the reference-bearing intent required for supported consumers, extending the existing owner-local plane binding rather than creating a parallel registry. Preserve feature IDs, reference roles and dependencies through serialization. Do not silently supply a frozen normal to finite datum, reflection or pattern consumers that require explicit-frame mathematics; verify each consumer's actual supported contract before widening it. Similarly, a positioned axis is not simply another Axis enum direction.

The offset-plane command supports a body-qualified face and observed index; construction GeoRef supports saved face/edge/vertex and sketch reference forms, and observed construction feature IDs. A fixed numeric point in a direct command is not a new public symbolic point API. The measured intersection and average cases demonstrate parameter-driven geometry through associated references instead.

Research run 49784145935 stopped at formatting. Run 49784346102 passed six geometry cases and failed before the degenerate operation because the test used an unsupported timeline.list inspection command. Replaced that observation with document.inspect; the final nine-case run passed all geometry and atomic refusal assertions. No product implementation or general topology support is claimed.


## 6. Implementation boundary for the first associated construction family

The current plane executor is already owner-local, but its cache key
(plane_owner, ConstructionPlaneIR) and plane_commands translator assume
an authored standard frame. Do not copy that cache or route topology
references through the explicit origin/rotation model. The nine direct
cases justify reviewing a small reference-bearing definition family
at the existing construction binding boundary. The public design
should express the actual construction method, not choose one based
on the initial coordinates.

### Exact measured inputs and command mapping

| Construction intent | Pinned command | Exact dependency |
| --- | --- | --- |
| Offset plane | construct.plane.offset | Standard/observed plane or exact body face, and authored signed offset |
| Parallel plane through point | construct.plane.offset | Base plus point, mutually exclusive with offset |
| Midplane | construct.plane.midplane | Two plane/face dependencies, not evaluated midpoint |
| Three-plane intersection point | construct.point.three_planes | Three exact plane references |
| Average point | construct.point.average | Explicit ordered collection of point references |
| Positioned axis through two points | construct.axis.two_points | Two distinct exact points |
| Plane through axis and point | construct.plane.axis_point | Positioned axis and point off that axis |

These fields correspond to the actual research fixture
test_associative_reference_probe.py at #1121. The two exact named-face
midplane tests demonstrate that construct.plane.midplane accepts
the saved face name together with a pick point. For face-offset the
observed body/index input is a different command schema. Reuse
TopologyResolver.resolve_face and its existing NativeFace evidence
(body, index, point, normal, exact, name). No new face classifier,
global registry, or world-coordinate fallback is needed. Refuse missing
exact persistent names for the saved GeoRef case, and preserve the
existing owner/occurrence restrictions.

For a proposed receiving Sketch, normalize the associated plane to a
neutral construction definition that retains exact authored source
references. The planner must realize the earlier source result without
consuming it. Bind its observed IDs via the existing execution context
before sketch creation. A constructed point or axis used only as a
dependency must not become a material result or a separate model body.
The existing physical-feature naming and owner-local cache own emitted
feature identities. Keep dependency order explicit and refuse a cycle
or unresolved earlier result.

ConstructionPlaneIR.basis(), normal() and reflect() currently provide
exact explicit-frame mathematics, including symbolic rotation and
reflection. An associated plane has no such neutral evaluated frame.
For the first bounded delivery, a Sketch consumer may use the observed
plane ID; other consumers (mirror reflection, explicit frame datums,
and S183 ToObject parallel-plane validation) must not be widened
automatically. Qualify those combinations with their actual observed
frame and reference contract. This preserves current R1–R5 acceptance
without a second architecture program.

### Initial acceptance and non-scope

- Two previously coincident but independently identified source faces:
  retain the selected persistent name, independently edit both stock
  heights, and measure the receiving extrusion and unrelated source.
- Explicit offset and midplane references: verify one constructed feature
  is reused by two consumers in the same definition; no duplicated
  frame or copied coordinates.
- Intersection/average and two-point-axis constructions: verify the
  actual feature ID dependencies, independent source edits, solved
  receiving frame and cold reopening. A fixed numeric point in a direct
  probe is not evidence that arbitrary vertex or point-expression
  selection is already available in public CBPF.
- Reject wrong-owner, cyclic or absent source references, ambiguous
  topology, degenerate plane/axis combinations and unsupported material
  use. Preserve existing explicit plane and S183 reference-end behavior.

The public projection slice remains the existing SketchProjectionIR
contract from S152/S153 with #1115 receiving handles. Projected curves
are target-local and nonmaterial. A projection source cannot be an
unbounded extrusion tool or an unqualified new feature producer.
Do not expand the exact source-family eligibility simply because a
new extrusion mode is available. Additional edge/face projection,
tangent/path construction, axis-through-cylinder and dynamic occurrence
references remain recorded candidates until their exact source and
consumer contract has been measured.

No new public spelling is approved here. The next design review can
select a coherent bounded set of constructor methods and public types
without revisiting the existing explicit-plane implementation.


## 7. S183 reconciliation: projection eligibility and plane consumers

Reviewed against accepted S183 ef0fb26c. Two concrete contract boundaries
need explicit treatment before implementation.

### Original curve projection is not an extrusion extent feature

SketchProjectionIR.__post_init__ currently rejects legacy
ExtrudeIR.through_all, but S183 adds open tuple sides and To Next as
separate states. Checking only through_all does not describe the new
unbounded-tool or dynamic-stop contract. The original source-eligibility
rule was qualified before those new modes existed.

The public projection package should preserve the measured direct finite
extrusion scope: reject is_unbounded and the new reference-dependent or
shifted-start modes unless independently qualified. Reuse the semantic
ExtrudeIR predicates rather than inspect tuple fields in a second place.
Check exact source sketch identity before constructing SketchProjectionIR;
the relative address alone is insufficient because two otherwise equal
sketches may each have a curve at entity index zero. Source shape must
also be an earlier independently retained model result; a tool or a
stale snapshot is not a valid projected source. This is a concrete
preflight finding, not a claim that a failing public projection has
already been reproduced.

The revised S184 public contract (#1115, 5d939cda) uses existing
authored geometry references rather than separate Sketch selectors.
A circle is already an unambiguous original curve; a contour uses
its existing segments mapping. Selection itself never activates
related-sketch mode. In S185 the receiving Sketch validates the
exact original source identity against the source extrusion's
completed SketchIR. A circle handle resolves through its owning
Sketch; a SegmentReference resolves by its exact immutable contour
source/index/name. Neither is rebound by equal coordinates or names.
The receiver returns a distinct receiver-local projected curve handle,
which can participate in sketch.point_on_curve. Do not reuse the
source address as a receiving entity index.

Candidate flow, not current public code:

~~~python
with Sketch("Source") as source:
    circle = Circle2D(d=10)
source_body = source.extrude(5)

with Sketch("Receiver") as receiver:
    # Complete receiving seed and driving relationships omitted here.
    projected_curve = receiver.project(source_body, circle)
~~~

The example shows the ownership handoff only; it is not a complete
solvable receiving sketch. Keep projection links as explicit nonmaterial
dependencies and retain the accepted S152/S153 receiver eligibility.
Use a complete solver example and measured replay in the actual API
documentation, not this incomplete design fragment.

### Construction plane capability versus explicit frame mathematics

SketchExecutor.create currently replaces a ConstructionPlaneIR in
SketchCreateCommand with ExecutionContext.plane_reference before
executing the sketch. This is the concrete backend integration boundary
for a reference-bearing plane definition. The translator and command
must retain the definition until the context binds an observed
construction feature ID. The planner must already have realized
the referenced earlier material results nonconsumingly; do not realize
a second body inside SketchExecutor.

SketchIR.standard_basis and standard_origin currently depend on an
explicit ConstructionPlaneIR base, rotations and origin. A selected
midplane or axis-point plane must not inherit these functions with
an invented initial frame. Keep the existing explicit-frame consumers
unchanged and widen only the sketch/solid path that can use the
observed plane identity. A construction plane used for S183 ToObject
or From Object additionally needs a proven parallel-plane and direction
contract: the neutral ToObjectIR presently accepts Plane or the
explicit ConstructionPlaneIR and S183 uses their actual basis.
The fact that an associated midplane can support a sketch does not
establish its use as an extrusion extent. Keep the API restriction
until a measured combination and validation contract are reviewed.

### Focused acceptance additions

| Boundary | Required regression |
| --- | --- |
| Source identity | Two equal original circles in different sketches; projecting the wrong owner's handle is rejected before binding. |
| Source lifecycle | Correct handle survives source context exit and extrusion; receiver-local projection slot differs from original curve address. |
| Extent eligibility | Legacy through-all, S183 open tuple, To Next and unqualified reference/offset ends are refused without changing qualified direct finite projection. |
| Nonconsuming plane dependency | Two receiving sketches use the same associated plane; both follow the selected source and no source body is recreated or consumed. |
| Explicit-frame consumer | Associated plane does not silently supply a frozen normal to S183 termination or mirror/pattern mathematics. Existing explicit-plane cases remain unchanged. |

These are design and test obligations for the next coherent reference
package. They do not authorize a new public signature or a product fix
outside its approved implementation.
