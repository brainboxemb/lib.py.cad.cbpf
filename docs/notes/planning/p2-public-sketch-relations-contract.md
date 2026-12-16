# P2 — Public sketch relations: revised public contract

Design for review, 2026-12-16. Refs #947/#948, #957, #959, #1115,
accepted Changes 0413–0419. Reconciled with accepted S183 and its
completion review on DEV 4630efa4. This document replaces the earlier
public API proposal, not the accepted internal solver or research
evidence. The [previous design revision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/82e47b92ffc0f5acea515856088a63989d047666/docs/notes/planning/p2-public-sketch-relations-contract.md)
retains the detailed earlier review and direct experiment history.
No new public API or numbered implementation is approved by this edit.

## 1. Functional intent

A model author draws geometry, selects its existing authored members and
adds driving dimensions or geometric relationships. The public API must
describe those modeling operations, not the execution sequence of the
solver. The existing coordinate-driven Sketch remains the default.

The maintainer questioned solve_geometry at 15:18 UTC. The review
identified further avoidable public abstractions, including generic
string dispatch, duplicated contour selectors and the missing distinction
between a named contour vertex and an internal solver address.

| Earlier proposal | Revised decision | Reason |
| --- | --- | --- |
| sketch.solve_geometry(*sources) | Remove | Declaring a relationship is sufficient explicit modeling intent. The internal numeric seed inventory is derived. |
| sketch.curve(source, member) | Remove | Use the circle/sole line itself or the existing named segment collection. |
| sketch.vertex(source, member) | Remove | Use the existing named vertex collection. |
| sketch.center(source, member) | Use circle.center or arc.center | A center belongs to the geometry being selected. |
| sketch.endpoint(curve, end=True) | No separate Sketch selector | Existing authored vertices already identify shared endpoints; expose start/end on a segment only if needed as equivalent aliases. |
| sketch.anchor(point) | sketch.fix(point) | The actual accepted command fixes selected points. Do not imply whole-curve fixation. |
| sketch.dimension(target, kind, value, axis=None) | Semantic dimension methods | Explicit typed operands, units and callable signatures instead of string-dispatched mode combinations. |
| sketch.constraint(kind, *operands) | Semantic geometric methods | A direct public operation for each supported SolidCraft relationship; no untyped public dispatcher. |
| chain.arc_through_to(end, through=...) | chain.arc_to(through=..., end=...) | Align with the existing ArcTo authoring vocabulary; preserve tangent_arc_to. |

These are public design choices, not separate implementation paths.
Internally the existing typed dimension records, geometric constraint
record, seed validation and pair command remain the owners.

## 2. Public API proposed for approval

### Geometry references

| Expression | Meaning |
| --- | --- |
| circle | The circle's single original curve |
| circle.center | The center point of the original circle |
| profile.segments["bottom"] | Existing named segment reference |
| profile.vertices["a"] | Existing named vertex reference |
| arc.center | Center of an original circular arc segment |
| sketch.origin | Local sketch origin |
| line | The single line returned by sketch.line |
| chain.segments["line1"] | Named segment of a finished open chain |
| chain.vertices["vertex1"] | Authored point of a finished open chain |

Path2D and Contour2D already expose segments and vertices as read-only
NamedReferences mappings. Reuse those public collections and existing
SegmentReference/VertexReference types. Do not introduce a parallel
public selection API merely for sketch relations. OpenSketchChain gains
the equivalent named collections; its segment names retain current
builder allocation and vertex names are deterministic in authored order.
Names select original geometry, not automatically generated fillets.

Circle center and arc center need one narrow point-reference representation,
not a new general reference hierarchy. The existing origin is a datum,
not an authored vertex. Do not offer arbitrary coordinate tuples as
substitutes for an exact reference.

### Driving dimensions

| Method | Supported target and value |
| --- | --- |
| sketch.length(line, value) | Original straight segment; positive length in mm |
| sketch.radius(circle_or_arc, value) | Original circle or three-point arc; positive radius in mm |
| sketch.diameter(circle_or_arc, value) | Original circle or three-point arc; positive diameter in mm |
| sketch.angle(line, value) | Original line heading in local plane, degrees |
| sketch.sweep(arc, value) | Signed nonzero arc sweep with absolute value below 360 degrees |
| sketch.coordinate(point, *, axis, value) | Original vertex, Axis.X or Axis.Y; currently positive coordinate in mm |

