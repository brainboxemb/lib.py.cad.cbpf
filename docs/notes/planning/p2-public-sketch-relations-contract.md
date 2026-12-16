# P2 — Public sketch relations

Design for review, 2026-12-16. Refs #947/#948, #957, #959,
accepted Changes 0413–0419. Source base: merged S182
8794bff5c0668596fc57432edad0c0ee6ffb0927; review/roadmap baseline
022d1739a6edaaaced767c5e31decb1e0e726f33 (S182 closeout).
The first documentation qualification, run 49777413449, was refused because
its PR checkout parents differed from the event base/head after DEV advanced.
This update requests a fresh qualification; no gate is bypassed.
Independent of the extrusion extent design. No milestone number, new
public API approval or claim of additional solver support is inferred.

## Functional outcome

Enable model authors to use the already accepted related-sketch solver
capabilities through ordinary public Sketch authoring, without importing
IR classes, manually calculating dependent geometry or copying source
coordinates. This is a functional delivery, not a second S147–S153
implementation. Cross-sketch reference authoring is the following
associative-reference package; retain the internal S152/S153 evidence.

The current frontend Sketch collects entities, patterns and an optional
open chain; __exit__ freezes SketchIR without dimensions or projections.
The current neutral and backend owners already implement exact original
curve/point selection, explicit seeds, anchors, driving dimensions,
geometric relations, observed binding and solver acceptance.

| Function | Accepted internal scope | Public package |
| --- | --- | --- |
| Original curve, vertex, center and local datum references | S147, exact local indices and shared adjacent endpoints | Owner-checked handles and named/member selection |
| Driving dimensions | S148, line length/angle, circle or arc radius/diameter, signed arc sweep | Expose existing typed operations |
| Geometric relations | S149, H/V line or point pair, point coincidence, line parallel/perpendicular, line/round equality | Expose existing operand contracts |
| Coordinates and additional relations | S150, positive X/Y vertex coordinate, connected tangent, point-on-curve | Expose existing operand contracts |
| Open related paths | S151, numeric three-point open arcs, length/radius/sweep and tangent | Include open chains and downstream contour flange; retain fixed-endpoint legacy chain |
| Cross-sketch projection | S152/S153, earlier direct extrusion original circle/line, same plane, linked construction curve and point-on-curve | Following reference package; do not rebuild or duplicate the internal path |

## Candidate authoring API (review, not implemented)

Use the established S148 proposed direction: opt in to numeric solver
seed geometry explicitly, then select owner-local authored members and
declare driving intent. Reuse Shape2D/Path2D and OpenSketchChain handles.
A possible API uses one typed dimension operation and one constraint
operation with small semantic conveniences where already present in the
production modeling idiom; do not add one independent execution path
per relation. Choose exact spelling before implementation.

```python
# Proposed public source, not a working CBPF API yet.
# radius_mm is an ordinary editable length parameter.
with Sketch("RelatedCircle", plane=Plane.XY) as sketch:
    circle = Circle2D(d=10).move(x=2, y=3)
    sketch.solve_geometry(circle)
    sketch.anchor(sketch.center(circle))
    sketch.dimension(sketch.curve(circle), kind="radius", value=radius_mm)
model = sketch.extrude(5)
```

The diameter 10 and center (2,3) are initial solver seed coordinates,
not an additional driving size. The center is fixed by an explicit
anchor and the radius by the declared parameter. No symbolic seed
expression may be silently evaluated to a constant. For a closed Path2D,
segment and vertex selection by authored name or index must resolve
to the existing exact shared endpoint/member addresses. For open chains
the sole source uses the existing None entity address internally;
public callers do not see this encoding. Local origin is a semantic
point, not a duplicate authored vertex.

Candidate review decisions:
- Keep the ordinary Sketch constructor and coordinate-driven default
  unchanged. Explicit solve_geometry(source...) is the earlier design
  candidate, not an instruction to automatically solve all sketches.
  Current IR requires every seed in the sketch to be declared in order;
  validate complete scope on context exit. Do not mix fixed legacy
  coordinates with solver seeds until supported.
- Use owner-local frontend references, not exported raw SketchReferenceIR
  as a transferable handle. Named selections must address authored
  geometry rather than generated or trimmed boundaries.
- Allow dimension/constraint declarations only inside the active owning
  Sketch; finalize to immutable SketchDimensionsIR once. Keep current
  numeric seed, point anchor, operand role, duplicate and conflict
  validation. Reject unsupported inputs before registering a completed
  sketch; no half-registered model roots.
