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

Reuse the current sketch_reference and endpoint_reference structural
resolution against the active author's current original sources for
selection. Freeze one actual SketchIR with the completed
SketchDimensionsIR at successful context exit. Do not construct or
register an incomplete SketchIR: the open three-point arc case requires
complete dimensions on the final sketch (see implementation preflight
below). Authoring methods do not emit backend commands.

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


## Additional relationship feasibility (direct SolidCraft evidence)

[Research #1120](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1120)
at 19d82d48 passed **9/9** direct cases in
[run 49782174518](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49782174518).
The first run 49782057747 stopped at formatting; the correction did
not change geometric assertions. All successful cases inspect the
actual solved DOF and stable constraint/curve identities; cylinder
cases also verify independent analytic volume and bounds after parameter
edits and cold reopen.

| Additional relation | Measured result | Public/neutral consequence |
| --- | --- | --- |
| Perpendicular line–circle | Both operand orders; fixed guide, independently moved center and radius, center lies on the guide's supporting line | Expand current line–line role only for measured line–round source combinations; two round curves remain refused |
| Disconnected tangent | Both orders; fixed guide and moving circle; center's perpendicular distance equals editable radius | Do not impose the existing connected-joint requirement on a genuinely disconnected tangency; retain exact connected-arc behavior |
| Collinear | Both line orders; fixed guide, dependent start and length independently editable | Distinct relation from parallel; bind the existing pair command and verify actual line indices |
| Point-to-line midpoint | Both orders; center follows half the editable guide length and own radius is independent | One original point/line pair, one stable midpoint relation; distinguish from point-on-curve |
| Self midpoint | Own endpoint refused; curve, point and constraint inventories and DOF unchanged | Reject collapsing own-member operand early |

The guides in these direct probes are construction lines, not new
public CBPF seed geometry. Current related SketchIR accepts circles,
unrounded closed ContourIR or a sole open chain. Do not silently add
mixed construction-chain authoring as a prerequisite to the public
solver slice. Qualify additional relationship roles with actual
supported source combinations, or review the required construction
geometry intent explicitly. A direct solver command passing is not
evidence that a particular public profile or topology combination
can be authored.

### Concrete reuse and remaining distinctions

Current `SketchPairConstraintCommand` already emits an exact pair
and refusal policy; `bind_constraints` already binds original member
or projected curve IDs through the existing sketch owner. The new
perpendicular, collinear, disconnected tangent and single
point-to-line midpoint candidates can use that path if their neutral
roles and observed result schema match. Extend the existing
`verify_arc_constraints` exact operand verification to the relevant
additional pair kinds rather than introduce a second verifier. A
midpoint uses the actual observed point and line indices (p/l);
perpendicular, tangent and collinear use the actual pair (a/b).
Do not reinterpret a curve reference as a point or normalize operands
by evaluated seed coordinates.

Two-line midpoint is different: pinned sketch.rs:4772–4845 can create
a shared helper point and two Midpoint constraints. The current
`verify_constraint` only admits one new relation; this operation
requires an explicit observed multi-result contract. Symmetry has an
additional axis/center role. The current frozenset duplicate key is
appropriate for symmetric pair declarations, not for ignoring which
third operand is the symmetry axis. Review those exact roles before
widening. General construction geometry, driven measurements, and
solver parameter sign semantics are not automatically approved by the
nine cases.

The design branches #1114 and #1115 were synchronized with DEV
022d1739 without force-pushing, changing the proposals' diffs or
bypassing CI. The earlier stale base/head refusals are retained;
documentation run 49781307065 passed on the synchronized #1115
head e32a3eed.


### Additional original-seed replay and coordinate boundary

Research #1120 revision be007dce, [run 49783448280](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49783448280), passed **15/15 cumulative direct cases**, including six further witnesses. Perpendicular and disconnected tangent were reproduced between an original closed contour line and a separate circle, with explicit circle-profile extrusion, independent center and radius edits, unchanged contour and stable constraint/curve/feature IDs. A single original open chain follows its earlier line midpoint after independent width/height changes. Two disjoint original closed contours retain collinearity while the moving rectangle's start, width and height independently change; its selected material profile has analytic volume and bounds. These cases remove the need to introduce mixed construction-guide authoring solely to expose these four relation types. Public seed eligibility and result selection must still be verified through existing CBPF owners.

Two additional cases demonstrate why a signed coordinate cannot be implemented by merely permitting a negative value in SketchCoordinateDimensionIR. Pinned SolidCraft's horizontal distance relation interprets a negative input as a request to flip the current seed side; it stores the positive magnitude as an expression (here -(coordinate_mm)). A negative input applied to a negative seed puts the endpoint on the positive side, while the same input on a positive seed puts it on the negative side. Both retain the resulting side across independent negative parameter edits and reopening. The existing CBPF coordinate relation is an authored positive coordinate with an exact position check. Preserve that contract; review explicit sided distance or a signed absolute-coordinate implementation separately rather than silently mapping one meaning to the other. See pinned sketch.rs:5534,5813 and model.rs flip_for_negative_dimension.

The first expanded run 49783120310 stopped at formatting before geometry. Correction be007dce changes only formatting; no acceptance assertion removed.


## Pinned production contract comparison

The existing accepted S95 inventory pins production SCPF at
538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Its actual
[sketch frontend](https://github.com/brainboxemb/lib.py.cad.scpf/blob/538faa7e999b5b40c111d1a7c105bbceb15c7ce5/cadlib/src/scpf/frontend/sketch.py)
provides segment(profile, index), horizontal(segment), vertical(segment)
and length(segment, value) (lines 498–578), with owner-checked segment
handles and an explicit sketch authoring context. It also exposes a
separate move_points operation and fluent profile/chain builders.

Preserve the equivalent owner-local relation and driving-length behavior,
but do not transplant the production profile/chain or point-mutation
implementation. CBPF already has declarative Path2D, original-member
addresses, explicit solver seed records and accepted typed solver
binding. Public exposure of those records is the bounded change. The
additional measured relations in #1120 are extensions beyond the listed
production segment methods. Keep compatibility of current CBPF
coordinate-driven examples and explicit new solver intent; no migration
of existing models is proposed. Production move_points and full fluent
builder compatibility remain distinct, not silently declared equivalent.

The pinned source comparison is not approval of any proposed new public
spelling. Once that contract is approved, implement the existing
frontend-to-IR ownership route; do not rebuild the S147–S153 solver.


## Proposed implementation-ready relation inventory

This is a contract refinement for review, not a numbered milestone or
implementation authorization. The current neutral records and their
role checks are the source of the accepted local relationship behavior.
Use one public dimension method and one public constraint method with
the following explicit vocabulary; do not make a parallel solver API.

### Driving dimensions

| Kind | Target | Initial domain | Existing neutral record |
| --- | --- | --- | --- |
| length | Original straight segment | Positive length (mm) | SketchLengthDimensionIR |
| radius | Original circle or three-point arc | Positive length (mm) | SketchLengthDimensionIR |
| diameter | Original circle or three-point arc | Positive length (mm) | SketchLengthDimensionIR |
| angle | Original straight segment | Finite local heading (deg) | SketchAngleDimensionIR |
| sweep | Original three-point arc | Signed nonzero sweep, abs < 360 deg | SketchAngleDimensionIR |
| coordinate | Original vertex; explicit axis x or y | Positive local coordinate (mm) | SketchCoordinateDimensionIR |

Only coordinate accepts the axis keyword. Radius and diameter share the
existing mutually exclusive circular-size role. A supplied parameter
remains a typed expression; do not evaluate it into a seed or introduce
a different parameter model. The observed positive-coordinate check is
retained. Negative and zero absolute coordinate input is not an alias
for the backend's sided distance operation.

### Geometric relations

| Public kind | Operand role | Candidate scope |
| --- | --- | --- |
| horizontal, vertical | One line, or two points | Already accepted |
| coincident | Two points (including local origin where eligible) | Already accepted |
| parallel | Two lines | Already accepted |
| perpendicular | Two lines; line and circle in either order | Existing line pair, measured extension #1120 |
| equal | Two lines or two supported round curves | Already accepted |
| tangent | Connected line/arc or arc pair; disconnected line/circle in either order | Existing connected cases, measured extension #1120 |
| point_on_curve | Point first, original curve second | Already accepted; projection in following reference package |
| collinear | Two original straight segments | Measured extension #1120 |
| midpoint | Original point first, original line second | Measured extension #1120; no helper-point or line-line overload |

Anchor accepts an original vertex or round center, not an axis, projected
curve or origin. A local origin handle can be used as a coincidence
operand but is not a second authored vertex. Do not equate equal seed
coordinates with a shared endpoint. For midpoint, refuse either endpoint
of its own line; the measured backend command supports both orders but
one public ordering matches the existing point-on-curve contract.
General round-round disconnected tangency, symmetry, two-line midpoint,
construction-guide authoring and driven dimensions are not established
by the current candidate. Keep them separately recorded rather than
silently accepting them through a generic string.

### Frontend lifecycle and exact member ownership

The current Sketch has a single-use context and freezes its list of
entities, patterns and optional chain in __exit__. Shape2D retains
_owner and _index; _replace_entity updates the owned slot during
authoring. SketchChain.finish returns an OpenSketchChain with the
exact immutable chain and owner. Reuse these facts for the following
implementation sequence after approval:

1. Maintain one declaration collection on the existing Sketch. Require
   the active exact owner for solve_geometry, selectors, anchors,
   dimensions and constraints. A selected handle may be retained after
   successful context exit for the following associative-reference
   package; selection itself does not opt a sketch into solver mode. Resolve a Shape2D source via its owned
   index and current entity; require the exact finished chain intent
   for OpenSketchChain. Do not compare source values or coordinates.
2. Normalize a named or indexed member with the existing
   sketch_reference and endpoint_reference functions. They already
   distinguish contour vertices, line/arc members, original round
   curves and shared closing endpoints. Open-chain segment names are
   generated by the current builder; vertex indices are sufficient.
   A handle carries the exact owner and relative address, not the
   mutable source instance or a SolidCraft identity.
3. Use the existing structural resolver on the current authored
   entity collection and finished chain for selection. Preserve current
   diagnostics for unsupported references, wrong operand roles, rounded
   vertices and foreign owners. Validate complete role and seed contracts
   in declaration order at finalization; an incomplete or reordered
   declaration cannot create a partially related sketch.
4. Freeze existing SketchDimensionsIR once, in the ordinary successful
   __exit__ path, and register only the validated result. On any failure
   restore the context and leave no completed sketch or partial model
   root. Numeric coordinates remain the default when no declarations
   are present. Do not change current pattern, contour or open-chain
   behavior for coordinate-driven sketches.
5. For the new relations, extend existing role validation and
   SketchPairConstraintCommand binding. Keep current point-on-curve
   and connected arc assertions. Extend the existing observed pair
   verifier with actual kind/operand checks for perpendicular,
   collinear and midpoint; no duplicate constraint executor.
6. Reuse the current numeric ArcThroughSegmentIR and chain builder for
   the proposed arc_through_to method. The fixed-endpoint tangent
   arc remains a distinct accepted method.

### Acceptance matrix for the public delivery

| Layer | New obligation | Independent oracle |
| --- | --- | --- |
| Frontend | Named/indexed selection; same shared endpoint; owner, scope, duplicate and conflict refusals | Exact relative addresses and immutable intent, not engine indices |
| Frontend | Seed completeness, stale/rounded member, symbolic seed, failed finalization | No completed sketch registration; unchanged legacy serialization |
| Backend unit | Four added relation families and incorrect operand combinations | Exact command fields and observed pair roles; no new identity convention |
| Public source | Editable circle and skewed rectangle; related arc/revolve and open-chain flange | Parameter inventory; exact saved identity; analytic size, volume, sweep or developed length |
| Backend integration | Perpendicular, disconnected tangent, midpoint and collinearity with existing seed families | Solved coordinates, DOF, observed constraint identity and unchanged independent geometry |
| Regression | Existing coordinate-driven sketches, selected profiles, patterns and projections | Retain accepted source and backend evidence; no blanket replacement of previous tests |

The existing S147–S153 backend test corpus remains the primary witness
for solver behavior. The new public tests prove the authoring path
rather than repeat every internal case. This package can be one
functional milestone after S183; the exact public spelling and
additional role contract still require approval.


## S183 base reconciliation and implementation preflight

Reviewed against accepted DEV ef0fb26c, after S183 permanent
qualification and archive. The sketch reference, seed and constraint
owners remain applicable. S183 extends Sketch.extrude but does not
replace the Sketch authoring lifecycle. Preserve its new extent
arguments and parameter reachability in the related-sketch regression.

### Resolve a real authoring dependency before implementation

The earlier proposal to create an unregistered SketchIR for every
selector is insufficient for the accepted related open three-point arc
case. SketchIR.__post_init__ explicitly rejects an OpenChainIR containing
ArcThroughSegmentIR when dimensions is None. Passing a partially built
SketchDimensionsIR is not a solution either: its validation requires
complete seed declarations and a nonempty anchor/dimension or constraint
contract. A selector must be usable before the author can declare those
dimensions.

Keep both final validation rules. Extract the structural address
resolution already performed in ir/sketch_reference.py into shared
helpers operating on the existing original entity tuple and optional
finished OpenChainIR. The existing sketch_reference,
resolve_sketch_reference and endpoint_reference entry points delegate to
these helpers with their SketchIR entities/open_chain. The frontend
passes the current authored sources after checking the exact active
owner. This is a bounded reuse correction, not a second sketch model,
temporary fake constraint, public IR handle or validation bypass.
Revalidate all relative addresses and typed relationships once the final
SketchIR is constructed. Do not register an intermediate sketch.

The chain builder already freezes an OpenChainIR before registering a
Sketch. Its segment collection must admit the existing
ArcThroughSegmentIR(name, through) in addition to the current line and
fixed-end tangent arc variants. The existing OpenChainIR validates
connectivity, unique names and three-point geometry at finish; preserve
its restrictions and the final requirement for related seeds. The
proposed arc_through_to(end, through=...) should use the existing
point2d conversion and generated arc name; no new arc representation.
A symbolic seed remains rejected by the existing seed validator, even
if it has an initially numeric value.

### Exact role and validation details

- Shape2D.to_ir() accesses the completed owner, so selectors inside
  the active sketch cannot call it. Resolve _owner and _index against
  the current _entities slot, as _pattern_source already does.
- OpenSketchChain must match both its _owner and the current finished
  _chain._intent by identity. Its None entity address is distinct
  from an origin datum because SketchReferenceIR.kind identifies the
  reference domain.
- Dimension declarations instantiate the existing typed records with
  dimension_value (length/coordinate) or the established angular
  conversion and preserve unit_role metadata. Constructor checks
  validate arity and numeric domains; final SketchDimensionsIR.validate
  owns cross-declaration and source-role conflicts.
- Finalization must validate before assigning self._intent or calling
  register(self). Preserve the finally-based restoration of _ACTIVE
  even if construction fails. Do not publish a fake successfully
  completed sketch for an incomplete solver declaration.
- The current neutral 'round' role includes both Circle2DIR and
  ArcThroughSegmentIR. The measured new disconnected line/round
  tangency and perpendicular cases establish the circle subtype, not
  arbitrary arc combinations. Distinguish the subtype within the
  existing role validation; do not broaden the whole round category
  by accident. Connected line/arc and arc/arc continue to use exact
  shared endpoint identity.
- Midpoint's point-first contract must reject either endpoint of the
  same line by normalized endpoint address; origin is not an authored
  point in the proposed midpoint contract. Do not reject a distinct
  point merely because its seed coordinates coincide.

### Additional targeted acceptance witnesses

| Defect prevented | Regression |
| --- | --- |
| Circular dependency between selection and final dimensions | Build a numeric three-point open arc, finish the chain, select its curve and endpoint before declaring dimensions, then freeze and generate a contour flange using the existing S151 oracle. |
| Accidental use of incomplete Shape2D.to_ir | Select a moved owned circle in the active context; the address stays unchanged and the final seed uses the moved position. |
| Lost shared endpoint at contour closure | Last curve end and first curve start normalize to the same address; same coordinates in different entities do not. |
| Excessive round-role widening | Measured disconnected line/circle passes; unsupported disconnected line/arc and round/round cases remain refused. |
| S183 regression | Compile an explicitly related public circle with independent finite signed extrusion bounds and verify both scalar dependencies remain reachable; use the existing public extrusion replay structure for one combined measured case if needed. |
| Failed authoring leaks a model root | Complete an open three-point chain without related declarations; finalization raises, context resets and the next valid sketch can be authored. |

These are preflight design corrections, not new accepted behavior.
The existing public vocabulary and bounded additional relations remain
subject to approval. No product source, milestone allocation, runtime,
gate or MAIN change is made.
