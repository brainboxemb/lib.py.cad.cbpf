# P4 — Independent extrusion extents

Design for review, 2026-12-16. Refs #947/#948, #1096, #1113.
Base: S182 integrated DEV 8794bff5c0668596fc57432edad0c0ee6ffb0927.
No new milestone allocation or public API approval inferred. S182 permanent
acceptance remains independent. R1–R5 are closed.

## Objective and existing scope

Deliver the remaining feasible extrusion distance modes as one functional
package. Preserve existing scalar signed distance, explicit direction,
symmetric total thickness, literal signed interval, selected profiles,
finite material operations and same-support through-all cut. Do not revisit
material result ownership, taper, sketch topology or placement architecture.

| Mode | Current CBPF | Direct 0.61.0 evidence | Proposed scope |
| --- | --- | --- | --- |
| Signed scalar / explicit direction / symmetric | Supported | Accepted legacy cases | Regression only |
| Independent finite signed bounds | Literal only | #1096: both orientations, zero-initial expression | Extend both entries to expressions |
| Through-all on same support | Supported | Accepted legacy cases | Preserve existing spelling and behavior |
| Mixed finite/unbounded and both unbounded | Missing | #1096/#1117: inside and exact attached stock, explicit receiver and untouched witnesses | Extend existing exact cut contract |
| To Object: reusable plane | Missing | Both directions, both sides, independent offsets, name and ID; exact receiver Cut and Join | Use exact existing plane owner |
| To Object: planar body face | Missing | Exact saved face-name and geometry replay, including explicit receiver Join | Conditional on proof of unique raw pick |
| Start offset / From Object | Missing as independent extent input | Nine plane/offset/direction variants; exact planar face replay | Reuse supported plane references; face conditional |
| To Next | Missing | Dynamic nearest switch; explicit target cut from inside and exact attached face | Standalone and exact receiver cut; no automatic join |
| Symmetric clearance | Missing | Pinned upstream evidence of two independent wings | Separate material-result contract; not ordinary start offset |

The recommended S183 package covers the supported rows together. This
is a public modeling proposal rather than a collection of backend-only
mini milestones. The draft's new APIs are not approved yet. Preserve
existing contracts, qualify actual public composition and record any
unsupported combinations explicitly.

**Review decisions:**

1. Keep signed tuples; use None for an unbounded tuple side, with the
   old through_all=True spelling unchanged. Do not re-export the retired
   public Depth enum.
2. Use a small ToObject(reference, offset=0) side value for references;
   use start_offset and from_object for the start and to_next for the
   single-sided search. No new builder or generic reference hierarchy.
3. Include exact reusable planes; admit a body face only if the existing
   observed owner and exact point-pick proof can establish its identity.
4. Retain explicit material ownership; do not allow To Next/To Object
   join to consume unplanned bodies or symmetric clearance to create
   an unplanned aggregate result.
5. One coherent milestone after public source/IR/geometry acceptance;
   no product implementation or number assignment from this draft alone.

The detailed command mapping, source-owner analysis, test matrix and
retained failed attempts follow below. The latest complete direct result
is **50/50** at 3f8dfd85, [run 49782702350](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49782702350). The preceding 40/40 run 49780613140 established exact reference joins.
The preceding 39/40 run 49779976265 falsified the predicted implicit
face join. The revised exact-participant test passed its complete
geometry, identity, edit and reopen checks. These are direct research
results, not full CBPF qualification.

## Candidate public contract (for review, not approved)

The primary design choice is to preserve the existing signed interval
syntax and the existing explicit through-all keyword, rather than invent
a general extrusion builder. Use None for an explicitly unbounded tuple
side. This is a review candidate, not an available API. S56 deliberately
removed Depth.THROUGH_ALL from the public API when hole constructors
adopted through_all=True (CHANGELOG.md, Step 0056). Depth is now internal
to the hole contract, not exported by cbpf. The earlier draft incorrectly
treated it as an existing public value. Preserve that accepted API
decision; do not make Extrude depend on the hole-specific enum or
introduce a duplicate sentinel merely to spell an open interval.

```python
# Existing source, unchanged.
sketch.extrude(10)
sketch.extrude(10, dir=Direction.BOTH)
sketch.extrude((-2, 8))
sketch.extrude(through_all=True)

# Candidate extensions, not implemented.
sketch.extrude((-back_mm, front_mm))
sketch.extrude((None, front_mm))
sketch.extrude((-back_mm, None))
sketch.extrude((None, None))
```

