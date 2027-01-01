# P2 / S151–S153 preparation — Sketch composition and association boundaries

Design only; no API or implementation approval is implied. Execution order
remains the maintainer-approved DEV plan in #959. This review follows
the S147 reference contract and the S148–S150 design notes. Source baseline
is S147 merged source `4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed`.

## S151 — Keep one owner and preserve authored relationships

Current code has two distinct pathways: `Shape2D.to_ir()` returns the
profile value (the frozen entity at its index when sketch-owned), whereas
`Sketch.to_ir()` returns the full sketch including its support and
patterns. `Shape2D.extrude()` currently constructs ExtrudeIR from the
former; `Sketch.extrude()` uses the latter. An owner-local relation is
not an attribute of a detached profile. Silently using the former on
a relation-controlled entity would lose driving intent and may also lose
support placement. Preserve legacy coordinate-driven behavior; before
adding public relation authoring, review explicit refusal for detaching a
relation-controlled entity unless an exact independent relation-preserving
profile contract has been qualified. Prefer the completed sketch as the
source of a relational extrusion or revolve. Do not silently include
unrelated sketch entities to make a previously single-profile operation work.

Current sources:
- [Shape2D](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/frontend/primitives2d/shape.py)
- [Sketch](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/frontend/sketch.py)
- [Contour2D](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/frontend/primitives2d/contour.py)
- [ExtrudeIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/ir/extrude.py)

| Situation | Proposed acceptance boundary |
| --- | --- |
| Select segment then move its seed | Stable frontend owner/index, resolve current entity on freeze, not the superseded immutable source object. |
| Foreign owner with identical geometry | Refuse before recording a dimension or relation. |
| Independent contour copy | New authored index; never inherit a relationship to the original by copying a handle. Explicit internal/external relation-copy policy needed. |
| Reflect a relation-controlled contour | Separate seed reflection from reflection of constraints. Unsigned lengths/radii invariant; absolute point coordinates and signed angles/sweeps transform. Refuse unqualified combinations. |
| Sketch pattern / mirror | Existing source index contract remains distinct: patterns include original, mirror returns copies. Apply source dimensions before dependent repetition. Do not reinterpret a generated curve as an original. |
| Closed path / open chain | Same reference vocabulary where meaningful; preserve current open-chain sheet use and closed-profile consumption checks. |
| Profile extraction from related sketch | No loss of relations, support or dependent entities. Explicitly refuse until supported. |
| Cardinal side datum on relational extrusion | Existing analytic side extent reads authored rectangle/circle values; a numeric solver seed is not solved geometry. Refuse or use an independently qualified exact association. |

The active sketch stores mutable ordered entities, replacing an entity
at the same index on move/mirror. Public reference handles must retain
exact owner and member identity across this replacement without storing
the old entity as the sole source. Check member kind after replacement.
Existing named theoretical vertices and expanded fillet segment labels
must remain distinct from solver vertex/curve references.

## S152 — Reference association

Coordinate with the existing construction plane, exact face attachment,
named boundary and associative placement contracts; no separate global
reference registry. Extend the source vocabulary only for a proven
associative reference, including its source owner, feature, member and
frame. A projected point or curve is not simply a fixed numeric seed
from the current BRep. Preserve saved association after upstream edits,
and explicitly reject disappearance, ambiguity and foreign owner cases.

See the earlier
[pocket and projection review](p4-sheet-projection-s145.md) for actual
upstream command evidence and original limits. Projection and reference
dimensions must not become equivalent to copying coordinates.

## S153 — Independent integrated verification

Reserve actual test IDs and acceptance counts for implementation changes.
Use the existing test ownership, verification matrix and qualification
workflow. Proposed representative cases (not executed):

1. Closed line contour with a driving length and angle, plus geometric
   coincidence/orientation. Verify area, extruded volume and edited reopen.
2. Closed arc contour with radius and independent position/center constraint.
   Verify the analytic sector/segment area and resulting solid volume.
3. Closed revolved crown from the S150 design; independently edit radius,
   head diameter and height, restore, and reopen each resulting history.
4. Related original contour with supported sketch repetition; verify
   exact member count and movement under size edits; distinguish mirror
   copies from pattern original-inclusive membership.
5. Supported positioned/rotated sketch and associative reference; measure
   owner-local and world geometry after source edits and reopen.
6. Negative cases: foreign owner, duplicate driving dimensions, conflicting
   relations, missing reference, unsupported generated member, and
   attempted extraction of an unqualified related profile.

Measure actual solved geometry, constraint/dimension identities and
saved edits. Source seed values and green command-plan assertions alone
are not geometric acceptance. No catalog source, model migration or
promotion is a requirement of these library steps.


## S151 follow-up — stable source ownership and relation-preserving consumption

Reviewed S149 candidate ac426a10. The frontend currently freezes its
entity tuple in Sketch.__exit__; the existing SketchIR then owns the
neutral relation record. Shape2D.to_ir returns just the entity at its
authored index, and Shape2D.extrude passes that detached value to
ExtrudeIR. Sketch.extrude and Sketch.revolve instead pass the entire
completed SketchIR. A related source cannot be detached with the old
method without losing its constraints. Do not repair this by silently
extruding every entity in the parent sketch.

Contour2D.vertices/segments currently build read-only collections of
references holding the immutable ContourIR instance, index and name.
Move/mirror replaces that immutable instance in the active owner's
entity slot. S147's sketch_reference deliberately requires exact object
identity in the completed sketch. A previously captured name reference
to the old instance must not be reinterpreted as a geometrically equal
foreign object. For the future sketch relation handle, bind owner and
original entity index while active, preserve original member index and
kind, and resolve the current entity on freeze. Reuse S147's existing
reference validation; do not make a global object registry. The existing
theoretical-vertex and boundary-selection API is a different contract,
particularly for filleted contours, and should not be silently changed.

The initial compatible public authoring form must make solver seed
intent explicit rather than convert all ordinary parameterized profile
coordinates into free geometry. Preserve old signatures and examples.
Public spellings require their normal change-first review.

### Verification candidates