The last method deliberately describes the existing positive-coordinate
contract rather than silently treating a signed SolidCraft sided
distance as an absolute signed coordinate. Zero and negative absolute
coordinates are not approved by the existing evidence; axis uses the
existing Axis enum, not a new enum or string vocabulary. Circle centers
are not silently admitted as coordinate targets when the accepted IR
requires a vertex. Radius and diameter are mutually exclusive driving
sizes for the same curve.

### Geometric relationships

| Method | Operand contract |
| --- | --- |
| sketch.fix(point) | One original vertex or circle/arc center |
| sketch.horizontal(line_or_point, other=None) | One line or two points |
| sketch.vertical(line_or_point, other=None) | One line or two points |
| sketch.coincident(point, other) | Two distinct point addresses; origin where eligible |
| sketch.parallel(line, other) | Two lines |
| sketch.perpendicular(curve, other) | Two lines, or measured line/circle in either order |
| sketch.equal(curve, other) | Two lines or two supported round curves |
| sketch.tangent(curve, other) | Connected line/arc or arc pair; measured disconnected line/circle |
| sketch.point_on_curve(point, curve) | Original point and original curve |
| sketch.collinear(line, other) | Two original straight segments |
| sketch.midpoint(point, line) | Original point and original straight segment, not its own endpoint |

The names mirror distinct modeling operations. Each method delegates to
one existing typed dimension or relationship owner. No separate public
DimensionKind/ConstraintKind enumeration, generic public dispatcher,
solver manager, manual solve call or editable engine identifier.

Fix is deliberately point-only. Do not advertise a fixed line, fixed
circle or whole-sketch lock. General disconnected arc tangency,
symmetry, two-line midpoint, construction-guide authoring and driven
measurements are not established by the current bounded contract.

### Open-chain geometry

Retain line_to, tangent_arc_to and finish. Add the three-point counterpart
to the existing Path2D ArcTo:

~~~python
chain.arc_to(through=(12, 4), end=(10, 8))
~~~

It uses existing ArcThroughSegmentIR and point conversion. This is a
builder fragment, not a complete related sketch. Finish yields the
existing OpenSketchChain and its named geometry, available before
relationships are declared. The current restriction that open
three-point arcs require a complete related sketch remains in force.
Do not change the fixed-endpoint tangent_arc_to contract.

## 3. Representative public source

All snippets in this design are proposed S184 source, not implemented
API examples. A simple parameterized circle without relationships should
continue using Circle2D(r=radius_mm). The example below illustrates
explicit fixation and driving dimensions, not a replacement for direct
parametric primitives.

~~~python
from cbpf import Circle2D, Parameter, Sketch

radius_mm = Parameter("radius_mm", 7)

with Sketch("RelatedCircle") as sketch:
    circle = Circle2D(d=10).move(x=2, y=3)
    sketch.fix(circle.center)
    sketch.radius(circle, radius_mm)

model = sketch.extrude(5)
~~~

The numeric diameter 10 and center (2,3) are initial geometry for this
related sketch. Fix retains the center; radius is independently driven.
At radius 7 the solid volume is 245*pi mm³; at radius 9 it is 405*pi
mm³. The curve identity and fixed center survive saved parameter edits.

A related closed contour reuses Path2D's existing named segments and
vertices instead of inventing new sketch-level selectors.

~~~python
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

    bottom = profile.segments["bottom"]
    right = profile.segments["right"]
    top = profile.segments["top"]
    left = profile.segments["left"]

    sketch.fix(profile.vertices["a"])
    sketch.horizontal(bottom)
    sketch.vertical(right)
    sketch.horizontal(top)
    sketch.vertical(left)
    sketch.length(bottom, width_mm)
    sketch.length(right, height_mm)

model = sketch.extrude(5)
~~~

The skewed initial contour is solved into a 10 × 15 mm rectangle.
Changing the two dimensions to 12 and 17 gives a 1020 mm³ extrusion,
instead of the initial 750 mm³. Its four connected vertices remain
exactly connected and the anchored vertex remains at the origin.