- Preserve explicit typed length/angle/coordinate values and use the
  existing dimension conversion. A declared dimension is driving;
  do not infer constraints or silently substitute a measured value.
- Review whether three-point open arc creation requires one additional
  public SketchChain method; reuse ArcThroughSegmentIR and current
  OpenChainIR. Do not alter tangent_arc_to's existing meaning.

## Actual implementation owners

| Current source | Intended impact |
| --- | --- |
| frontend/sketch.py Sketch.__exit__, _append, _replace_entity, _pattern_source | Extend the existing authoring/freeze path. The current Shape2D owner and entity index provide the precedent for exact owner checks. Keep context reset and successful register ordering. |
| frontend/sketch.py SketchChain and OpenSketchChain | Reuse the current single open-chain lifecycle. Verify the final chain handle and shared original endpoint semantics; no second chain builder. |
| ir/sketch_reference.py sketch_reference, resolve_sketch_reference, endpoint_reference | Existing exact address construction and validation. Public handles normalize here, not in an additional coordinate registry. |
| ir/sketch_dimensions.py SketchDimensionsIR and its three typed dimension records, SketchGeometricConstraintIR | Existing typed value, seed, anchor and operand validation. Retain all backend-neutral serialization. |
| ir/sketch.py SketchIR | Existing optional dimensions/projections; attach the completed related contract through the ordinary sketch construction. Legacy source without declarations remains unchanged. |
| backend/solidcraft/sketch_dimensions.py and executors/sketch.py | Existing measured reference binding, application order and zero-DOF acceptance. No new solver, geometry kernel or execution route. Only change code if a concrete public integration defect is demonstrated. |
| Public exports, API descriptions and examples | Document exactly supported modes, seed vs driving meaning, ownership and current limits. Keep public source examples executable and independently verified. |

Current accepted seed scope: unshifted, unrotated standard plane,
unpatterned supported numeric circle/contour or sole open chain.
Current exact restrictions include generated fillets and members,
foreign/stale references, point merge without preserved identity,
positive-only driving vertex coordinates, connected tangent only,
and final fully constrained geometry for downstream material. Do not
classify these as permanent backend restrictions without direct evidence.

## New coverage candidates, not required reimplementation

Audit #1106 sections 22–23 separate additional operand modes from the
existing accepted semantics. Review the following concrete gaps as part
of the functional family, after the public contract and dependency review:
line–round perpendicular, general tangent without connected joint,
midpoint, collinear, concentric beyond equivalent center coincidence,
symmetry, and signed/zero driving point coordinate. Distinct driven
dimensions, curvature continuity, pierce, tolerance/fit metadata and
live mode conversion require their own measured applicability and scope
decision. Automatic constraint inference and interactive mutation are
not prerequisites for explicit declarative authoring. Do not promise
additional modes merely because an upstream command exists. If the
evidence supports a bounded extension with the existing solver owner,
include it in the same functional work package rather than open a step
per relation.

## Independent acceptance

Existing tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py
is the accepted evidence corpus. Do not duplicate its entire matrix in
frontend tests. The new acceptance concern is public authoring through
ordinary source, retaining exact neutral intent and observed results.

| Representative public scenario | Existing backend evidence and independent expected result |
| --- | --- |
| Circle size and anchor | test_circle_driving_size_and_solid_edit: fixed center (2,3), radius 7→9, extrusion 5; V=5*pi*r², stable curve ID after save/reopen |
| Closed orthogonal profile | test_geometric_rectangle_extrusion: seed slightly skewed, explicit vertex anchor, four H/V relations and two independent dimensions; width/height 10/15→12/17, V=5*w*h, exact four connected vertices |
| Line size and angle; point alignment; equal geometry | Existing line, alignment and equality witnesses; public source must lower to the same typed relationship and independently measured geometry |
| Related circular arc | test_related_arc_chord_edits and test_connected_line_arc_tangents: preserve signed sweep, original endpoint identity and independent radius/length edit |
| Crown revolve | test_related_crown_revolve and impossible geometry refusal: same solver intent and independent solid measurements, no new revolve implementation |
| Open related contour flange | test_related_major_roll_contour: major 262-degree return roll, edited radius/sweep and developed length, retained contour identity |
| Source-only refusals | Foreign owner, generated/trimmed member, symbolic numeric seed, missing declaration, wrong operand, duplicate relation, conflicting size, invalid context, failed finalization without registered partial root |
| Compatibility | Existing coordinate-driven Sketch, pattern and chain examples retain their serialized IR, geometry and public calling syntax |