| Case | Expected independent behavior |
| --- | --- |
| O01 | Capture a curve address from one active owned contour; freeze and resolve that exact member. |
| O02 | Two identical contours with identical segment names: owner and entity slot distinguish them. |
| O03 | A reference from another Sketch with equal geometry is refused. |
| O04 | Numeric seed move before freeze retains the member slot; stored point anchors have explicit transformed position semantics. |
| O05 | Mirror before freeze retains member identities and explicit branch/orientation rules. Do not silently reinterpret signed dimensions. |
| O06 | Independent contour copy gets a new slot; existing relations remain on the original unless explicit duplication semantics are approved. |
| O07 | A generated fillet vertex cannot be used as an original solver endpoint. |
| O08 | A failed sketch context never publishes a completed relation graph. |
| O09 | Existing detached coordinate-driven Shape2D extrusion remains unchanged. |
| O10 | Related detached profile extrusion is refused until exact relation-preserving selection is qualified. |
| O11 | Whole related Sketch extrusion retains the exact dimensions and geometry after parameter edits. |
| O12 | Whole related Sketch revolve retains the exact support and axis; compare independent volume. |
| O13 | A related sketch with multiple original regions does not implicitly include unrelated regions in one-profile extrusion. |
| O14 | Related sketch pattern/mirror preserves original-inclusive pattern vs copy-only mirror membership, if explicitly supported in S151; otherwise reject. |
| O15 | Open-chain related sketch remains an open chain; no implicit closing profile or change to sheet-metal blank eligibility. |

O04/O05/O06/O14 need explicit compatibility decisions before implementation.
A simple local move changes seed positions, but a coordinate dimension
relative to origin has a different meaning from a translated anchor.
Mirroring preserves unsigned lengths and radii but can reverse signed
orientation or sweep. Decide how these authored relations transform,
or refuse the unsupported combination; never just reflect the numeric
seed while leaving the intended geometry ambiguous.

No new public feature or dependent S151 code is introduced by this
review. S150 permanent acceptance remains the prerequisite.


## S152 follow-up — projected geometry and construction membership

S149 source b50af995 still deliberately sends project_edges=False when
creating a face-attached sketch. This preserves current face support
without importing additional material boundaries. The exact support
face (observed body, point and index) is already bound separately.
Do not globally toggle project_edges or treat every projected curve
as an authored profile member.