Rectangle2D already expresses a coordinate-driven primitive with
length and width parameters. Its current IR is not a related seed
family. Do not claim that sketch.length(Rectangle2D(...), ...) selects
a unique side, or silently convert all rectangles into contours.
Use explicit Path2D for the qualified freely related rectangle case.
Additional primitive families require measured topology/ownership
coverage, not a speculative generic profile conversion.

## 4. Authoring semantics and compatibility

The first explicit fix, dimension or geometric relationship opts the
whole Sketch into the existing related-sketch contract. Merely selecting
a segment, vertex or center does not change authoring mode. An ordinary
coordinate-driven sketch without these declarations retains its exact
legacy serialized intent, parameter expressions and behavior.

On context exit, derive seed_sources from the final existing ordered
entity collection (or the sole finished open chain). Keep the internal
explicit seed inventory in SketchDimensionsIR; do not make the user
repeat it. Numeric initial geometry is not silently fixed. The resulting
related sketch must meet the existing complete solve contract: zero
remaining DOF, fully constrained, no failing relations. Insufficient
or incompatible relationships are errors, not an instruction to guess
additional constraints. A fix-only or dimensions-only declaration must
still satisfy the existing neutral completeness and backend acceptance
rules; do not promise arbitrary partial-sketch workflows.

A symbolic coordinate or size in a related seed cannot be silently
evaluated and discarded. Reject it with a diagnostic identifying that
source and explaining that the parameter belongs in a driving
dimension. No mixing of legacy coordinate-driven and freely related
entities is inferred. This whole-sketch mode is a meaningful behavior
change, explicitly documented and tested rather than hidden behind
an internal setup method.

Keep the accepted standard-plane, unpatterned, unshifted, unrotated
numeric circle/contour or sole open-chain scope. Generated rounded
vertices, unsupported primitives and foreign/stale references are
refused. Do not promise related sketches on arbitrary construction
planes merely because those planes exist elsewhere in CBPF.

## 5. Implementation owners and exact references

| Owner | Implementation obligation |
| --- | --- |
| frontend/sketch.py | Collect explicit declarations in the existing active context. Public semantic methods delegate to shared private declaration helpers. Derive the seed inventory and freeze one validated SketchIR on successful exit. |
| frontend/primitives2d/contour.py and frontend/named_references.py | Retain existing named contour selection. Extend equivalent collections to the finished open chain without altering existing Shape consumers. |
| shared/geometry/contour_reference.py | Reuse existing SegmentReference and VertexReference (exact source/index/name). Add only the narrow center-point reference if needed. No new generic selection registry. |
| ir/sketch_reference.py | Reuse exact original address normalization, shared endpoint mapping and role validation. Structural resolution must work on the existing authored entities/open chain before final related validation. |
| ir/sketch_dimensions.py | Existing length, angle, coordinate and geometric records, seed checks and duplicate/role validation. Extend only the four measured additional relation roles. |
| backend/solidcraft/sketch_dimensions.py and executors/sketch.py | Existing point fix, dimension application, exact pair binding, inspection and zero-DOF acceptance. Extend existing observed role checks for measured added kinds. No new solver. |

The existing Shape2D handle retains an owning Sketch and its stable
entity slot. Its to_ir requires completed authoring, so active
selection must use the existing owner/index path rather than call
to_ir. A named SegmentReference or VertexReference contains the
exact immutable source object, not a Sketch owner. At declaration,
resolve it to precisely one current authored source by identity;
validate the name/index and reject stale snapshots, equal-valued
foreign sources or ambiguity. Do not change reference equality or
make a coordinate lookup. Normalize to the existing owner-relative
IR address for duplicate detection. A direct Circle2D operand uses
its exact owner/index; a direct line operand must be the exact
finished one-segment chain. Center and origin operands likewise
require exact owner/source validation.

Selection alone can also occur on coordinate-driven geometry.
A successfully completed source retains exact original member
references for the following associative-reference package. The
receiving sketch validates the earlier source identity; it must
not treat an earlier relative address as its own entity index.

A reference taken before a contour transformation may refer to a
stale immutable source. Do not silently rebind it by equal names
or coordinates. A declaration already normalized to an authored
slot must be checked against the final source; supported movement
preserves the original topology, while changed or unsupported
member identity is refused. No fixed coordinates are copied into
an address.