Ordered work: review exact public authoring syntax and bounded additional
modes; document the approved change; implement public binding and freeze;
run cheap source/IR tests and representative saved geometry witnesses;
complete the ordinary full acceptance and immutable snapshot as one
functional milestone. No new architecture audit, no runtime or MAIN
change, no modifications to accepted snapshots.

## Public contract refinement — review candidate

The current Shape2D handle retains an owning Sketch and a stable entity
index. Movement inside the owning active Sketch updates the existing
entity slot rather than returning an independent value. Therefore a
relation reference should retain the exact Sketch owner plus authored
local address. Resolve the current original member again at finalization
so a permissible seed translation does not invalidate its identity, while
a changed/rounded/removed unsupported member is refused. Do not retain
a raw engine curve ID or a second copy of the initial coordinates.

Use the current sketch_reference and endpoint_reference functions against
an unregistered snapshot of the active author's current source entities
for early validation. Freeze one actual SketchIR with the completed
SketchDimensionsIR at successful context exit. Do not register temporary
sketch snapshots or emit backend commands from authoring methods.

The pinned production Forge sketch.py (bd9f4a4, lines 498–578) exposes
segment(profile, index), horizontal, vertical and length. It establishes
the owner-local selection meaning, not a requirement to duplicate every
convenience method. Review the following compact candidate vocabulary:

| Intent | Candidate public form |
| --- | --- |
| Explicit solver seed mode | sketch.solve_geometry(*sources) |
| Original straight/arc segment or whole round curve | sketch.curve(source, member=None) |
| Named or indexed original vertex | sketch.vertex(source, member) |
| Original round/arc center | sketch.center(source, member=None) |
| Shared start/end of one curve | sketch.endpoint(curve, end=True/False) |
| Local origin for coincidence | sketch.origin |
| Fixed seed point | sketch.anchor(point) |
| Driving typed size/angle/sweep/coordinate | sketch.dimension(target, kind, value, axis=None) |
| Geometric relation | sketch.constraint(kind, *operands) |
| Open three-point arc | chain.arc_through_to(end, through=...) |

The public spelling remains for approval. One curve selector supports
both existing segment and whole-round-curve semantics; only add
segment or orientation/length conveniences if explicitly desired.
Do not expose an axis handle as a currently supported constraint operand
when the neutral relation validation does not admit it.

A representative closed source can use the existing Path2D named start
and segment constructors. The following candidate matches the measured
S149 rectangle test's geometry and dependencies:

```python
# Proposed public source, not a currently executable CBPF model.
from cbpf import Close, LineTo, Parameter, Path2D, Sketch, Start

width_mm = Parameter("width_mm", 10)
height_mm = Parameter("height_mm", 15)

with Sketch("RelatedRectangle") as sketch:
    profile = Path2D([
        Start(0, 0, name="a"),
        LineTo(10, 0.2, name="bottom"),
        LineTo(10.3, 15, name="right"),
        LineTo(-0.2, 14.8, name="top"),
        Close(name="left"),
    ])
    sketch.solve_geometry(profile)
    bottom = sketch.curve(profile, "bottom")
    right = sketch.curve(profile, "right")
    top = sketch.curve(profile, "top")
    left = sketch.curve(profile, "left")
    sketch.anchor(sketch.vertex(profile, "a"))
    sketch.constraint("horizontal", bottom)
    sketch.constraint("vertical", right)
    sketch.constraint("horizontal", top)
    sketch.constraint("vertical", left)
    sketch.dimension(bottom, "length", width_mm)
    sketch.dimension(right, "length", height_mm)
model = sketch.extrude(5)
```

The deliberately skewed numeric coordinates seed the solver; the two
driving parameters define the final dimensions. The expected initial
volume is 750 mm³. Changing width to 12 and height to 17 yields
1020 mm³, with four exact connected sides and an unchanged anchored
vertex. This demonstrates new public modeling behavior without
reimplementing the already accepted rectangle solver witness.

The explicit seed declaration should not change existing coordinate-
driven source or patterns. A symbolic input used as a seed is refused,
not evaluated and frozen. Check incomplete declarations, duplicate seed
sources, foreign owner handles, anchor/constraint conflicts and wrong
curve/point roles at the earliest reliable layer. Ensure finalization
failure restores the active authoring context and does not register a
half-completed sketch.

No product implementation or new numbered milestone is authorized by
this design.