A finite tuple entry is a signed coordinate relative to the sketch start;
the lower entry must initially be <=0, the upper >=0, and a wholly
finite interval must have positive thickness. Inside a two-entry tuple,
None explicitly means that side has no finite end. Outside a tuple,
distance=None remains valid only with a reviewed explicit extent mode
(the existing through_all=True or a new to_next=True). A finite zero is
a real zero-length side, not an unbounded side. Reject any tuple with
through_all=True or to_next=True to prevent competing extent definitions.
Unbounded tools require an exact eligible cut receiver and cannot be
named or realized as an independent infinite body. Preserve
through_all=True as the existing negative support-normal cut, including
its current eligibility; (None, 0) would be the equivalent new signed
pair, (0, None) the opposite direction, and (None, None) both sides.
A numeric zero with no authored expression may be omitted on the wire;
an expression currently evaluating to zero must retain its dependency.
Do not change the existing Direction.BOTH total-thickness convention or
admit a second direction argument with a signed tuple.

Shape2D.extrude and Sketch.extrude should use the same finite scalar and
tuple normalization. Shape2D has no attached receiver and must not accept
an unbounded tool unless a separately reviewed consumption contract
supports it. Keep the existing scalar/tuple wire format for old inputs.

### Reference and start modes

Pinned schema now confirms to / to2 independently accept a selected
point on geometry, named plane or construction point. The second side
only ends on a level parallel to the sketch; a slanted or curved face
is refused. The command accepts to_offset / to_offset2 as independent
length expressions. To Next is a separate one-sided mode and is not
compatible with symmetric or through-all extent. The command also
accepts start_offset and from, and symmetric_offset has a distinct
two-body result contract.

Prefer direct keywords for genuinely single-sided start/extent choices
rather than a class hierarchy. A candidate for review is
`sketch.extrude(to_next=True, dir=Direction.POSITIVE)` and
`sketch.extrude(distance, start_offset=offset_mm)`.
For To Object on independently selected sides, review the smallest
explicit reference value carrying a source and optional offset, in the
same signed-side tuple convention; avoid arbitrary raw XYZ picks or
invented target identity. Do not commit the reference spelling before
the actual source-binding path and direct feasibility are checked.

A named parameter-driven construction plane is a useful first reference
witness because it avoids ambiguous point-pick identity. Exact body
face/vertex and construction-point variants must retain actual source
identity rather than resolve the first geometrically matching face.
To Next is dynamic geometric search, not To Object with a fixed source.
For a Join, the pinned upstream test at lines 684–705 demonstrates
consumption of the nearest lid despite an explicit Base target. Do not
admit that mode through the current single-receiver contract without a
separate measured result/ownership decision.

Separate symmetric clearance offset from ordinary signed start offset:
the former can create two independent bodies and must not be accepted
as a scalar result merely because the same Extrude command is used.

## Evidence and concrete owners

The retained #1096 direct probes at
07c9719a7d63ba1dc8b81663d414df788a42bd88
(tests/integration/backend/solidcraft/test_extrusion_extent_boundary_probe.py)
cover four finite and four mixed cut witnesses: positive/negative primary
direction and initial opposite distance 0/nonzero. They retain original
feature identity across independent parameter changes and cold reopen.
Run 49569503938 passed 46 total direct cases including the two new
zero-initial mixed sides. This is backend feasibility, not CBPF acceptance.
The mixed cut is on an explicit selected Stock, with a sketch at z=10 and
unaffected Above/Below bodies; the direct probe bypasses the mixed planar
root guard, not a proof of the public same-support authoring contract.

The original audit section 8.3 (revision
71216210cf6db52f4c117e7ad00c58a73ecfb252) cites pinned 0.61.0
extrude_convention_tests.rs:36–51 (symmetric total), 221–242 (mixed
through-all/finite), and 655–683 (To Next recomputes when a slab changes).
The last case is an upstream assertion, not an independently run CBPF test.
Inspect the actual To Object command fields and explicit target identity
before selecting an API. No SolidCraft upgrade.