Do not construct temporary SketchIR objects solely to select
geometry. SketchIR rejects an open three-point chain without
complete dimensions; partially assembled dimensions also fail
final validation. Extract the existing structural resolver to
accept the current original entity tuple and optional finished
OpenChainIR, with existing SketchIR entry points delegating to
it. This removes a real authoring dependency without bypassing
the final validation or adding a second sketch model.

The final SketchIR is validated before assigning self._intent
or registering the completed sketch. Preserve context restoration
on every exception. Reuse existing scalar/unit conversion;
do not evaluate a driving parameter to an initial numeric value.
Use existing typed records and exact role checks, not independent
implementations of each public method.

## 6. Measured scope and limitations

Research #1120 passed 9/9 at 19d82d48 (run 49782174518),
then 15/15 at be007dce
([run 49783448280](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49783448280)).
The earlier design revision retains detailed results, formatting
failures and source references. Four additional relation families
were measured using original supported seed geometry, not solely
construction guides:

| Relation | Direct result and boundary |
| --- | --- |
| Perpendicular | Line/circle in both orders; center follows supporting line. Not an arbitrary line/arc or round/round extension. |
| Disconnected tangent | Line/circle in both orders, center distance equals editable radius. Existing connected line/arc and arc/arc retained. |
| Collinear | Two original lines, editable dependent contour retains line alignment. |
| Midpoint | Original point follows half the editable line length. Its own endpoint is refused. Two-line helper-point variant is not the same operation. |

The backend already has an exact pair command. Extend its role and
observed operand checks for these measured families. Distinguish
circle from the broader internal round category; do not widen
unsupported disconnected arc combinations by accident. Midpoint
has point-first public ordering, consistent with point_on_curve.

The negative-coordinate research showed that SolidCraft flips the
seed side for a negative dimension input and stores its positive
magnitude, rather than setting a signed absolute coordinate. Do
not relax the positive neutral domain without a separately verified
signed coordinate contract.

Symmetry, general construction guides, general disconnected arc
tangency, driven dimensions and dynamic relation editing remain
unapproved. Cross-sketch projection and associated construction
references remain the following functional package (#1118).
No new runtime, MAIN or accepted snapshot changes.

The pinned production SCPF frontend at 538faa7e exposes segment,
horizontal, vertical and length. Retain the semantic constraint
operations; CBPF already has a more direct named contour selection
interface, so do not import a second segment-selection convention
from production. Full production point-mutation behavior is
not inferred.

## 7. Acceptance and implementation sequence

| Layer | Witness and independent expectation |
| --- | --- |
| Public compatibility | Existing numeric/symbolic coordinate-driven sketches, patterns and chain source unchanged; selection alone does not activate related mode. |
| Public authoring | No explicit seed setup; derive all original sources in order. Fix and each semantic method lower to the same typed intent with exact units and dependency retention. |
| Reference ownership | Existing named contour/chain collections; equal-valued foreign sources, stale snapshots, rounded vertices, wrong operand roles, duplicate references refused. |
| Scope and atomicity | Unsupported/symbolic seed, incompatible plane/pattern, incomplete declarations and failed finalization leave no completed sketch root; context resets. |
| Related geometry | Fixed-center circle (r=7→9), skewed rectangle (10×15→12×17), line/angle, equal geometry and connected arcs. Verify solved geometry, DOF, stable identities and independent analytic volumes after save/reopen. |
| Open chain | Finish numeric three-point arc, select named geometry before declaring relationships, then qualify the existing related contour-flange case (major return roll, edited radius/sweep and developed length). |
| Additional relationships | Four original-seed families above; exact measured operand identity and independent geometry; reject unsupported subtype and own-endpoint midpoint. |
| Extrusion integration | Retain S183 independent finite endpoint dependencies on an explicitly related profile; preserve existing material and selected-profile contracts. |
| Existing evidence | Retain S147–S153 solver/projection suite and all earlier gates. Public tests qualify authoring rather than duplicate the entire solver suite. |

After review, record the approved public contract in the change-first
process and implement the existing owner path as one substantial
functional package. First qualify public source and neutral lowering,
then representative saved-edit geometry and ordinary full acceptance.
Do not turn semantic methods into independent architecture workstreams.