At pinned SolidCraft 0.61.0 the explicit
[sketch.project command](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project.rs#L48-L49)
takes model or sketch references, projection_link and construction.
The
[construction marking implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project.rs#L1134-L1143)
documents an important limitation: linked geometry marked as
construction can return as normal geometry when a link is rebuilt
because its shape changed. Do not assert preserved construction-only
membership across topology-changing edits from a creation test.

### Bounded projection acceptance

| Case | Expected independent evidence |
| --- | --- |
| R01 | Existing exact face attachment remains unchanged and does not import profile edges implicitly. |
| R02 | Explicit projected rectangle boundary: four linked curves, fixed geometry, one 1200 mm² profile. |
| R03 | Edit source width 40→50 at depth30; retained link and boundary area 1200→1500 mm², no stale copied coordinates. |
| R04 | Independent circle R3 with driving center offset from the projected edge; inspect exact linked curve reference and measured 8 mm offset. |
| R05 | Save edited source and target; reopen and independently edit again; exact source association and profile membership survive. |
| R06 | Explicit construction projection stays out of material profiles on ordinary parameter edits. |
| R07 | If source topology rebuilds the link, verify construction membership explicitly; refuse or scope out unsupported topology changes. |
| R08 | Missing or ambiguous source member produces an explicit failure, not a nearest-edge substitution. |
| R09 | Component occurrence path distinguishes identical source geometry in different placements. |
| R10 | Foreign or future source and association cycles refused at the appropriate owner/feature boundary. |

Use the existing face, source feature and occurrence contracts to identify
the source, then bind actual returned link/curve identities. A source
point used by the engine's projection command is a transport selection
only after exact source resolution; it is not the public identity.
The existing sketch executor's observed curve inventory must distinguish
projected members, original authored members and construction members.
The S147 original-member reference contract does not automatically grant
references to generated projected entities. Add an explicit associated
source address only in the approved S152 scope.

No dependent software, public syntax, topology repair or alternate
projection framework is authorized by this preparation.


## S153 follow-up — integrated verification without duplicated ownership

S148/S149 already have measured line, circle, directed arc, rectangle
and point-alignment witnesses with saved edits. S150 will add the crown
and connected tangent witnesses. S153 should not repeat every primitive
or all controlled response permutations. Use the existing independent
test layers for their own obligations and add only integrated interaction
cases that are not established by isolated tests.

| Integration case | Independent expectation |
| --- | --- |
| Related closed profile, radius and tangent plus extrude | Compare exact endpoints, tangency, one closed body and analytic rounded-end area times depth. |
| Stepped related XZ crown plus revolve | Independent stem/cylinder/spherical-cap volume, exact axis and height; edit size/height combination and reopen. |
| Related circular source with a supported disjoint linear pattern | With three R5 copies and depth4, volume 300π; at R7, 588π. Spacing must keep profiles disjoint. Verify source and generated member identities and count. |
| Related original plus a supported mirror | Compare source/copy membership separately; ensure no doubled original. Measure symmetric world positions and unchanged radius. |
| Related placed profile and supported associative projection | Check local coordinate relation and world frame after upstream edit. Confirm projected construction curves do not contribute material. |
| Refused incompatible owner or unsupported generated reference | No accepted substituted geometry or stale association. |

Pattern and mirror examples are conditional on S151 support; association
is conditional on S152 support. The test corpus must not force implementation
of a new behavior solely because a conceptual witness was listed.
For pattern and mirror use exact source versus generated membership rather
than inferring it from a total volume or count alone.

Require source-identity traceability, independent expected results and
save/edit/reopen evidence. Separate pure IR and controlled command checks
from measured backend integration. Do not make actual catalog migration
or a consumer-specific helper an acceptance criterion.


## S151 follow-up — open and closed three-point arc semantics

Reviewed S150 candidate 110c7959. The current closed ContourIR has
LineSegmentIR and ArcThroughSegmentIR; the latter retains an explicit
through point and validates non-collinearity against its neighboring
vertices. OpenChainIR currently accepts LineSegmentIR and a separate
TangentArcSegmentIR whose endpoint is fixed and whose preceding curve
must be straight. The latter is not a three-point seed. It invokes
SketchTangentArcCommand with the previous line's name, while a closed
three-point contour invokes SketchArcCommand. SketchDimensionsIR._seed
currently refuses all open arc segments, including the legacy tangent
form. The related sketch translator disables connect/infer on the
existing three-point and line commands. Its exact continuation binder
already distinguishes open versus closed topology and does not join
the terminal vertex to the initial vertex for an open chain.

For a bounded internal S151 extension, reuse ArcThroughSegmentIR in
OpenChainIR rather than create a new arc primitive or reinterpret
TangentArcSegmentIR. Share the numeric three-point validation used
by ContourIR; preserve existing field names and serialized types.
Translate explicit open three-point segments with SketchArcCommand,
using the actual consecutive endpoints and the through point. Keep
the legacy line/tangent chain route unchanged. Related seed validation
must include through-point coordinates; reject symbolic initial seed
coordinates rather than discard them. Existing endpoint_reference
normalizes the final open endpoint to index len(segments); resolve
both open and closed original arc centers through the common existing
reference contract. The exact observed endpoint-order binder already
accepts OpenChainIR. Do not copy the clockwise correction or infer
connectivity by distance.

An open chain can be inspected as a standalone sketch and has no
closed material profile. The existing SheetContourFlangeIR accepts
an open SketchIR; its backend route and legacy tangent command must
be reviewed separately before claiming related open-arc flange
compatibility. Do not implicitly make open arcs into closed profiles,
allow a mixed open/closed sketch or change fold's single-line rule.

### Initial independent open-path witnesses (design, not executed)

| Case | Expected result |
| --- | --- |
| A01 | A straight line followed by a numeric three-point arc has exactly three authored vertices and two segments; terminal member 2 is not member 0. |
| A02 | Shared endpoints of neighboring curves resolve to identical owner-local references; same-coordinate vertices of different owners remain distinct. |
| A03 | Collinear through point, repeated endpoint, malformed or symbolic related seed through coordinate is refused before execution. |
| A04 | Legacy fixed-endpoint tangent arc retains its distinct wire type and command payload; no conversion to three-point seed. |
| A05 | Related open line/arc with fixed start (0,0), line length L=10, horizontal line, tangent at joint, arc R=5, CCW sweep 90: joint (10,0), center (10,5), end (15,5). R=7 and L=12 gives (12,0), (12,7), (19,7). Exact two curve IDs, one shared point, no closed profile; saved edits and reopen. |
| A06 | Clockwise counterpart has center (L,-R) and end (L+R,-R); authored start/end preserved despite canonical engine arc order. |
| A07 | An open arc followed by a line binds its successor to the observed arc end, not the canonical end when reversed. |
| A08 | A closed path with the same numeric segment seeds still includes its explicitly authored closing segment; the old Path2D coordinate-driven wire form remains unchanged. |
| A09 | Two nonadjacent curves that happen to share numeric seed positions are not accepted as a connected tangent pair. |
| A10 | An open path cannot be extruded or revolved as a closed area merely by adding solver relations. |

For A05/A06, measure zero DOF, observed endpoints and radius, shared
member ID and exact geometric branch. The first line uses a length and
horizontal relationship; the arc uses a radius, signed sweep and one
tangent relationship. With three vertices plus one arc freedom there
are seven freedoms, removed by the fixed start (2), line length and
orientation (2), radius and sweep (2), and tangency (1). The expected
geometry is independent of the numeric seeds. No trigonometric
computation in authoring code is needed.

This is internal preparation only; it does not approve any new
public Path2D constructor spelling, related profile extraction,
pattern/transform support, or broader sheet-metal behavior. Start
dependent code only after S150 permanent primary and archive.


### Open major arcs and sheet contour consumption

The approved S151 objective also relates to issue #138 (the Latch
locking spring), where the open path includes a 262-degree return
curl. Keep this as an independent library witness, not a catalog
migration. A representative related open chain has numeric seeds near
(43,-2), (56.85,-2), (58.35,-3.5), (58.35,-16.3),
(56.41,-14.62), with through points (57.91,-2.44) and
(55.54,-17.58). Its driving values are two straight lengths 13.85
and 12.8, outer radii 1.5 and 1.7, signed sweeps -90 and -262,
one initial horizontal constraint, and tangent relations at all
three joints. Fix only the first vertex. The twelve planar freedoms
are removed by 2 anchors, 1 orientation, 2 lengths, 4 arc dimensions
and 3 tangent relations. The numeric seeds are not the verification
oracle. Exact nominal endpoint (56.41340572836789,-14.61654428313933)
and both centers must agree after solve; test a signed major sweep
edit that stays on the clockwise branch and then restore/reopen.

The current SheetExecutor already calls the shared SketchExecutor
and binds the exact ordered returned open-chain curve IDs to the
existing SheetFlangeCommand. No additional flange operation or
extrusion fallback is needed. The pinned upstream
[sheet contour tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L1076-L1110)
verify a clockwise three-point arc as the outside surface by
default, with inside radius equal to drawn radius minus thickness.
They also distinguish rolls from sharp-corner bends. The
[roll tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L1150-L1250)
verify mid-thickness neutral development independent of the bend
rule's K factor and refusal of nontangent arcs. Accordingly the
representative 0.7-thick, 8.4-wide clockwise chain predicts two rolls,
inside radii 0.8/1.0, no sharp bends, and neutral flat length
34.629645340118 mm. The independent volume before any holes is
203.622314599894 mm³. Verify material side, roll table, volume,
curve membership and saved edits independently; do not infer the
262-degree case is supported solely from the upstream 90-degree
test. If the measured sheet witness exposes a separate engine limit,
record it explicitly without relaxing the geometry criteria.

This is a proposed generic open-path interaction case. No source
changes to the catalog, public sheet API or production SCPF.


## Public authoring review proposal — one Sketch owns its relations

This is a candidate spelling for maintainer review, not implemented
API and not an additional approval. S150 proves the neutral IR and
measured geometry; it does not yet expose these operations in Python.
Do not publish this snippet as a working API example.

```python
with Sketch("Section", plane=Plane.XZ) as sketch:
    profile = Path2D([
        Start(0, 0),
        LineTo(14, 0, name="bottom"),
        LineTo(14, 17, name="stem"),
        LineTo(22, 17, name="shoulder"),
        LineTo(22, 33, name="wall"),
        ArcTo(through=(11, 34.5), end=(0, 35), name="crown"),
        Close(name="axis"),
    ])
    sketch.seed(profile)  # Mark an already-owned source; do not append it.

    bottom = sketch.curve(profile, "bottom")
    stem = sketch.curve(profile, "stem")
    shoulder = sketch.curve(profile, "shoulder")
    wall = sketch.curve(profile, "wall")
    crown = sketch.curve(profile, "crown")
    axis = sketch.curve(profile, "axis")

    sketch.constraints.coincident(bottom.start, sketch.origin_ref)
    sketch.constraints.horizontal(bottom)
    sketch.constraints.vertical(stem)
    sketch.constraints.horizontal(shoulder)
    sketch.constraints.vertical(wall)
    sketch.constraints.vertical(axis)
    sketch.constraints.vertical(crown.center, sketch.origin_ref)

    sketch.dimensions.length(bottom, stem_radius_mm)
    sketch.dimensions.coordinate(crown.start, Axis.X, head_radius_mm)
    sketch.dimensions.length(wall, wall_height_mm)
    sketch.dimensions.length(axis, height_mm)
    sketch.dimensions.radius(crown, crown_radius_mm)

knob = sketch.revolve(Axis.Z)
```

The example intentionally retains the existing numeric Path2D geometry
as approximate solver seeds. All engineering dimensions are separate
driving expressions; no apex/endpoint calculation, implicit solver
anchor or second modeling graph is required. The nominal solved curve
is the one already demonstrated by S150, not a second consumer model.
A regular Path2D without explicit seed intent remains coordinate-driven.
In the initial related mode every authored source must be explicitly
marked as a seed; mixing fixed-coordinate and free sources requires a
later approved extension. Numeric seed geometry must not contain
Parameter expressions that are then silently discarded.

The proposed sketch.curve operation resolves a named or indexed original
member against its exact active owner and stores the original source slot
and member index. Its start/end/center values are owner-local reference
handles, not geometric coordinates or global identifiers. For circular
primitives the one curve needs no member index. The existing
Contour2D.vertices and segments are theoretical geometry/reference
collections used by other operations; do not silently change them or
reinterpret a stale immutable ContourIR instance as an owned source.
Expose the relation-specific owner handle separately until compatibility
is explicitly approved. No backend command names or engine IDs appear
in the public contract.

The namespaces in the example are optional spelling choices. Direct
typed Sketch methods would also be reasonable if they do not overload
existing geometry constructors. Either design must produce the same
SketchDimensionsIR, the same exact owner-local reference and the same
validated frozen SketchIR. Avoid a second ConstraintGraph or a parallel
public modeling framework. Decide names and transformation semantics
before writing public code.

### Freeze and ownership requirements

- Sketch.__exit__ already freezes the ordered entity tuple and the
  optional finished open chain, then registers the completed sketch.
  Freeze the relation record at that same boundary, before registration.
  A failed context must restore the active context and never expose
  a partially completed model.
- Shape2D is appended automatically in its active owner. A seed marker
  selects that existing slot; duplicate, foreign or already detached
  source markers are errors. The sole open chain has the existing None
  address, not a fake closed entity index.
- Relation declaration may refer only to an active owner and an existing
  original member. Normalize endpoints with the existing reference
  helper, including a terminal open endpoint. Construction/projected
  or generated members require an explicitly qualified later contract.
- During the initial authoring slice, prohibit move/mirror/copy or pattern
  operations that would ambiguously change declared relations. Before
  relations are declared, existing owner-slot movement can retain member
  addresses if the source remains an eligible numeric seed. Decide
  relation-aware transforms and copying separately.
- Sketch.extrude and Sketch.revolve already carry the full SketchIR.
  OpenSketchChain.contour_flange already verifies exact identity with
  the owner's completed chain and passes the entire sketch. Shape2D
  detached extraction and planar Booleans do not; reject them for a
  solver-controlled source until a relation-preserving selection is
  independently qualified. Never silently include unrelated regions.
- Existing legacy closed and open authoring, imports and serialization
  stay unchanged when no related intent is declared. Current internal
  positive X/Y coordinates must be described as positive-only;
  signed/zero and arbitrary sign-crossing saved edits remain out of
  scope. Do not equate public Axis with an engine curve operand.

The general modeling program and S151 internal shared-path work are
approved, but the new public spelling above is not. Keep implementation
of public handles, related transforms and projected reference authoring
behind the normal review boundary.


### Production comparison and public path compatibility decision

Pinned production SCPF
`127bfc01a03abe3e3590b6366e44162e8a2c846e`:
[SketchChainIR and segment IR](https://github.com/brainboxemb/lib.py.cad.scpf/blob/127bfc01a03abe3e3590b6366e44162e8a2c846e/cadlib/src/scpf/ir/sketch.py#L280-L359)
use one closed flag and support line, tangent arc, three-point arc
and center-point arc. The
[public builders](https://github.com/brainboxemb/lib.py.cad.scpf/blob/127bfc01a03abe3e3590b6366e44162e8a2c846e/cadlib/src/scpf/frontend/sketch.py#L1238-L1443)
remain distinct: the closed builder accepts through/center-point
arcs; the open builder exposes only the fixed-endpoint tangent
arc after a line. A new related open three-point chain is therefore
a bounded extension, not demonstrated parity with production public
authoring. CBPF's existing shared endpoints and original-member
references should not be replaced by duplicated start/end coordinates
or coordinate-based member selection. Center-point authoring remains
a distinct deferred parity question.

Path2D is currently a Contour2D and therefore a Shape2D; an open
chain is not a closed ProfileIR and cannot participate in its
planar material Booleans or detached extrusion. Removing the
Close requirement without changing the owner/consumption type
would break that invariant. Two design options for later review:

1. Keep the existing closed Path2D class and expose the same
   Start/LineTo/LineBy/ArcTo/ArcBy/Close vocabulary through a
   Sketch-owned path entry point; normalize into the existing
   closed ContourIR or open OpenChainIR based on explicit closure.
   Existing Path2D callers and open Sketch.chain callers remain
   valid. The open return handle is OpenSketchChain and consumes
   its whole owning sketch for a contour flange.
2. Generalize Path2D itself to represent either open or closed
   intent. This requires reviewing the Shape2D inheritance,
   registration and public return type, and every closed-profile
   operation. It is not a safe constructor-only change.

Prefer the first compatibility boundary for the initial review;
reuse one path-element normalizer and neutral segment semantics.
This is a proposal, not a decision to implement a new entry
point. No public spelling is needed for the S151 internal
open-arc checkpoint. The existing explicit Close behavior,
generated corner radii and legacy fixed-endpoint tangent commands
must remain unchanged. Internal qualification should prove both
open and closed connectivity before a public authoring change.

ExtrudeIR already refuses a SketchIR with open_chain. RevolveIR
requires one standalone closed sketch profile. Use these existing
guards rather than new special-case solid operations. A related
open chain may be a sheet contour source through the existing
exact owner/curve binding, but only measured qualifying evidence
can establish that behavior.


### Concrete internal S151 seams and existing guards

The S150 accepted candidate already protects ExtrudeIR.profile_side_extent
and nonzero taper against dimensions-bearing SketchIR sources. Do not
add a duplicate seed-extrema guard or change those established limits.
SheetPathFlangeIR is intentionally line-only; SheetFoldIR requires one
straight line. Only SheetContourFlangeIR is the appropriate curved
open-chain consumer here.

Use a shared three-point validation function in the existing planar
profile module for ContourIR and OpenChainIR. Preserve the existing
diagnostics and collinearity behavior. Extend the OpenChainIR segment
union with the existing ArcThroughSegmentIR and retain all existing
TangentArcSegmentIR restrictions. Add through coordinates to the
numeric related-seed validation, and keep the legacy tangent form
outside that free-seed route. The existing sketch_reference endpoint
and center logic already understands ArcThroughSegmentIR on both
owners. Reuse it without another member mapping.

The existing open-chain translator can lower an explicit three-point
segment using SketchArcCommand with the consecutive authored points
and continuation flag. Preserve the existing per-line and fixed-
endpoint tangent commands for legacy open chains. A closed contour
continues using its existing batched-line translator and closing
semantics. Related drawing uses the same infer/connect suppression,
exact boundary binding and observed clockwise endpoint order for
either topology. No duplicate geometry executor or solver path.

Add the cheapest unit checks to the existing sketch reference and
dimension files, controlled transport cases to the existing binding
file, and measured open arcs to the existing adapter sketch file.
Explicitly qualify the newly admitted coordinate-driven numeric
open three-point route as well as the solver-controlled route, or
scope it out before release; do not infer saved parameter behavior
from a nominal creation. Keep all existing legacy coordinate-driven
chain and contour tests in the full qualification. The major-arc
sheet witness should use neutral SheetContourFlangeIR, not a public
builder or a catalog model. Verify the flange's exact curve inputs
and independent roll table, not a substituted extrusion.

No public constructor or generalized transform behavior is part of
this internal scope. The next step's change record must pin the actual
accepted S150 source and archive before code.


## S152 implementation review — exact source and execution dependency

Reviewed S151 candidate `4475fff2afc1df5cfa0e7166f10b3c19215e341f`
and pinned SolidCraft 0.61.0. This is design preparation, not a new
public contract or dependent software change.

### Existing seams and explicit gaps

| Existing CBPF owner | Reuse or limit |
| --- | --- |
| SketchIR and SketchReferenceIR | Own original entities and their local addresses. A projected entity must have a distinct typed address, not a fabricated authored entity slot. |
| SketchDimensionsIR.validate | Currently requires unpatterned standard plane at origin, with all authored sources numeric. Do not silently relax the standard-plane or seed scope to accommodate attached-face projection. |
| SketchExecutor.create | Owns create, exact returned curve/point binding, constraints, finish and inspected evidence. Extend this route, not a separate projection executor. |
| SolidExecutor and PlannedCommand | Already schedule nonconsuming support dependencies and bind observed body results. Source sketch IDs and ordered boundaries are available at creation; only named topology demands are retained today. |
| ModelIR and AssemblyExecutor | A standalone SketchIR is executable only as the single model root. A list of standalone sketches does not yet have a general scheduling contract; avoid adding one just to demonstrate projection. |
| TopologyExecutor | Exact face lookup and demanded named-source observations already exist; do not make a second nearest-edge selector. |
| ExecutionContext | Scoped to one execution and component definition. No process-global sketch or link cache. |

A small first source can be an original circle of an earlier extruded
sketch, addressed by the exact authored shape/feature and original
member. The dependency is nonconsuming: the later sketch must not
recreate the source or acquire ownership of its material body. Retain
the observed earlier sketch ID and ordered original boundary on the
existing plan result, only when demanded. If a candidate first uses
the existing attached face as the dependency, the same source
provenance and support must be retained. Do not add a standalone
multi-sketch scheduler or general cross-occurrence reference graph
in this initial slice. Both designs require review of the exact
neutral representation before code.

### Transport and inspection contract

The pinned [command contract](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project.rs#L24-L49)
accepts exact source sketch/curve or sketch/point references and
occurrence paths; use strict_occurrence_references=true. A command
should project one qualified source at a time, with projection_link
true and construction explicitly set, not the current session default.
The [reply implementation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project.rs#L1167-L1223)
can report already_projected and skip duplicates. Require the exact new
link and expected geometry inventory. Missing links, multiple unexpected
curves, repeated IDs, already projected sources or unexpected projected
points cannot silently become successful new authoring evidence.
Point inventory may include the generated endpoints/center of a curve;
do not confuse these with an independently requested point projection.

The upstream [chronology tests](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L324-L395)
distinguish missing, self and later source errors and check that failed
requests do not mutate the source. The upstream [circle source witness](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L545-L589)
projects an earlier observed circle by its actual sketch and curve IDs
onto a parallel plane. These establish command semantics, not CBPF
execution evidence. Target inspection must verify link identity/source,
exact projected members, lost status and construction membership.
Continue to inspect ordinary authored curves independently; projected
members must not enter an original entity's boundary list.

### Proposed initial positive and negative witnesses

Use independent analytic shapes and measured CAD geometry; the following
cases are proposals, not executed tests.

1. Source: a related or coordinate-driven circle of radius R=5, center
   (4,3), extruded depth 2. Source geometry remains a closed body of
   volume 2πR². Project its exact original curve onto a parallel
   target plane, with one explicitly authored independent material
   circle of radius 2 away from the projected reference. If the
   projection is construction-only, the target extrusion at depth 3
   must remain 12π mm³, not include 3πR². Edit source R to 7, verify
   both source and target volumes and the projected radius, and reopen.
   The target may be a separate body; choose spacing/plane to avoid
   overlapping material. This deliberately tests membership and link
   retention before adding solver operands that consume the projection.
2. Material projection, if qualified by a separate profile contract:
   projected R=5 circle and an independent concentric hole of r=2 give
   an annulus of area 21π and depth-3 volume 63π; after R=7, 45π and
   135π. Exact profiles must be selected rather than extruding all
   boundaries or treating a construction curve as a material boundary.
3. Related point-on-projected-circle, only after the projected reference
   operand is defined: target numeric seed circle center near (R+4,3),
   independent radius r=2, horizontal alignment to source center or
   a separately qualified datum. Expected center (9,3) then (11,3)
   and independent radius 2. Measure same-side branch, link source,
   target solver evidence and saved edits. Do not derive target
   position from source parameter expressions in the authored model.
4. Refuse an equal but foreign source, later or self reference, duplicate
   projection, missing observed curve, wrong link source, lost link,
   unexpected projection cardinality, and wrong construction membership.
   Verify legacy face attachment still sends project_edges=false.
5. Construction-only linked geometry can become normal after a rebuild
   in pinned SolidCraft. The existing upstream note explicitly states
   this limitation. Test ordinary same-topology parameter edits before
   claiming those edits preserve membership; if the engine does not,
   keep the dependent consumption unqualified rather than assuming
   an initial construction flag guarantees future behavior.

Use existing independent unit/controlled/backend layers. A new
projection must not create implicit parameter dependencies by evaluating
and copying source coordinates. No public spelling, arbitrary profile
selection, multi-sketch root support or topology-changing projection
repair is approved by this review. S151 permanent acceptance remains
the prerequisite for S152 code.


### Concrete bounded S152 candidate — earlier root sketch projection

Prefer the earlier direct extrusion source over broad face-loop
projection for the first internal checkpoint. Both source and target
use the same standard XY frame at zero offset. The source remains an
exact earlier, independently retained root ShapeIR in the same model
owner, with a direct ExtrudeIR from a SketchIR. The target is a separate
direct extrusion of one authored closed sketch. Initial scope: linked
construction projection of one original circle or one straight contour
member. No public spelling, mixed roots, occurrence projection, model
edge picking, material projection, generated source, or arbitrary
plane transformation. The alternative attached-face witness remains
a later design boundary. This choice isolates the new association
from unresolved support-frame and material-cardinality contracts.

A proposed immutable SketchProjectionIR holds the exact authored
source ShapeIR and original SketchReferenceIR of kind curve. A
separate ProjectedCurveReferenceIR identifies its slot in the target
sketch's projection tuple. Do not assign a projected reference an
original entity index. Keep projection mode explicitly construction;
do not permit an unqualified normal-profile projection. Validate
source type, original member family, absence of generated/ambiguous
members and compatible standard planes before lowering. Use exact
object identity when resolving the earlier owner root, never equality
or its name. The existing parameter walker traverses immutable
dataclasses with identity and cycle tracking; it can retain the same
source parameter object without a duplicate declaration. Verify this
in the neutral model and retain existing parameter conflict checks.

Use the existing ShapeTranslator.plan_model local realized-root
mapping and ordered PlannedCommand list. A post-plan binding pass can
resolve exact earlier source root to its already emitted direct
extrusion step; ensure source step index is earlier than the receiving
step and its extrusion.sketch is the source's exact sketch. Demand
only those source step observations. Refuse missing, later, duplicated
or cross-owner roots and source transforms, rather than realize the
source a second time. Do not turn a nonconsuming reference into
target/tool material ownership or add an alternate scheduler.
Reject projections in unsupported sketch consumers before executing
any commands. Parameter-plan validation should exercise the same plan.

The current SolidExecutor already receives the created sketch ID and
ordered boundaries from SketchExecutor.create for each extrusion.
Retain these in a per-execution, per-plan map only for demanded source
steps. Use source entity and original member indices to resolve the
exact observed curve ID; no geometry matching. Pass bound source
sketch/curve IDs to the target's existing create method. Draw authored
curves first; issue explicit projection before relation solving and
finish. Keep returned construction curve IDs in the existing
construction inventory, never append them to original boundaries.
Use the same SketchExecutor and no profile-synthesis fallback.

The saved link contract is in pinned
[link.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/sketch/src/link.rs).
LinkSource is tagged type=sketch_curve with numeric sketch and string
curve; Link.kind is project; lost and frozen are omitted when false.
[sketch.inspect](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/inspect.rs#L1718-L1865)
returns links, curve.link, point.link, fixed/fully_constrained and
profile outer/hole IDs. Require exact identity, live link, expected
curve kind and point membership, and no projected curve in material
outer/hole loops. A previous note that construction geometry can be
lost on rebuild must be read with the matched-identity behavior in
[link_rebuild.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/sketch/src/link_rebuild.rs#L706-L748):
matched rebuilt curves can retain their construction flags. Neither
code reading establishes arbitrary topology-changing edit support.

For the first relational operand, admit ProjectedCurveReferenceIR only
as the curve operand of the existing point_on_curve relationship.
Other roles, dimensions and anchors remain original-only. Binding
uses the observed projected curve ID; existing point-on-curve
inspection already verifies the actual point and curve indices.
The projected source is fixed by its live link, not an additional
numeric seed. No new dimension graph or nearest-curve choice.

### Measured oracle and acceptance inventory

Source circle centered at (0,0), diameter parameter 10→14, extrusion
+2 mm. Target circle numeric seed near (4.8,0.2), independent radius
2 mm; its center is horizontal with the origin and on the projected
circle. Target extrusion -3 mm avoids material overlap (the bodies
meet only on the common plane). Expected center (5,0)→(7,0),
target volume 12π = 37.699111843 mm³ throughout; source volume
50π→98π = 157.079632679→307.876080052 mm³. Edit target radius to
3 mm independently, expected target volume 27π = 84.823001647 mm³.
Inspect both original and linked IDs, source radius, target center,
zero DOF, exact constraint operands, positive-side branch, link state
and profile membership before and after each edit, reopen, restore.

For a straight contour source use a rectangle with right edge x=W,
base x=0, y=±10, W=10→14. Its direct extrusion +2 has volume
40W = 400→560 mm³. Target radius2 center on the projected right
edge and on y=0, depth -3. Target center (W,0) and volume 12π.
A coordinate-driven source is acceptable if its right edge is the
exact authored line member; the source must not be a generated
rectangle edge with a guessed order. Verify an independent second
source member with a different orientation so a wrong member
cannot pass the geometry check.

| ID | Layer | Required evidence |
| --- | --- | --- |
| J01 | IR | Projection is explicit construction intent, source exact shape/member retained. |
| J02 | IR | Projected reference addresses projection slot, never authored entity index. |
| J03 | IR | Source must be a direct eligible extrusion with one original curve. |
| J04 | IR | Reject invalid member, generated fillet, patterns, nonmatching planes or transforms. |
| J05 | IR | Reject projection used as anchor or driving size, or unsupported relation operand. |
| J06 | IR | Reject duplicate source/member projections and unknown projection slots. |
| J07 | IR | Parameter discovery preserves one declaration per exact source parameter and existing unit roles. |
| J08 | Plan | Prior source root resolves to its exact already emitted operation, not a second extrusion. |
| J09 | Plan | Equal but foreign source, later source or duplicate root identity refused before execution. |
| J10 | Plan | Unsupported cross-owner/source/consumer combinations refused; ordinary legacy plans unchanged. |
| J11 | Controlled | Explicit source sketch/curve ID, link true, construction true, strict occurrence mode. |
| J12 | Controlled | Missing/reused link or curve, duplicate/already projected reply and wrong cardinality refused. |
| J13 | Controlled | Exact saved kind/source and linked fixed curve/points; lost/frozen and wrong type refused. |
| J14 | Controlled | Projected IDs excluded from authored boundary list and material outer/hole profiles. |
| J15 | Controlled | Existing point-on-curve command binds the projected curve and actual original point; wrong operand index refused. |
| J16 | CAD | Construction circle without consuming relation: projection follows source edit, independent material stays unchanged. |
| J17 | CAD | Point-on-projected-circle: independent source radius and target radius edits, reopen/restore and exact link/constraint evidence. |
| J18 | CAD | Point-on-projected-line: exact authored right-edge member follows source width edit and reopen. |
| J19 | CAD | Coordinate-driven face attachment remains unchanged with project_edges false; no implicit projections. |
| J20 | Compatibility | S147–S151 related and legacy geometry, especially open path and sheet major roll, remain green in the complete gate. |

This is a bounded internal candidate for the existing approved S152
objective. It does not settle public syntax, general multi-sketch
scheduling, material projections, arbitrary external sign changes or
topology replacement. The numbered change record and implementation
must follow confirmed S151 permanent evidence and immutable archive.


## S153 follow-up — concrete integration boundary after S152 Ready

Reviewed S152 merged DEV source `f59f9e06b117bb0621979529fc21b404261b9b04`
and successful Ready 49011180764 (1711 unit, 479 source integration,
539 tooling, 684 SolidCraft cases). Permanent run 49012192913 and
archive are not yet confirmed at this observation. Do not start the
dependent implementation until both are verified.

### Avoid redundant tests and accidental scope extensions

The current `test_adapter_sketch_dimensions.py` already contains
`test_geometric_rectangle_extrusion`, `test_related_crown_revolve`,
`test_connected_line_arc_tangents`, the open tangent and sheet roll
cases, and three measured S152 projection cases. These are retained
regression coverage, not new S153 witnesses. In particular S150
already proves the representative Star Knob crown and its geometry
without hand-calculated endpoint coordinates in the neutral input.
This does not expose a public authoring method for it.

Current `SketchDimensionsIR.validate` explicitly refuses patterns,
nonstandard planes, nonzero offsets, origins and rotations.
`SketchIR.__post_init__` limits projected receivers to one authored
circle on the same standard plane; `SketchProjectionIR` refuses
generated members, projected sources and transformed sources.
The shape planner limits projections to unshifted independent
extrusion roots, not occurrence owners. Do not relax these guards
to satisfy a conceptual S153 example. Sketch repetition with driving
dimensions, cross-occurrence association, arbitrary frames, and
projection of material boundaries are separate behavior decisions.
The public frontend remains coordinate-driven. No public spelling or
new cardinality contract is authorized by this verification step.

### S153-A — two projected members from one related closed contour

Use the existing earlier-root binding and one receiving circle.
Source rectangle at (0,0), width W=10, height H=15, positive
extrusion depth 2. Drive its two lengths and four line orientations
with the existing rectangle seed and explicit fixed start. Project
the original right and top segment, in that order, as construction.
The receiving circle has seed center near (W,H), radius seed near 2,
independent driving radius R=2, two point-on-curve constraints from
its own center to the two distinct projected slots, depth -3.
No new projection source family, scheduler, public syntax, or
profile-selection machinery is needed. The two solids have no
overlapping material volume.

| Edit | Center mm | Source volume mm³ | Target volume mm³ |
| --- | --- | ---: | ---: |
| Initial W10 H15 R2 | (10,15) | 300 | 12π |
| W12 | (12,15) | 360 | 12π |
| H17 | (12,17) | 408 | 12π |
| R3 | (12,17) | 408 | 27π |

Inspect exact source sketch/curve identities for both links,
right/top endpoints, fixed construction geometry, actual point-on-curve
operands (point index and curve index resolve to the intended IDs),
zero remaining freedoms, one material profile per sketch, and exactly
two closed named solids. The two projected curves must remain absent
from material loops and distinct from the original circle. Require
the same link/curve identities after each individual edit, save,
reopen and individual restoration. This adds a multiple-link,
multiple-constraint interaction not established by either single-link
S152 witness. Verify no second source extrusion in the command trace.
If the solver cannot retain both links, diagnose the exact failure;
do not replace the constraints with derived coordinates.

### S153-B — independent related profiles in a shared model

Use two separate sketches, not a multi-body result group. One related
circle in XY with fixed center (60,0), driving radius R=5, extrusion
depth 4; one related XZ crown using the existing S150 six-member
profile and radius parameter (different parameter identity). The
independent model roots must preserve each named body's closed volume,
sketch and parameter ownership. Use independent circular volume
4πR² and the existing cylinder/stem/spherical-cap crown formula.
Edit the circle radius 5→7, then crown radius 130→150, measuring both
after each edit. Reopen, restore, and ensure the unrelated body's
geometry and exact sketch identities do not change. The crown has
maximum nominal radius 22 and remains separate from the circle
at x=60. This is a shared model ownership and independent parameter
test, not a duplicate stand-alone crown test. A simpler equivalent
two-root witness is acceptable if it still proves extrude/revolve
independence and exact saved identity.

### Acceptance and sequencing

Use the existing backend integration module and neutral IR;
extend its verification criteria only for new combined obligations.
No new framework or test-only production API. Keep existing
negative tests for unsupported geometry and the full active test
gate. Test A and B are proposals until execution; run focused source
and CAD feedback first, then full Ready, policy integration,
permanent evidence and exact snapshot. Retain the explicit
limitations in the design log and review. Separate public sketch
authoring review from internal verification: #957 is not resolved
for model authors solely by successful neutral-IR witnesses.
Do not start P3 implementation or reserve another step from this
design preparation.


## Public authoring review — separate decision after internal verification

P2's internal solver work must not be reported as a complete model
authoring feature. At S152 there is no public call to construct
`SketchDimensionsIR`, geometric constraints or projected references.
Issue #957 therefore remains a consumer blocker even when S153 passes.

The pinned production SCPF revision
`bd9f4a4749c72be115eec78637ebf75667770cb1`, in
`cadlib/src/scpf/frontend/sketch.py`, already uses `Sketch.segment(profile,
index)`, `Sketch.horizontal(segment)`, `Sketch.vertical(segment)`
and `Sketch.length(segment, value)`. Its segment handle retains the
exact sketch, profile and index and refuses a foreign profile or
inactive scope. Its initial contract supports straight Polygon2D
members, not a general arc radius or projection. SCPF's
`SketchRelationsIR` has an authored point/line graph and coordinate
dimensions. The CBPF related arc and projected curve contracts
are extensions, not just spelling parity. Preserve the existing
CBPF `Path2D`, `Sketch` and coordinate-driven model semantics.

The existing CBPF `Contour2D.segments` and `vertices` return
theoretical immutable contour references for named boundary selection.
They are not active-sketch solver handles. In particular a filleted
theoretical vertex is not an actual solver point; moving an entity
replaces its immutable value in the owner slot. Reuse the production
owner-scoped handle concept and CBPF's existing authored-member names
instead of converting these existing properties into mutable handles
or using geometric equality.

### Proposed review example (not an implemented API)

One possible small public surface is an explicit related-sketch mode
and owner-local member accessors. Use ordinary dimension and relation
methods, modeled on the pinned production calls; do not make a
radius-specific path constructor for the crown. Example spelling for
discussion only:

~~~python
with Sketch(name="Crown", plane=Plane.XZ, related=True) as sketch:
    profile = Path2D([
        Start(0, 0),
        LineTo(14, 0, name="bottom"),
        LineTo(14, 17, name="stem"),
        LineTo(22, 17, name="shoulder"),
        LineTo(22, 33, name="wall"),
        ArcTo(through=(11, 34.5), end=(0, 35), name="crown"),
        Close(name="axis"),
    ])
    bottom = sketch.segment(profile, "bottom")
    stem = sketch.segment(profile, "stem")
    shoulder = sketch.segment(profile, "shoulder")
    wall = sketch.segment(profile, "wall")
    crown = sketch.segment(profile, "crown")
    axis = sketch.segment(profile, "axis")
    sketch.coincident(sketch.start(bottom), sketch.origin)
    sketch.horizontal(bottom)
    sketch.vertical(stem)
    sketch.horizontal(shoulder)
    sketch.vertical(wall)
    sketch.vertical(axis)
    sketch.vertical(sketch.center(crown), sketch.origin)
    sketch.length(bottom, stem_radius_mm)
    sketch.coordinate(sketch.end(wall), "x", head_radius_mm)
    sketch.length(wall, rim_height_mm)
    sketch.length(axis, overall_height_mm)
    sketch.radius(crown, crown_radius_mm)

body = sketch.revolve(axis=Axis.Z)
~~~

The numeric Path2D coordinates in this example are initial solver
positions, not measured dimensions. The five driving parameters
are ordinary declared model parameters; the radius, center alignment
and other relations determine the exact solved endpoint. The example
does not work with the current public CBPF API. The final `sketch.revolve(axis=Axis.Z)` call already matches the
existing keyword-only axis signature; it is the relationship authoring
inside the context that requires a new reviewed public contract.

Alternative: an explicit `sketch.seed(profile)` call instead of
a sketch-wide mode. This can later distinguish fixed and free sources
but the current neutral validator requires every initial source to be
an explicit numeric seed. It must not imply mixed fixed/free behavior
that is not supported. Prefer an explicit mode for the first bounded
review; retain existing coordinate-driven default behavior and no
automatic conversion when a dimension method is called.

Before approval, decide exact method signatures (including origin
and curve point names, how axes and positive coordinate dimensions
are supplied), explicit seed declaration, validation timing and
profile extraction behavior. Use existing active-scope owner/index
validation. Freeze one immutable relation set only on successful
context exit. Whole-sketch extrusion/revolution retain relations;
detached Shape2D extrusion from related sketches must not silently
drop them. Refuse unreviewed transforms, copies/patterns, ambiguous
or foreign references, symbolic seeds and unqualified projected
operands rather than infer support. No change to public defaults,
existing coordinate-driven examples or the older theoretical boundary
references.

Proposed acceptance: one public-chain equivalent of the already
measured S150 crown; independent exact public-to-neutral reference
and parameter tests; existing SCPF straight segment/horizontal/
vertical/length usage compared explicitly; closed profile extrusion
and saved edits; stable old serialization and diagnostics; negative
tests for detached or foreign inputs. Public API documentation and
executable examples are required before claiming that model designers
can use the feature. This is design preparation only; no new
numbered step or API spelling is approved here.

### Concrete lifecycle and compatibility review

Reviewed current `frontend/sketch.py`, `frontend/primitives2d/shape.py`,
`frontend/primitives2d/path.py` and `ir/sketch_reference.py` after S152.
The current Path2D element and revolve signatures in the example above
are already supported. The missing public operations are the explicit
seed mode, reference handles and dimension/relationship methods.

A minimal first implementation should use existing owner-local entity
indices, and normalize a named curve to the existing authored member
index. Do not retain a stale immutable entity instance when its owning
Shape2D is moved. For a first bounded related-mode contract, refuse
geometry-changing transformations after a relationship has been authored
until an exact handle-rebinding policy is reviewed. In particular:

| Acceptance case | Expected behavior |
| --- | --- |
| Default sketch, existing symbolic coordinates | Identical authored IR and parameter dependencies; no implicit solver mode. |
| Explicit related sketch with numeric contour seeds | Ordered seed indices and exact authored references; freeze existing SketchDimensionsIR only on successful exit. |
| Two distinct profiles with equal coordinates | Their reference addresses remain distinct; foreign or unowned handles refused. |
| Adjacent path endpoints | Existing endpoint_reference normalization resolves a shared authored vertex; do not compare seed coordinates. |
| Radius/diameter conflict, duplicate relation, wrong operand type | Existing neutral validation; no parallel validation rules. |
| Symbolic seed, generated corner fillet, patterned/offset sketch | Explicit refusal matching the current internal boundary; no silent approximation. |
| Failed context exit | Active sketch reset, no registered or partially frozen model, same lifecycle as current Sketch. |
| Detached Shape2D extrusion or planar Boolean | Refuse when relations would be lost; use the complete owning Sketch operation. |
| Existing coordinate-driven Shape2D extraction | Keep current behavior unchanged. |
| Projection | Separate public design: source must identify the exact retained extrusion, not merely a completed Sketch or a matching contour name. |

The existing neutral validator also limits coordinate dimensions to
positive local X/Y on authored vertices; an explicit fixed point is an
anchor, not an arbitrary signed coordinate dimension. Retain the current
solver capability boundary in a first public review. The sketch axes
used for point alignment in the crown example are expressed as point
relationships, not an unqualified axis-constraint operation.

This specifies acceptance boundaries for review rather than authorizing
new methods or a numbered implementation step.

## S153 executed outcome (2026-12-12)

Both combined witnesses A and B passed on #979; accepted DEV is
`80adec91`, permanent primary 49014171986 published `82c11357`,
and snapshot/step0153 `3ddd986a` has the exact tested source tree.
Extended 49014847517 passed independently. The 686 SolidCraft primary
cases include the new TEST-SKPROJ-MULTIPLE-LINKS and
TEST-SKCOORD-INDEPENDENT-ROOTS. Published traces confirm two exact original
line projections, one source extrusion, one target extrusion, and the
separate disk extrusion/crown revolution in the second witness. Existing
product source and public signatures remain unchanged. The public design
above is still a proposal; #957 remains open. Do not equate internal P2
completion with public authoring support.