| Existing owner | Design impact |
| --- | --- |
| frontend/sketch.py and the existing profile extrude entry | Preserve public signatures except reviewed extent inputs; convert both finite tuple values with existing dimension conversion |
| ir/extrude.py ExtrudeIR | Keep authored_interval as the single signed finite interval owner; validate evaluated initial bounds, retain expressions; bounds remains numeric inspection only; serialize tuple entries individually using dimension_dict |
| ir/parameter_units.py | Confirm each authored bound/reference offset receives the existing length unit role; no new parameter registry |
| backend/solidcraft/translators/extrude.py | Current tuple path uses intent.bounds() and drops the zero-side field. Lower authored expressions instead. Retain a zero-initial symbolic second side; only omit a genuinely fixed zero. Preserve existing scalar and symmetric command behavior |
| backend/solidcraft/commands/extrude.py ExtrudeCommand | Current distance2 is float only; widen to expression string where required. Independent unbounded side fields must be emitted only for the selected mode and mapped using measured direction semantics |
| Existing material and reference owners | Preserve exact tool/target identity, attached sketch rules and scalar/aggregate restrictions. Inspect all through_all, bounds and authored_interval consumers before changing contracts; reject unsupported standalone/datum/lettering/taper combinations explicitly |

## Acceptance and ordered implementation

1. Reconcile command schema, UI modes, exact fixed-target support and
   To Next/Object behavior against the pinned upstream code and #1096.
   Record reviewed API, mode eligibility and remaining bounds in the
   change-first record before product implementation.
2. Implement all approved extent inputs through the existing frontend,
   IR and command path. Add cheap validation, unit-role, serialization
   and parameter-expression tests. Preserve literal payload compatibility,
   existing signed distances, symmetric total, direction conflict diagnostics,
   and current text/taper restrictions.
3. Exercise finite and mixed extent composition with neutral IR adapter
   tests and representative public source integration. Use independent
   geometric oracles, explicit participant and source identity.
4. Qualify any selected reference mode with exact saved-reference and
   geometry replay; do not replace it with a frozen initial scalar.
   Full package acceptance and one immutable milestone after review.

| Witness | Independent expectation |
| --- | --- |
| Finite sides, radius 5, first=10 second=4 | Positive direction: z=-4..10; negative: z=-10..4; volume=350*pi mm³ |
| Independent edits | first 10→17, second 4→7 then restore; volume=25*pi*(first+second); unchanged feature and witness |
| Symbolic zero side | Initial thickness 10; second 0→7→0; preserved expression and feature, no silent field omission |
| Mixed cut | Stock 40×40×height, sketch z=10; cut depth h/2-10+finite (positive) or h/2+10+finite (negative); for the measured disjoint boundaries V=1600*h-25*pi*depth |
| Mixed cut edits | height 40→50; finite 5→8 or 0→8 then restore; exact Stock identity, Above/Below each 800 mm³ untouched |
| To Next | Reproduce pinned changing-slab witness and compare against fresh model geometry; exact target policy and no-hit refusal required |
| To Object | Verify selected object identity and recomputation after its edit, both orientations as supported; invalid/missing reference rejection |
| Negative cases | reversed/nonspanning or both zero bounds, conflicting direction, incompatible mode or operand, invalid references, no mutation on definition refusal |

### Acceptance placement and compatibility lock

Extend the existing frontend extrusion tests
`tests/unit/frontend/test_extrude.py` rather than create a separate
public extent model. Its existing tests cover five finite modes,
distinct tuple-versus-symmetric intent, exact Sketch/Profile source,
and seven invalid combinations with the established Expected nonzero
diagnostic. Retain all of them. Add public tests for both authoring
entry points, especially one initially zero expression, wrong units,
bool and nonfinite values, nonspanning signed bounds and an incompatible
direction. Check old literal IR and command payloads byte-for-byte where
their serialization contract is unchanged.

Place new neutral command/plan tests with the existing adapter
extrusion tests. Assert independently authored expressions in distance
and distance2, correct direction, selected reference IDs and offsets,
omitted versus explicit zero fields, and exact target binding. A
reference mode must not be accepted by an existing finite-only datum
or lettering consumer simply because a numeric measurement exists.
Check wrong root/order/owner, unsupported face role, unbounded new
body, invalid cut receiver and invalid mixed keywords before mutation
where the public authoring information suffices.

Extend the existing public geometry corpus
`tests/integration/forge/test_extrude_native.py` with representative
saved expression edits, not a duplicate of every direct-command probe.
The neutral backend integrations should cover the wire and observed
identity path; public Forge integrations should establish ordinary
model authoring and exact composition. Keep the research branch
#1117 outside the accepted test inventory. Reuse its analytic oracles,
not its direct command construction as a substitute for testing the
public path. Maintain complete DEV gates for the approved milestone.

## Forward design queue — functional differences only

Use the completed audit #1106, not a new inventory or architecture
program. No numbering after the current P4 package is assigned here.

- Public sketch constraints: first expose the accepted internal S147–S153
  relation and driving dimension subset using existing source identities.
  Audit sections 22–23 distinguish existing coincidence, point-on-curve,
  horizontal/vertical, parallel, line/round equality and connected tangent
  from missing midpoint, collinear, general tangent, line-round perpendicular,
  symmetry and other distinct roles. Do not rebuild the solver or infer
  general driven dimensions. Verify public authoring, independent edits and
  downstream profile geometry as one functional family.
- Associative construction and projection: reuse existing construction
  planes and cardinal/reference owners. Sections 13–14 identify actual
  additional reference intent: face-relative offset/midplane, three-point
  plane, line/point and tangent plane, selected point/axis construction,
  sketch projection/link. A fixed frame is not proof of associativity.
  Exact subset to be reviewed before allocation; do not reimplement
  existing Plane.move/rotate.
- New profile/path solid operations: section 8.3 identifies Sweep, Pipe and
  Coil as missing public feature candidates; face-based Loft is a separate
  extension of existing Loft. Group by actual shared profile/path/axis
  semantics and pinned engine evidence rather than create a generic new
  feature framework.
- Existing material/occurrence blockers #1030/#1032/#1033 remain separately
  recorded; do not reopen R1–R5 or promise unsupported combinations.

## Pinned schema and concrete implementation review (2026-12-16)

The actual 0.61.0 schema is
[features.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/features.rs)
(ExtrudeParams) with reference shapes in
[types.rs](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/schema/types.rs).
Use that revision, not the current upstream default branch.

| UI/extent intent | Command fields | Exact additional restriction |
| --- | --- | --- |
| Two finite sides | distance, distance2, direction | Each expression is authored; the second runs opposite to the first |
| Either side Through All | through_all / through_all2 | Exact material receiver; no standalone infinite body |
| Either side To Object | to / to2, to_offset / to_offset2 | to2 supports levels, not slanted or curved faces; do not generalize first-side behavior |
| To Next | to_next | One-sided; no symmetric or conflicting extent; dynamic nearest material |
| Offset start | start_offset | Signed length relative to start plane; verify both orientations |
| From Object | from, optional start_offset | Named plane/point or point selection; follow actual reference |
| Symmetric clearance | symmetric_offset, start_offset | Potential two-body material result, distinct from ordinary symmetric total thickness |

Pinned tests extrude_convention_tests.rs:249–359 cover both through-all
sides, second-side To Object/offset, two-object joins and typed curved
or slanted second-side refusal. Lines 477–596 cover symmetric clearance,
two independent wings and invalid mixed settings. Lines 613–735 cover
To Next behavior, replay, nearest-lid consumption and per-region
termination. These upstream assertions are not CBPF acceptance.

Research draft [#1117](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1117)
adds seven isolated direct-command cases for named To Object planes and
offsets in both directions, finite/To Object and both-object sides,
start offset and From Object, and To Next with a moving slab. Their
oracles use exact bounds, analytic volume, unchanged unrelated witness,
feature ID, independent parameter edits and cold reopening. Focused qualification [49776204897](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49776204897) passed all seven cases at 55216f5d, including independent positive/negative To Object offsets, both-object extents, finite/To Object, From Object/start offset and To Next. Static, architecture and affected module gates passed. The first run failed format and Given/When/Then test-contract checks before geometry; both were corrected without changing the geometric assertions. The branch must not merge.

### Required consumer review before implementation

| Current consumer | Consequence |
| --- | --- |
| frontend/primitives2d/shape.py and frontend/sketch.py | Both currently pass literal tuple entries through without dimension conversion. Share conversion; do not duplicate numeric semantics. |
| ir/parameter_units.py | Existing tuple/dataclass walker already visits each ScalarIR with default length role. No new parameter system is necessary. |
| ir/extrude.py | Current tuple validates fixed numeric values only and serializes a raw list. Extend finite tuple values with dimension_dict per side. Retain authored_interval for finite distance-only bounds. |
| translators/extrude.py | Current non-ScalarIR branch calls bounds(), freezing numeric values and omitting zero. Preserve existing scalar/symmetric path; for a signed tuple, lower upper and -lower as authored expressions. Maintain literal one-side compatibility. |
| commands/extrude.py | distance2 is currently float only; widen to expression string. Preserve bind/bind_targets invariants and exact command target membership. |
| translators/sketch_features.py | Standalone realization currently refuses through-all and actual Face support. Extend the guard to any unbounded side, not just the legacy flag. |
| translators/booleans.py | Exact face/cardinal source and unshifted Boolean receiver rules are already implemented. Mixed unbounded cuts must use that binding, not realize a temporary infinite tool; never allow join or arbitrary implicit participants. |
| ir/shape.py, ir/sheet_metal.py, backend/solidcraft/named_edges.py and pattern_sources.py | Existing finite datum, full-depth sheet cut, named-edge and pattern eligibility use through_all or numeric bounds. Review all before widening; dependent/reference extent must not accidentally pass a finite-distance guard. |

Prefer one neutral semantic query for unbounded sides and a clear finite
distance-only bound contract where actual consumers need it. Do not
introduce a new operation hierarchy or a duplicate result ledger.
Reference/start modes may need a distinct local intent record only if
the actual representation cannot carry the existing selected dependency.

### Initial acceptance matrix

| Form | Scope to qualify |
| --- | --- |
| (0, 10), (-10, 0), (-4, 10) | Old literal payload and geometry unchanged |
| (-back_mm, front_mm) | Independent length roles, serialized expressions, both sides edit/reopen |
| (-back_mm, 0) and (0, front_mm) | Fixed zero omittable; parameter-driven zero remains authored |
| Mixed finite / None tuple | Both orientations; same exact cut receiver, unbounded side cannot be standalone or joined |
| Both unbounded sides | Same receiver cut; exact unaffected witness; no dynamic participant admission |
| Named plane reference and start offset | All nine measured start variants passed; reuse existing plane binding; qualify public authoring and exact dependent bounds |
| To Next | Direct standalone and fixed-target cut witnesses passed; no automatic join admission |

### Concrete plane-reference contract for review

Use the existing public ConstructionPlane and Plane values. One small
explicit side value is justified for an independently offset To Object
reference; it is not a new feature hierarchy. Candidate spelling:

```python
lower = Plane.XY.move(z=-back_mm)
upper = Plane.XY.move(z=front_mm)

# Candidate API, not implemented.
sketch.extrude((ToObject(lower), ToObject(upper, offset=extra_mm)))
sketch.extrude((0, ToObject(upper)))
sketch.extrude((ToObject(lower, offset=-2), front_mm))
sketch.extrude(10, start_offset=3, from_object=lower)
sketch.extrude(to_next=True, dir=Direction.POSITIVE)
```

An offset is measured in the selected side's travel direction for To
Object; a negative offset stops short. Across the nine measured start variants,
start_offset is measured from the selected start plane along the sketch
normal, including negative and symmetric extrusion travel. Do not equate To Object offset with a world-Z
translation. Initially qualify parallel reusable planes; slanted first
side and curved face termination are separate evidence-based eligibility
questions. The second side's level restriction is an actual upstream
boundary. The small ToObject value carries an exact selected plane or reviewed
exact planar face and one length offset. Keep the owner-local reference intent and no raw
XYZ picks. Do not add a generic reference superclass.

The existing ExecutionContext.plane_reference in
backend/solidcraft/executors/context.py constructs and caches each
ConstructionPlaneIR within its active owner, returns the exact feature
ID and preserves its authored scalar expressions. Reuse it for the
end/start reference during extrusion execution; no duplicate plane
cache. The pinned PlaneParam schema accepts a construction feature ID,
so bind {"plane": observed_id} rather than a display name. The expanded research at 2b182138 passed all 16 cases in run 49777037323, including exact feature-ID addressing on both end sides and From Object, both through-all fields and fixed-target To Next cuts. The initial expanded attempt at 7bb30365 failed formatting only; assertions were preserved. A reference plane that is used by both start
and end or another sketch must keep the same existing cache key.

The current ShapeTranslator plans independent solid roots in declaration
order. To Next depends on earlier visible material; this is a real
dependency contract, not an ordinary independent scalar extent.
Qualify one-sided standalone creation and a fixed-receiver cut only
where the saved result and exact participating bodies are verified.
An automatic Join that can consume an unplanned nearby body is outside
the initial scalar result contract. Do not simulate To Next by measuring
an initial distance and storing it as a constant.

### S183 recommended bounded implementation scope

The direct reference and fixed-target cases are now sufficient to
prepare a coherent extrusion extent package rather than a sequence of
one-field milestones. Subject to review of the public syntax, implement
the following together:

- Finite symbolic signed intervals for Shape2D and Sketch, including
  zero-initial authored opposite lengths and retained expression units.
- Mixed and both-side through-all using the existing exact support cut
  contract. Validate unbounded tool usage in BooleanIR, not solely the
  backend planner. Preserve the legacy through_all=True behavior.
- To Object on existing reusable construction planes with independent
  side offsets, using the existing owner-local observed plane IDs.
  The direct planar face-name replay also passed; consider the exact
  Face form when the existing owner resolver can prove a unique pick.
  Do not lower it as a new independent construction plane or a frozen
  point, and refuse a pick ambiguous across observed bodies.
- Ordinary start offset and From Object on the same supported plane
  family. Keep symmetric clearance separate: it may create two bodies.
- To Next as one-sided standalone creation or exact bound cut, with
  an explicit declaration-order and recomputation contract. No implicit
  consumption of a nearest lid by Join.
- Explicit single-receiver To Object Cut and Join where the actual
  end-reference family preserves the exact material participant. The
  40-case run proves separate stopping-slab retention for the measured
  plane and exact planar face Join; it does not prove arbitrary topology.

Body-face To Object/From Object selection and dynamic nearest-body
replacement are separately investigated in #1117. Run 49777655578 at
cc99b6e1 repeated all sixteen passing cases, then stopped at the first
face case: its initial measured geometry was correct but the test
incorrectly expected a GeoRef object in the editable extent.to field.
Pinned edit.rs:1774,1878–1932 explicitly excludes face_names from
timeline.inspect; pinned format/v85/extrude-reference-points-name-no-face.rs
explains that picked face names are saved separately in To, From, To2
order. The corrected probe at f0530495 reads the saved feature's exact
face_names field in document.json (or plain JSON), preserving all
geometry, participant, identity, edit and cold reopen assertions. Run 49778300224 passed all 21 cases at f0530495 (including all four
exact face-name persistence cases and dynamic nearest-body switch).
The first sixteen assertions remain unchanged. The switch case moves
Near from z=20 to z=50, past Far at z=40, then to z=10 and back;
the independent new extrusion ends at z=20,40,10,20 respectively,
with both slabs untouched and stable feature identity after each reopen.
Face replay proves the exact saved face name for the unique observed
planar pick and retains it across the height cycle 20,35,25,20.
This does not prove all coincident pick geometries or arbitrary
occurrences. Keep the candidate face extent bounded to unambiguous
exact selected face observations and qualify CBPF source binding.
Expanded revision 15d28b10 passed all 31 cases in run 49778976910.
Nine start witnesses cover all three directions with no start reference,
a named plane and an exact plane ID. Independent signed offsets 3, 5,
-4, lengths 10, 17 and a moving reference verify that offset shifts the
start along the sketch normal, not along extrusion travel. For symmetric
finite extrusion the shifted start remains the center of total thickness.
Four new cases use the exact attached top face of Stock, an explicit
cut receiver and independent height edits 40→50→30→40: first-side
through-all, second-side through-all, both unbounded sides and To Next
inward. The plate loses exactly pi*25*height and both unrelated axial
slabs retain 800 mm³ each; the feature identity survives reopening.
This closes the earlier direct attached-support feasibility question,
not the public CBPF authoring/ownership acceptance.
The preceding run 49778733478 failed only formatting, corrected in
15d28b10. Revision f3a1ddb9 passed all 35 direct cases in run 49779336939.
The four planar face cases also verify exact point classification by
body and persistent face name. One new witness places two slabs with
coincident shared planar faces: the same point independently classifies
as on both bodies with different persistent names and opposite normals.
Three new To Next witnesses refuse no-hit, symmetric conflict and
through-all conflict; timeline, parameters and unrelated solid remain
unchanged. This is a measured ambiguity and refusal boundary, not a
claim that CBPF already implements the guard.
No new construction-datum system, general multi-body extrusion, separate
parameter registry or engine upgrade.

### Exact planar face selection: proof before lowering

The pinned extrusion object-target wire accepts a raw picked point for
a face; it does not accept a body-qualified FaceRef object. The stored
feature has the point and a separate persistent face name. Consequently
a CBPF Face must first resolve through its exact existing owner/result
and observed face selection. Do not equate its observed coordinates
with its identity.

Pinned `crates/engine/src/cmd/inspect.rs:58–66` exposes
`inspect.classify_points` with an exact body, world-space points and
optional persistent face name. It returns an exact trimmed classification
and persistent face name when on a boundary. This is a candidate
read-only preflight for the selected face and potential competing bodies.
The 35-case run verifies exact classification on the selected face,
outside the distant witness, and two distinct faces at a shared point.
It is not yet a CBPF capability: review the actual pick tolerance and
the owner-local/world transform before accepting it. At a shared edge,
the command without a face qualifier returns the first containing face;
do not infer unique topology from that result. Exclude ambiguous picks,
mesh bodies without exact classification and unsupported occurrence
scopes instead of choosing a nearest face arbitrarily.

Pinned eval.rs:32288–32310 and 32338–32464 establish the actual
capture behavior: extrusion To/From picks are resolved in the feature's
component frame, not unconditionally world coordinates. Candidate
bodies are searched for nearest eligible object face within
max(body.size()*1e-3, 1e-3) mm; persistent name lookup can disambiguate
some but not all equal-distance picks. An edge/vertex without a cap
may retain no face name at all. The pinned naming.rs:1727–1752
model.faces spot starts from the roomiest triangle's incentre, projected
onto the analytic surface where appropriate, rather than a potentially
out-of-face centroid. These concrete facts justify the existing spot
plus exact classification, but classification alone is not proof against
a competing face inside the larger pick tolerance. A conservative
owner-local proof may use measured bounds to rule out other eligible
bodies beyond that tolerance, with unique persistent names and the
actual source spot verified. Do not claim arbitrary cross-occurrence
support; component placement pinning adds a separate dependency.

Initially retain the existing observed exact planar face point and
normal, with proof that no other eligible face can intercept its pick.
The measured saved design tests check the captured persistent name and
parameter-edit behavior. No production save/read cycle should be added
solely to resolve this command; either a read-only exact proof suffices
or keep Face outside the first public implementation, leaving measured
construction-plane references available.

### Reference cuts and material join boundary

Revision 58d22f17, run 49779976265, executed 40 cases: 39 passed and
one failed. The three plane-reference/through-all and both-reference
cuts passed exact receiver volume, independent edits and reopen.
The construction-plane join passed the same checks and preserved Lid.
The face join counterexample is important: the predicted implicit
consumption of Lid did not occur with the explicit Base target. The
first inventory assertion found Base, Lid and Witness, not just Base
and Witness. Consequently the remaining face-case volume, exact
identity and replay assertions were not reached. Preserve this failed
hypothesis as evidence; do not treat it as a product defect or a
complete face-join qualification.

Revision 202c04ad passed **40/40** in run 49780613140. The revised
face case proves analytic Base volume, separate Lid volume and bounds,
stable feature ID, saved face name, independent limit edits and reopen.
Both plane and face To Object joins kept the explicit Base receiver and
left Lid independent. The earlier failed run is retained; no case was
removed. The bounded explicit-target To Object join is therefore a
review candidate, with face eligibility conditional on exact pick
identity. Do not equate it with automatic To Next joins: the pinned
upstream To Next example consumes the stopping lid even with an explicit
Base target. Do not extend that material-participant behavior by analogy.

Run 49779765449 was refused by the formatting gate, before geometry.
The corrected 58d22f17 passed static gates; its single failure is the
participant hypothesis above.

### Extent ownership and lowering decisions

Maintain the old signed tuple representation and legacy fields. New
reference values need only carry the source plane and offset. A finite
distance tuple retains each authored expression; a reference extent
must never be normalized to an evaluated initial length.

For two finite tuple entries, retain the established positive-primary
convention for nonzero bounds and preserve the literal one-sided wire
behavior. A symbolic zero must remain an authored expression. For one
unbounded side and one finite side, always lower the unbounded side as
the primary through_all field in its explicit direction and the finite
side as distance2 (omitting only a genuinely fixed zero). Do not use a
secondary through_all2 field with a finite primary that could become
zero. For two unbounded sides use both explicit mode fields. Use no
magic numeric infinity.

This decision follows the ten additional measured witnesses in #1117,
revision 3f8dfd85, run 49782702350 (50/50). Both initially zero primary
finite orientations and subsequent independent edits/reopen passed.
Finite signed distance edits crossing zero produced the span between
the actual endpoints, including two endpoints on the same side of the
sketch. This is measured solid behavior, not a guarantee of preserved
face roles or every finite-datum consumer through a topology change.
Primary To Object with a finite secondary (zero/nonzero initially) passed
in both directions with independent edits. This does not establish
reference sign crossings or coincident termination.

The secondary Through All counterexample is decisive: asymmetric Stock
z=-20..20 and sketch z=10, finite primary initially 0, explicit negative
direction. The second through-all cuts 30 mm toward negative Z, not the
10 mm positive-side reach. At primary magnitude 5 it cuts the expected
positive reach plus the negative finite depth (15 mm); restoring zero
returns to the negative reach. Both zero-primary orientations were
measured. Pinned eval.rs:21864–21897 selects the second reach by first<0,
which cannot distinguish directions at zero. Retain the witness rather
than claim that through_all2 is universally safe. The primary unbounded
mapping avoids the observed failure without a new architecture. Add a
public zero-initial and zero-after-edit regression for each direction.

Pinned ExtrudeParams also exposes to_body_apart: true is the current
default for a new To Object Join; false is legacy behavior. Consider
explicit true for an exact single-target To Object Join and verify it
with the real command. Never send that option to unrelated modes or
assume To Next has the same participant contract.

Separate the authored side lengths from actual finite sketch-relative
bounds. Existing authored_interval()/bounds() consumers (cardinal
datums, named edges, sheet full-depth tests) require the latter.
When ordinary start_offset is a supported finite expression, account
for it in the actual finite interval rather than silently reuse the
old origin. The command lowering must retain the original distance
and start_offset fields independently. For a genuinely reference-
dependent end or start, do not claim a finite authored scalar bound
or allow it to pass an existing finite-only consumer merely because
its initial geometry can be measured.

BooleanIR currently enforces exact source and receiver identity only
for right.through_all. Extend that semantic check to every unbounded
side. Standalone realization, name assignment and joint-cut eligibility
must use the same classification. Keep exact finite-only checks for
lettering, taper, named-edge and sheet-specific cases until each new
combination has evidence. Reference-based standalone extrusion must
retain its source dependency without introducing an implicit material
participant.

Use the existing plan_sketch_feature and receiver-bound
_emit_face_extrusion route. Bind construction references through
ExecutionContext.plane_reference before executing the extrusion; use
the observed feature ID returned by that owner. The new reference
fields remain neutral until this binding step.

No product code or numbered step allocation is authorized by this design.


## Pinned production contract comparison

The accepted S95 inventory pins production SCPF at
538faa7e999b5b40c111d1a7c105bbceb15c7ce5. The actual
[Sketch.extrude implementation](https://github.com/brainboxemb/lib.py.cad.scpf/blob/538faa7e999b5b40c111d1a7c105bbceb15c7ce5/cadlib/src/scpf/frontend/sketch.py)
uses signed scalar distance, sym, profiles, exact_regions and the
production Depth.THROUGH_ALL sentinel; standalone extrusion requires
finite nonzero distance. It converts a negative scalar to positive
magnitude and explicit negative direction. Through-all is attached only,
and sym cannot be combined with it.

Current CBPF DEV at 022d1739 already has signed scalar and literal signed
tuple extent, explicit dir (BOTH means total thickness), name, taper_deg
and owner-checked profile selection. Shape2D.extrude and Sketch.extrude
both construct ExtrudeIR, but currently pass literal tuples unchanged
while normalizing scalar lengths with dimension_value. Sketch additionally
provides through_all and profile selection. These accepted API differences
must remain; restoring production Depth or sym aliases is not necessary.

| Contract | Proposed disposition |
| --- | --- |
| Signed scalar / symmetric total thickness | Preserve accepted CBPF calling convention and direction |
| Through-all attached cut | Preserve current through_all=True eligibility and deferred exact receiver |
| Independent signed tuple | Extend the existing shared intent, with symbolic finite endpoints; proposed None for open endpoint |
| Reference end and start modes | New public CBPF contract, not routine restoration of the pinned production API |
| Profile selection and taper | Preserve current behavior and explicit restrictions; no implied widening of taper compatibility |
| Shape2D versus Sketch | Reuse scalar/bound normalization; do not broaden unattached infinite tools or invent profile ownership for Shape2D |
| Migration | No proposed migration for existing accepted CBPF models; this is not byte-compatible production SCPF API parity |

The newly proposed public modes therefore require the bounded contract
decision. The production comparison is against the existing accepted S95
pin, not a claim about a newer production release. The evidence and
command-field mapping in this proposal separately use the exact pinned
SolidCraft 0.61 runtime.
