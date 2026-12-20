# S185 — Change 0454 development record

This annex preserves the complete chronological change record as it
stood at [c82c0464](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c82c0464d5f02285d2aa201883218822ab85ffe2/docs/dhf/changes/0454-semantic-revolved-edges.md).
It is historical design, implementation and qualification evidence,
not a second active design or work plan. Earlier proposals, failures,
superseded decisions and intermediate status statements are retained
in their original order. The current decision, impact analysis and
acceptance conditions are in [Change 0454](../../dhf/changes/0454-semantic-revolved-edges.md).

---

# Change 0454 — Semantic revolved edges (S185)

Refs #968/#972, #1127. Functional coverage selected and approved on
2026-12-16. Base DEV f902da01 (S184); verify S184 permanent evidence
and snapshot before Ready. Direct witness #1127 head 87a442fa,
run 50003879932, passed 1/1 (4.34 s backend): a full-turn stepped
annulus has distinct inner and outer end rings and shoulder; an
exact observed outer-ring chamfer retains the inner rim, shoulder,
analytic volume and saved radius/station/chamfer edits.

## Scope and existing owners

Extend existing Edges.from_vertices, between (two adjacent profile
segments), at_start and at_end for full-turn named closed contours
about an in-plane axis. No new selector API. A surviving non-axis
vertex generates a circular edge. A vertex on the axis generates no
circle; reject a missing or ambiguous edge. Full-turn revolves have no
extrusion caps: do not reinterpret from_profile(top/bottom).
Partial turns, removed or interrupted rings and arbitrary profile
face/operation pairs remain outside this initial delivery.

Reuse frontend provenance and name normalization, the existing
NamedPick/ObservedPick and named-edge topology observer, and
EdgeModifierCommand. Capture the original sketch bindings when
executing the standalone revolve. Match the actual circle using its
axial station, radius, circumference, observed points and exact
two-face adjacency; retain the exact persistent edge name for rebind.
Use existing rigid-history transforms and receiver-preserving
feature-pattern history where the original ring survives. No public
numeric picks, generic registry, second executor or geometry kernel.
Only initial binding evaluates existing scalar axis geometry; retain
authored expressions and saved feature dependencies.

## Acceptance

1. Reuse authored selectors without changing existing extrusion,
   sheet or other named selection contracts. Test name ownership,
   axis-degenerate, missing/ambiguous, partial-turn and cap refusal.
2. Public full-turn stepped annulus: shoulder fillet, outer rim
   chamfer, preserved inner rim and saved edits; use independent
   geometric or analytic evidence, including exact surviving circles.
3. Exercise a receiver-preserving cut/pattern before the named
   modifiers and fixed rigid transform; do not broaden unsupported
   histories solely to pass an example. Check actual Star Knob
   composition before claiming catalog-level closure.
4. Update existing API/specification/verification and CHANGELOG.
   Focused tests then full Draft, Ready and permanent evidence.
   No MAIN/runtime change.

## Object-model correction before Ready

The maintainer identified repeated operation-specific selection patches.
The [object model review](../../notes/planning/s185-object-model-review.md)
records the actual class and instance relationships, the three duplicate
history decisions, the proposed common source/path and observation
contracts, and cross-operation reconciliation. This is a design for
review, not an accepted implementation. Preserve the existing four
positive witnesses, do not add more producer-specific patches, and
resolve the common ownership path before Ready. No new public selector
syntax or parked sketch-solver expansion is authorized by this note.

### Revised domain model direction

The maintainer expects generic Shape/composite Shape, generic Operation,
and collections of participating objects and applied operations. The
review now defines this core model before additional profile-selection
interfaces. A Shape exposes its producer and derived ordered operation
history; exact typed operands and output roles remain authoritative.
Reuse ShapeIR, LineageProvider, Operand/Application and existing result
ownership. Do not add a separate mutable timeline or parallel graph.
This revised conceptual design is pending review, not implemented.

## Approved correction — common operation domain

The maintainer requested implementation of the generic Shape and
Operation model and sufficiently detailed architecture documentation
with class diagrams. The previous DSD #477, 01-operations.md and
05-external-evidence.md already establish immutable authored lineage,
common operand application and observed topology as distinct concepts.
The S103 closeout accepted those bounded pieces, not a universal
operation model. PythonSCAD evidence is authored graph/evaluator
separation; build123d evidence is common Shape behavior, ShapeList and
kernel ShapeHistory. Neither is evidence for an identical editable
feature timeline. Do not copy external code or claim equivalent APIs.

Implement in existing IR owners, not a new domain graph:

- OperationIR is the common neutral base for actual solid producers.
  It provides lineage and an immutable role-aware operand view over
  existing typed fields. SourceOperationIR retains its original
  origin delegation. Primitive creation, Extrude, Revolve, Loft and
  sheet creation participate. SplitSideIR is an output-role view,
  not a second operation. No redundant public CompositeShape wrapper.
- ShapeIR.producer and ShapeIR.operations expose the original
  operation and derived ordered OperationCollection. Preserve the
  legacy receiver_history API and identity/offset ordering by
  delegating to the same walk, with creation excluded for that use.
  Separate a receiver history from tool dependencies and stop at
  independent material boundaries. No new serialized fields.
- Resolve the source definition via the same operation collection;
  define reference continuity on the operation relationship once.
  A definition link may be readable through copy/mirror without
  implying evaluated edge identity. A backend must still establish
  a surviving edge on the correct material result.
- Move application receiver checking to the existing lineage
  contract rather than a Boolean/SourceOperationIR type switch.
  Use exact identity and keep atomic authoring. Preserve public
  signatures, feature naming restrictions and diagnostics.
- The adapter must consume the exact authored origin, not infer a
  producer from concrete command kinds. Track authored result identity
  on the existing planned result where needed. Retain the existing
  execution ledger and topology observation. A qualified physical
  boundary mapping remains geometry-specific; no generic optional
  field bag and no claim that untested Loft/Sweep bindings work.

Acceptance: source tests cover generic primitive, extruded, revolved,
ordered loft, sheet and composed material intent; exact role operands,
same-receiver operations, copies/sets, owner boundaries and no duplicate
operation objects. Existing source and CAD tests remain intact.
Update the authoritative software-architecture document with actual
classes, cardinalities, instance and sequence diagrams, explicit
invariants and remaining capability boundaries. Review source-level
closure of each duplicate decision site before full qualification.
Do not implement speculative public API or new engine infrastructure.

## Consumer replay and generic construction checks

The catalog consumer witness reproduces the Star Knob geometry from
catalog DEV `d032c3fac1230e75e4e63586760d1674939348af`, source
`models/basic/star_knob/cbpf/star_knob.py` (blob
`a4896e417483f1250046724015077ab71547ab87`). Both standard and
luxury variants retain their six reliefs, crown and original flat
blind bore. Only the two lower edge selectors are changed. Independently
rebuild the coordinate-picked reference at each edited dimension,
compare closed-body volume and bounds, and measure the two lower
concentric rings. This verifies selection equivalence, not a second
geometry kernel. The upper interrupted grip perimeter is deliberately
outside this full-ring scope; its existing numeric picks are unchanged.
The catalog repository is not changed by the library witness.

The source-level construction witness implements an otherwise
unknown OperationIR and confirms that ShapeIR accepts the common
contract, not a concrete union. Unsupported adapter lowering and
geometric orientation remain fail-closed. The existing analytic
primitive and attached datum behavior is not replaced.

Focused run 50025086747: seven of eight CAD cases passed, including
the original four annulus selectors, rigid transformed ring replay,
named Extrude after applied pattern and the complete Standard Star
Knob dimension replay. Luxury nominal construction, all four literal
reference rebuilds and nominal reopen succeeded, but a saved edit
reported the prior `grip_top_fillet` missing reference
`F2:side:a1|F2:side:l4#[F4:side:c1]#2`. Do not claim that lower
semantic selection repairs this interrupted upper perimeter.
The revised witness independently rebuilds both lower selection
routes at each size and runs an original coordinate-picked saved
replay as a control. Only the matching prior-feature missing-reference
diagnostic is accepted as an explicit capability boundary; an error
in either lower modifier remains a failure. Standard additionally
replays the S184 conical point from explicit flat 180 to 118 degrees
and checks its independent volume delta.

Run 50025801116 exposed a distinct test-oracle assumption: explicit
180-to-118 drill-point editing changed the bore wall suffix from
`side:0` to `side:1` while the separately measured inner ring and
volume remained correct. A topology-changing Hole edit is not a
guarantee of the same generated face identifier. Retain the unrelated
outer chamfer identity, measure the exact current bore ring, require
its identity across save/reopen, then return to 180 and measure restored
volume. This correction does not relax the named lower edge geometry
or the ordinary dimension-edit identity assertions.

## Source review checkpoint — R6

Compare accepted DEV `ca889fd316dba50254fba2f31808168fb34db7d4`
to candidate `f53f7fc45af75a354cc8d31859df8f446f2c1ac7`.
The actual product delta is 17 existing source files, +749/-467
lines. These are inspection figures, not a target for reducing code.
No additional package, execution ledger or public model-authoring API
was introduced.

| Decision site in accepted base | Candidate common owner | Concrete residual restriction |
| --- | --- | --- |
| ShapeIR enumerates all solid geometry classes in its annotation, construction, anchor, center, orientation and Move guards | OperationIR abstract inspection; ShapeIR.geometry accepts OperationIR or SplitSideIR; nonanalytic result defaults | Analytic primitive and attachment datum calculations remain a bounded capability, not a material producer whitelist. |
| Separate structural LineageProvider and direct SourceOperationIR/Boolean application receiver extraction | OperationIR.lineage, output-role lineage and exact previous receiver in existing Application transaction | Independently consuming roots and body-copy boundaries still require their own owner validation. |
| Independent frontend contour-origin traversal, adapter material-contour traversal and command-kind origin walk | OperationCollection.source_path, operation-owned source continuity, exact authored_result metadata and authored_source_path | Source definition discovery is not proof of surviving evaluated geometry; backend retains qualified transform and physical scope checks. |
| Named operation command-family history scan and Sheet base command-history scan | ShapeIR.named_operations retains exact result objects; common authored_source_path binds the planned producer | Named-feature eligibility and sheet skin geometry remain explicit capability restrictions. |
| Single NamedPick contains extrusion bounds and optional revolve axis; observer branches on those optional values | ContourBoundary, LinearBoundary, CircularBoundary and concrete picks delegate expected edge geometry to common observation | Full circular rings and linear cap/vertex mappings are implemented; multi-section Loft, interrupted circular boundaries and new Sweep boundaries require their own measured geometric mappings. |
| Existing receiver history and feature selector indices | OperationCollection.snapshots with legacy creation exclusion; same exact offsets and owner checks | Tool histories and independent body results are intentionally not one receiver history. |

A synthetic operation demonstrates the common construction contract
without adding a producer to ShapeIR. Existing operation-role tests
retain exact ordered inputs, source references, copy boundaries and
shared split producer identity. The named-sheet stub retains the
existing request sequence. The Standard catalog witness verifies
actual geometry rather than relying solely on source checks.

The original R6 defect is addressed in candidate code. Full primary
acceptance, exact current-head Ready evidence and permanent archive
are still required. The neutral model does not imply a general
persistent topology naming capability. The remaining Luxury
interrupted upper grip replay must be reproduced against the original
coordinate-picked model before it can be classified as an independent
capability boundary.

## Second domain ownership review

The maintainer requested a broader review after the first common
operation implementation. S185 remains Draft independently of the
previous full qualification result. The first follow-up moves
material restriction, dependency, naming, pattern eligibility and
named feature face decisions to their operation or output-role
owners, reusing OperationCollection traversal. The public API and
serialized model intent are unchanged. Existing eligibility is not
expanded. A synthetic producer and exact retained split role provide
additional source-level witnesses. Full candidate verification is
required after the correction.

Outstanding: origin/frame/placement ownership, legacy numeric pattern
history, material-set consumption and ownership, backend planning
versus neutral policy, and comparable Sketch/Component relationships.
The architecture document records these as open review items rather
than an accepted architecture. S186 remains an extension witness;
no new public selector or engine feature is implied.

The subsequent ownership correction moves named and join history
queries into OperationCollection, removes the independent join producer
list from ShapeIR, and delegates component material restrictions to the
same operation or output role. The shared Lineage predicates preserve
existing material-application and feature-repeat semantics. A synthetic
applied operation and independent join producer exercise extension
without a concrete family list. No new public feature eligibility or
engine support is asserted. Sketch and Component cross-domain review
is documented but not complete.

Exact head 0365b800: full Draft run 50115259061 passed 2,600 unit,
508 source integration, type checking, architecture and tooling tests.
Ruff detected one unused import introduced when relocating the named
and join history code. Runtime health and backend were blocked by
lint; full API evidence validation consequently reported missing
observations. The import is removed without weakening tests. The
preceding runs 50113401755 and 50114542474 were superseded, not
functional failures. The next qualification must cover the new head.

## Source ownership inventory and frontend creation correction

The maintainer identified root-level loft and extrusion modules as
additional evidence of incomplete architecture reconciliation. The
[working source inventory](../../notes/planning/s185-source-ownership-inventory.md)
anchors the complete product-module denominator and distinguishes source
inspection from path inventory. The existing R6 finding remains open.

The first bounded correction groups the existing frontend operation
owners and centralizes creation of a Shape from a prepared OperationIR
and exact authored participants. Both Sketch.extrude and Shape2D.extrude
must use the same extrusion constructor, preserving their distinct
public signatures and validation. Loft and Revolve use the same result
registration path. No new public operation class, redundant IR or
serialized fields are needed: the existing concrete IR operations are
the authored operation objects. Keep the public ToObject object and
symbolic extents; retain exact errors and owner-registration order.
Tests must verify equal authored extent intent, original operand
identity and ownership, and existing full qualification. Move internal
modules only after updating their callers, source policy and API exports.
Further findings in the inventory are not accepted or deferred by this
slice.

The product implementation groups loft.py, extrusion.py and the
application contract under frontend/operations. Both extrusion
facades call the same constructor; Loft, Revolve, sheet base and
contour flange reuse create_solid. It delegates to the existing
atomic material commit rather than retaining a second registration
transaction. The new four-family regression injects a registration
failure and checks exact roots, participants and original producer
operands on retry. Internal module paths change; the documented
cbpf public API and IR serialization are retained. The source
inventory is still partial at method-level review.

### Candidate evidence and next identified sketch correction

The preceding full Draft run 50115843669 at b6a9b811 passed: 2,600 unit, 508 source integration, 539 tooling, seven architecture and 972 primary CAD cases. The new creation/rollback tests pass at 36bea7f4 (2,604 unit, 508 integration, seven architecture and 539 tooling; formatting/types passed). Run 50119141817 failed lint for four assigned lambda expressions in the new test; this blocked backend and generated API evidence. Replace the assignments with the already imported functools.partial. No assertions are weakened. The intermediate run 50118531993 was superseded by the atomic commit correction. Local Git checkout was attempted but DNS/network access to github.com is unavailable in the working container; connector reads and CI are the actual evidence.

The frontend source map now covers all 54 frontend source modules and declared classes. Method-level review is not complete. Next bounded R6.d correction: replace the SketchOperationIR union in ir/sketch_pattern.py by an abstract sketch-local copy operation contract with the existing source reference and to_dict. SketchIR must retain owner-local index chronology; operation-specific source eligibility belongs to the operation object. Rectangular suppression requires a circle seed and a suppressed grid cannot itself be copied; retain these exact restrictions and diagnostics, without implying engine support for other sources. Keep RectangularPatternIR, CircularPatternIR and SketchMirrorIR concrete, with unchanged dataclass fields and serialization. The SolidCraft translator must explicitly refuse an unrecognized operation rather than treat every remaining subtype as a mirror. Add a synthetic neutral operation witness and negative chronology/source tests. Do not mix independent planar Boolean expressions with sketch-local history or reopen the parked public solver program.

The subsequent sketch correction implements the abstract SketchOperationIR,
source address resolution, original ordered operation view and exact source
lookup. The owner delegates source eligibility to the operation object.
The adapter explicitly distinguishes a mirror from an unknown subtype.
Four new cases exercise neutral extension, foreign identity, invalid local
chronology and the existing omission restrictions. No CAD support for the
synthetic operation is claimed. The IR declaration map covers all 52 IR
modules at the pre-correction baseline. The frontend and IR maps now
cover 106 product modules; all other source paths are still only inventoried.

The remaining backend and platform source maps complete the 250-module declaration inventory at the pre-sketch baseline. They record concrete source owners and distinguish neutral policy duplication from measured backend capability. Full responsibility assessment remains open. The creation correction with the lint fix (9ab38308) passed the complete read-only qualification in run 50120147704, including backend, API validation and static checks. The new sketch correction requires its own qualification; the preceding green result is not evidence that the new candidate passes.

## R6.c — analytic primitive and placement responsibility

The inspected ShapeIR still uses a concrete five-family PrimitiveIR
union for bounds anchors, absolute and relative placement, center
coordinates, frame resolution and local datum support, although all
five types already implement PrimitiveGeometryIR. This is a neutral
extension defect, not an engine command limitation. AttachmentIR also
contains the Box dimension permutation, Cylinder axis reconstruction
and Sphere orientation invariance.

Use the existing PrimitiveGeometryIR contract as the neutral primitive
type (retain PrimitiveIR as a compatibility alias). Move effective
geometry orientation into each participating primitive; the common
default refuses an unqualified attachment. Preserve the existing
non-Cartesian Box refusal, exact symbolic dimension permutation,
Cylinder axis, Sphere invariance and Cone/Torus refusal. AttachmentIR
continues to own the exact child/support references and mating frame,
not shape-specific reconstruction. The SolidCraft translator already
owns the exact type-to-translator registration; it must refuse an
unregistered analytic primitive before emitting any CAD command. Its
direct Boolean path uses the same primitive translation owner. Do not
change scale-pivot or observed-support eligibility in this slice.

Witnesses: a synthetic neutral primitive implementing only the existing
analytic contract must work with bounds anchors, movement, frame and
cardinal datum lookup without modifying ShapeIR, and must fail closed
in SolidCraft without a registered mapping (standalone and Boolean).
Verify Box, Cylinder, Sphere attachment and existing negative cases
through the public facade; retain every existing qualification gate.
The change adds no public constructors, serialization fields, supported
engine features or new roadmap item.

## R6.e — owner chronology and occurrence actions

The inspected validate_owner loop owns separate concrete decisions for
linked copies, occurrence patterns, placement, joints, repeated
occurrence identities and nested definitions. owner_dict repeats the
action family list solely to select the index arguments. ComponentIR
and its owner serialization also enumerate the concrete action types.
The assembly planner legitimately requires explicit realization
semantics (poses, linked copies, joints, repetition).

Keep occurrence creation, placement, patterns and joints as the
existing authored objects. Introduce the common occurrence operation
contract for owner validation, owner-indexed serialization and exact
operands using the existing OperandCollection. This contract does not
inherit material receiver lineage: occurrences do not consume a solid
or replace the source definition. A local chronology object owns the
seen identities, names, prior placement, joint and terminal pattern
membership. Each existing action checks its own participants and
updates the chronology; common occurrence registration and recursive
component membership remain owner responsibilities. Preserve every
existing ordering constraint, diagnostic code and serialized field.
Component and occurrence definitions remain distinct from placement
actions.

Use the existing material OperandCollection across solid, sketch and
occurrence operations through a common abstract authored-operation
contract. Sketch copy operands retain the owner-local PatternSourceIR
address; SketchIR resolves that address to the exact earlier object.
Do not invent a parallel history or turn a sketch address into a
body handle. A component exposes its ordered occurrence operations
from its existing objects, not a second stored collection. Unknown
occurrence operations may be represented in neutral source inspection,
but must be rejected during assembly planning before engine effects.
The bounded Mitcad plan still rejects non-solid roots. The exact
public APIs, authored data fields, model serialization, role-accounting
and material restrictions remain unchanged.

Exit evidence: compare existing linked copy, fresh instance, placement,
pattern and joint regressions, nested ownership and serialization;
test operation participants and exact local indices, a synthetic
neutral operation with explicit planner refusal, and existing chronology
failures. No new public modeling operation is included.

### Candidate source checkpoint

Full read-only qualification 50123163344 at c4b8bb59 passed:
2,608 unit, 508 source integration, 539 tooling, seven architecture
and 972 primary CAD cases. The new sketch operation abstraction
therefore has exact-head evidence at that revision.

The next candidate replaces the concrete PrimitiveIR union with the
existing PrimitiveGeometryIR contract and delegates attachment
orientation to BoxIR, CylinderIR and SphereIR. The generic default
retains the unsupported-attachment diagnostic code but uses
family-neutral message text. No unregistered primitive is translated
by SolidCraft. The five new tests cover synthetic neutral placement,
three unsupported engine contexts and unsupported attachment.

The occurrence correction uses a shared AuthoredOperationIR abstract
participant contract and existing OperandCollection across solid,
sketch and occurrence operations. OccurrenceOperationIR owns
owner-relative validation and serialization; the same original
OccurrenceIR, OccurrencePatternIR, PlacementIR and JointIR fields
remain. ComponentIR.operations is derived from its existing objects.
The chronology state remains transient and recursive owner identity
and material role accounting are unchanged. The new four tests cover
ordered actions, joint endpoints, cross-domain operands and explicit
planner refusal of an unsupported neutral action. Assembly planning
still has concrete command scheduling semantics; this is not closure
of the backend planning or reference-ownership findings.

Local Git access was checked again and failed because github.com
could not be resolved. Ruff and mypy are not installed locally.
The new source is pending CI qualification.

Run 50126626170 at a580315b passed 2,617 unit cases, 508 source
integration cases, all seven architecture checks, lint and API contract.
One formatting error, one inferred fixed-length tuple typing error and
two tooling failures prevented the complete gate. The tooling failures
were caused by new IR tests importing a backend planner, contrary to
existing test owner rules; their backend assertions move to the existing
backend test modules and all source-only assertions remain covered.
The typed tuple annotation permits variable participant cardinality.
No test assertion or qualification gate was weakened. This was an
avoidable verification cycle; local Git, Ruff and mypy were unavailable.

## Cross-domain operation collection completion

The current ShapeIR.operations returns OperationCollection, whereas
SketchIR.operations and ComponentIR.operations return raw tuples. This
still leaves the agreed common operation-object collection incomplete.
Use one generic, read-only OperationCollection contract with original
ordered operation objects, length, iteration, indexing and exact
identity lookup. Retain the existing receiver walk in the specialized
solid collection; sketch and component collections are derived from
their existing ordered owner data. They do not store another history
or copy operations. Sketch source resolution uses the common exact
identity lookup while retaining its existing owner-local diagnostic.
Solid material lineage, material role accounting and legacy offsets
remain specialized and unchanged.

Independent planar expressions also participate in the common
AuthoredOperationIR contract: ProfileIR is the neutral planar intent,
with no operands for primitive creation and exact source/receiver/tool
roles for Boolean2DIR and ProfileMoveIR. Do not mix independent planar
expressions into a sketch's copy-operation chronology. Projection,
solver constraint and sketch entity membership/position semantics
require their own review; this correction does not change them.

Verify all three collections with the same iteration and exact identity
lookup, equal-but-distinct operation rejection, original solid receiver
boundaries and sketch local source addresses. Verify planar operands
without changing serialized profile expressions or their lowering.

The candidate now also has a generic OperationCollection abstract view
with iteration, indexing and exact unique identity lookup.
ShapeOperationCollection retains the original solid history traversal;
OrderedOperationCollection reads the existing sketch or occurrence
entries. The cross-domain test checks all three collections, including
equal-but-distinct operations. ProfileIR now implements the shared
authored operand contract; its Boolean and Move expressions expose
their original participants. No serialized data fields or existing
material/solver semantics have changed. This candidate has not yet
been qualified.

## R6.d — sketch entity membership and local placement

At 3c11dfbc SketchEntityIR still enumerates nine concrete profile
classes. Sketch authoring, immutable sketch validation and extrusion
flattening rely on that same union. All nine classes already have the
same authored XY position, immutable dataclass reconstruction and
ProfileIR inspection contract. Boolean2DIR and ProfileMoveIR are
independent material expressions rather than sketch-local entities;
OpenChainIR retains its separate path semantics.

Replace the concrete union with a SketchEntityIR abstract subtype of
ProfileIR. It owns the position contract and immutable translated
entity construction. Keep existing concrete dataclass fields,
constructor argument order, validation, serialization and units. The
Sketch owner retains active-scope validation and updates the exact
local entity slot; the extrusion adapter uses the same translated
entity method when flattening an independent ProfileMoveIR. A new
neutral entity subtype must not require changes in SketchIR; engine
command support still requires an explicitly registered translator.
The existing import path in ir.sketch re-exports the same entity
contract. No profile Boolean or open chain is admitted as a closed
entity and no solver or new CAD feature is enabled.

Witnesses: neutral extension with an independent entity, symbolic
translation without mutating its original owner, unchanged constructor
and payload examples, rejection of independent material expressions
inside a sketch, and explicit refusal of an unregistered entity at the
backend boundary. Keep all existing tests and test-owner separation.

The previous exact candidate b3473614 passed complete read-only
qualification 50127189141: 2,617 unit, 508 source integration,
539 tooling, 7 architecture and 972 primary CAD cases. The
prepared generic collection commit 3c11dfbc was then fast-forwarded
to the Draft PR branch and started run 50144850100. Its independent
build, documentation, verification and pages jobs passed; full
read-only qualification was still active at this checkpoint.

Sketch entity candidate 28897b33 replaces the closed nine-family
type union, shares immutable translation and adds five test cases
across the existing IR and backend owners. Its qualification is
still outstanding. No public constructor or geometry support was
added. The existing dataclass position fields and their argument
order are retained.

## R6 — associative datum responsibility

At the inspected shape.py revision, the private
_rigid_datum_operation, _has_extrusion_datum and _extrusion_datum
functions classify Move, Rename, Rotate, Boolean, Box, Loft and
Extrude. The same central resolver owns extrusion plane selection,
loft support, union extrema and rotation mathematics. This forces
a new producer or rigid transformation to change the central owner
even when it already owns its geometry and inputs.

Extend the existing solid OperationIR with a narrow authored
associative datum query and resolution contract. Absence of support
is explicit; ShapeIR retains the existing legacy reference diagnostic.
Eligibility to initiate an associative datum is distinct from being
a participant: Box contributes its analytic support to a join but
does not by itself initiate the extrusion datum path. Extrude and
Loft retain their existing eligibility even if a particular request
cannot resolve. Preserve the existing restrictions on finite extent,
standard plane and associative sketch support, cardinal directions,
matching join normals and literal angular transforms.

The three existing rigid transformations share a source-operation
subtype for authored datum propagation: Move transforms the point,
Rotate transforms point and basis about the source's authored origin,
Rename retains them. The generic wrapper adds the owning shape's
local position once. BooleanIR owns joined support resolution;
ExtrudeIR and LoftIR own their respective geometry. SketchIR owns
its existing associative plane origin and basis selection. Reference
continues to expose the existing extrusion_datum API without
maintaining a concrete producer list. No new public reference type,
engine feature, scale/split reference eligibility or topology
inference is included.

Verify a synthetic operation with no central case through direct
reference, Move, Rename and Rotate; preserve primitive and composite
datum tests, negative source/normal/angle cases and full CAD
qualification. A new authored datum contract does not grant an
unregistered geometry a backend translation.

Run 50146488796 at 5194ac17 passed lint, formatting, seven
architecture tests, 2,623 unit, 508 source integration and 539
tooling cases. It failed mypy because the abstract property position
was not a dataclass field in the static Self type passed to replace.
This was a preventable verification cycle, not a geometry failure.
Retain one symbolic translation implementation and make immutable
reconstruction an abstract with_position method. Each existing
concrete dataclass uses its own typed replace; no unchecked cast,
dynamic keyword workaround or ignore is used. Concrete position
fields and constructor order are retained. The neutral extension
witness implements the same reconstruction contract. Full
qualification remains required.

The prepared associative datum correction removes the central
_rigid_datum_operation, _has_extrusion_datum, _extrusion_datum and
_primitive_cardinal_datum module helpers. ShapeIR now delegates
associative support to OperationIR and owns the common primitive
support calculation. BoxIR, ExtrudeIR, LoftIR and BooleanIR provide
their existing qualified support; RigidDatumOperationIR shares source
propagation for the existing Move, Rename and Rotate objects.
SketchIR resolves its existing allowed source plane. Two new source
tests cover a synthetic neutral producer, exact rigid history, owner
placement and join participation versus initiation. They do not claim
backend support for the synthetic producer.

This prepared revision is based on the typed sketch reconstruction
correction 1c4e4ada. It is not yet qualified. The previous candidate
3c11dfbc passed full run 50144850100 (2,618 unit, 508 source
integration, 539 tooling, 7 architecture, 972 primary CAD cases).

## R6 — native section-feature planning and execution

The inspected SolidCraft planner repeats the same direct material
application preflight for RevolveIR and LoftIR in booleans.py;
sketch_features.py and ShapeTranslator separately classify those
types for standalone creation. PlannedCommand stores two distinct
optional fields, and SolidExecutor separately creates one or two
single-profile sketches, binds their observed identities and
classifies the same families for feature result recording.
Projection preflight repeats the dependency enumeration.

Use the existing RevolvePlan and LoftPlan as concrete implementations
of one adapter section-feature plan contract: original ordered sketch
dependencies, explicit optional named-source index, construction of the
actual command and binding of observed section identities. Store one
section_feature value in PlannedCommand. Retain the existing typed
revolution/loft inspection properties because source tests consume
them; they are derived views, not duplicate state.

Use one explicit type-to-translator registration for standalone and
direct material application, analogous to the existing primitive
translator registration. Keep exact unshifted, unnamed join/cut,
copy-dependency and diagnostic boundaries. The common executor
realizes the plan's ordered single-profile sketches and delegates
native command binding to the actual plan object. Keep Revolve's
named-source behavior and Loft's lack of a named source. Preserve
feature identity recording, expected name, command fields, material
receiver and post-feature Move exactly.

ExtrudePlan retains its qualified complex profile selection, text,
face, projection and reference extent processing. Do not invent
a new neutral feature hierarchy or claim that a future sweep path
is a closed section. S186 will use the shared participant and
adapter boundaries where its measured dependency semantics permit.
This slice is limited to duplicated existing Revolve/Loft planning
and execution. Unknown producer mappings remain refused. Verify
existing standalone/applied and named-edge native cases, explicit
unsupported operation preflight and ordered section binding. No
new CAD feature or public API is included.

The prepared section-feature correction replaces the duplicated
Revolve/Loft standalone and direct application branches with one
explicit registered planner. PlannedCommand has one section_feature
field and retains typed inspection views for existing consumers.
SolidExecutor binds ordered closed sections and records feature
identity using the original plan object. Two additional adapter
unit cases exercise standalone placement, direct application,
dependency order, command mismatch and invalid direct intersection.
The concrete native command payloads and qualified restrictions are
preserved by design; complete qualification remains outstanding.

This source candidate is a descendant of the still-unqualified
associative datum correction. Do not promote or supersede an active
earlier qualification solely because the later implementation exists.

## R6 — one authored occurrence pose fold

The relative-datum resolver in ir/assembly_placement._owner_poses and
backend/core/assembly._collect_plan both independently initialize
definitions, snapshot linked-copy poses, reset fresh instances and
apply ordered placements. This duplicates authored geometry policy
in backend planning.

Keep Pose as the immutable transform value. Add one transient owner
pose state in the existing pose module; it consumes exact owner
entries in chronology, initializes definitions and delegates each
occurrence operation's pose effect to the original action object.
Copy inheritance and placement updates belong to OccurrenceIR and
PlacementIR, respectively. Pattern and Joint do not change authored
pre-joint poses. The state is derived, never serialized or stored
as another operation graph. Relative placement and assembly planning
must both use it. Keep native scheduling, synthetic placement
suppression, explicit action order, unsupported-operation refusal
and joint world-pose composition in the backend planner.

The remaining relative datum dispatch must recognize the existing
RigidDatumOperationIR abstraction, not three concrete transforms.
Keep the separate existing primitive-versus-associative support
diagnostics and symbolic translations. Do not enable symbolic
angular placement, new joints or pattern placements.

Verify copy-time versus final pose, fresh instances, identity
rather than equality, parameter identity and nested owner
composition. Preserve invalid source diagnostics and all previous
assembly execution tests. This is a behavior-preserving correction,
not closure of all occurrence, solver or backend responsibilities.

The formatted associative datum revision 94d3657a passed complete
run 50150199331 (2,625 unit, 508 source integration, 539 tooling,
7 architecture, 972 CAD). The prepared section-feature revision
6b2ee71f is now the Draft PR head and undergoing its own gate.

The prepared owner-pose correction uses OwnerPoses in both relative
placement and backend assembly scheduling, with the original
OccurrenceIR and PlacementIR owning pose updates. State keeps exact
object references alongside immutable pose values to prevent reuse of
identity keys. Four new test cases cover copy-time snapshots,
symbolic identity, equal-but-foreign objects and backend agreement.
Existing nested assembly and joint tests remain unchanged. The
prepared revision requires complete CI verification. No new public
placement API is exposed.

Local Git access was checked again and is blocked by DNS. Ruff and
mypy are unavailable in the local environment.

## R6 — typed driving dimension responsibility

SketchDimensionsIR currently validates a concrete union and branches
on coordinate, length, angle and size kinds. The actual dimension
objects own scalar validation but not owner-local target validation
or conflict semantics. The same source-to-curve-member resolution is
duplicated in dimension and geometric-constraint validation.

Introduce the common abstract SketchDimensionIR contract in the
existing dimension module. Its original target is an authored operand;
each existing dimension family validates its target and conflict key
and declares its unit. The relationship collection remains responsible
for ordered membership, seed checks and duplicate keys, not individual
dimension kinds. Extract one exact curve-member resolution in the
existing reference module; geometric constraints use it too. Preserve
all current scalar unit metadata, wire fields, constructor signatures,
error messages, seed restrictions and constraint behavior.

Backend bindings explicitly admit the existing length, angle and
coordinate types and reject unregistered neutral dimensions. Keep
command-specific native kind mapping and observed verification in
SolidCraft, not in IR. Verify original target identity, conflict keys
and symbolic unit roles; a synthetic neutral dimension demonstrates
generic owner validation and explicit unsupported backend binding.
No public constraint API, solver semantics or new dimension kind is
enabled.

The prepared driving dimension correction implements the abstract
SketchDimensionIR in the existing module, preserving concrete
dataclass fields and their unit metadata. Target identity, actual
curve-member selection, validation and conflict categories are
delegated to the original typed dimension objects. Geometric
constraints share exact curve-member resolution, but retain their
existing validation rules. The native binder refuses unknown
dimension types. Three new source/adapter tests check actual
operands, generic conflict validation and unsupported binding.
Full verification is outstanding. No public solver feature or new
supported dimension has been added.

Run 50239093652 at 33d4a865 passed 2,634 unit, 508 source
integration, 539 tooling and seven architecture tests. Ruff formatting
passed; an unsorted import in assembly_placement.py blocked the full
qualification and SolidCraft runtime evidence. The import order is now
corrected without changing behavior or tests. This was an avoidable
verification cycle; full exact-head qualification is still required.

## R6 — related sketch seed ownership

The remaining _seed function in sketch_dimensions.py classifies Circle,
Contour and OpenChain, reads their fields, and repeats arc through-point
extraction. The relationship owner should validate the numeric seed
contract rather than reconstruct each geometry's authored coordinates.
The existing closed entity contract is the appropriate extension point.
OpenChain retains its distinct open-path contract.

Move seed value enumeration and geometry-specific eligibility to the
existing objects. The default closed entity refuses unsupported solver
seeds; Circle, Contour and OpenChain retain the existing coordinate,
corner-fillet and tangent-arc restrictions. Share the existing segment
coordinate extraction between closed and open paths via the LineSegment
and ArcThroughSegment objects. Keep rejection of symbolic seed values
at the relationship owner. Do not treat these changes as new solver
support or enable any new public constraint API.

SketchProjectionIR exposes its original source and local reference as
operands using the existing AuthoredOperationIR contract. Its supported
curve check reuses exact curve-member resolution, while preserving the
direct extrusion, standard plane and unrounded contour restrictions.
Projection dependencies are not added to the sketch copy-operation
chronology. SolidCraft binding and observed projection verification
remain unchanged.

Witnesses: compare the original seed value identities of circle and
arc paths, reject unsupported or symbolic seeds, and verify exact
projection source/curve identity and unchanged serialized intent.
The existing solver and projection integration gates remain required.
The section-feature revision 6b2ee71f passed complete run 50236002792:
2,627 unit, 508 source integration, 539 tooling, 7 architecture,
972 SolidCraft cases. The occurrence pose and dimension corrections
at 33d4a865 now run in qualification 50239093652.

The prepared source change implements the existing seed-value contract
on Circle, Contour and OpenChain, and delegates segment contributions
to the original segment objects. The numeric seed guard remains in
SketchDimensionsIR. Projection operands and exact curve resolution
are shared. Three added source tests cover seed identity, unsupported
seed refusal and original projection identity/payload. This descendant
requires its own full qualification. No new public modeling behavior
or solver capability is introduced.

## R6 — common primitive relative placement contract

AttachmentIR and AlignmentIR already expose the same center frame,
authored origin, orientation, effective primitive and reference
participants. They duplicate their operand and lineage construction,
while ShapeIR, Reference and the literal Move policy repeatedly
enumerate those two concrete types.

Use a shared abstract PrimitivePlacementIR derived from the existing
AuthoredOriginIR. It owns the two exact reference participants and
boundary lineage; each operation retains its existing relation and
geometry calculation. ShapeIR consumes the common frame and effective
primitive contract, and Reference retains the original child primitive
when resolving a cardinal datum. Do not confuse that local primitive
with its world-oriented effective geometry. Preserve all absolute
placement, reattachment refusal, literal/symbolic boundaries and
serialized fields. The SolidCraft adapter retains explicit supported
Attachment/Alignment mappings, including observed support; this
change does not grant another placement subtype an engine mapping.

Verify both existing operation families with the same exact operands,
lineage boundaries, origin, center, cardinal frame and later Move.
Keep the existing rotated cylinder, Cartesian box, sphere, parallel
alignment and negative cases. No public modeling behavior is added.

The prepared primitive-placement correction introduces one common
PrimitivePlacementIR contract within the existing shape module.
Attachment and Alignment share exact participant and boundary
lineage construction. Their concrete frame calculations are
unchanged. Neutral ShapeIR, Reference and literal Move handling
use the shared contract; the SolidCraft supported-operation
mapping remains unchanged. Two source test cases cover original
participants, serialized payload, exact frames and subsequent Move.
Full exact-head qualification remains outstanding.


## R6 — legacy pattern history ownership

At the inspected candidate d713b49c, legacy_pattern_history in
ir/operations/history.py imports HoleIR and BooleanIR at runtime and
classifies both operation families. It combines traversal, eligibility
and the legacy cut-before-join ordering. The generic operation history
therefore depends on concrete producers even though their authored
relationships are already explicit.

Keep the existing receiver walk and its two ordered index groups.
Each operation declares its legacy pattern role: stop the legacy
walk, continue without contributing an index, contribute a cut, or
contribute a direct revolve join. OperationIR defaults to stop.
BooleanIR owns its existing cut, direct revolve join and skip decisions;
HoleIR contributes a cut. All other producers retain their existing
stop boundary, even if they are eligible via the newer exact operation
offset contract. A normal join or intersection remains transparent to
the legacy walk but contributes no index. The history owner only
assembles the two groups; no concrete runtime import is needed.
Do not broaden any feature eligibility, change wire fields, add a
public selector, or claim new SolidCraft command support.

Verify the original exact cut and direct revolve join indices,
ordinary join and intersection transparency, hole ordering and
a nonlegacy cut stopping the walk. Preserve all independent geometry
and saved-edit tests. Remove the obsolete runtime dependency from
the existing static architecture import inventory.

The corrected occurrence/dimension head 3ae276d3 completed read-only
qualification 50239517202 successfully, including the independent
build, documentation, verification and pages jobs. Publication and
archive jobs were skipped as expected for Draft. The four prepared
descendant commits at d713b49c were advanced by a non-forced branch
update after verifying ancestry and the exact prior head. Draft
qualification 50241491755 is queued; do not supersede it solely for
this next implementation.

The implementation replaces the two concrete runtime imports and
family tests with LegacyPatternRole on the original operation.
BooleanIR and HoleIR retain the existing participation rules; the
history function retains the two groups and traversal order. Two
additional neutral tests exercise transparent Booleans, hole indices,
the default stop behavior and an explicitly participating synthetic
operation. The original revolve source-step regression is unchanged.
The static import inventory removes the obsolete hole dependency.

Full Draft run 50241491755 at d713b49c completed successfully.
This verifies the preceding seed, projection and primitive-placement
candidate, not the new legacy pattern correction. The latter requires
its own exact-head gate.


## R6 — result reference and operation-name ownership

At the inspected candidate cf146511, Face and Reference each
independently traverse the same restricted material history and
classify Scale, Split and JointCut. ShapeIR also uses a concrete
EdgeModifierIR test to admit operation_name and extract its receiver.
These are neutral result metadata decisions; they do not depend on
observed CAD topology.

Use the existing restricted_material history query once at the ShapeIR
owner for both reference constructors. Dispatch on the existing
RestrictedMaterial categories and preserve the original diagnostic
for scaled results, complete and retained partitions, and joint cuts.
The selector and name checks remain in their own reference classes.
This does not merge analytic frame resolution with observed face
binding; in particular, the existing direct versus inherited scale
frame restrictions remain unchanged.

OperationIR declares the exact eligible receiver for an operation
name, or no receiver by default. EdgeModifierIR returns its existing
source. ShapeIR retains name spelling, exact receiver-history
uniqueness and serialized metadata; the operation collection retains
its current named history policy. Keep feature names and operation
names distinct, and do not admit additional concrete operation
families or add a public selector.

Verify equal reference admission and exact error codes for ordinary
results, scaled and moved/rotated scaled results, complete and retained
partitions including moved output roles, and joint material sets.
Verify exact named receiver identity, duplicate rejection and a
synthetic neutral operation exposing the same contract. Existing
modifier and observed topology tests remain unchanged. No new
geometry or public capability is implied.

The prepared implementation delegates operation-name receiver
selection to the actual producer and consolidates the identical
Face/Reference restricted material checks on ShapeIR. Two neutral
regressions exercise the original restricted result cases and a
synthetic named operation. The existing public naming contract,
metadata fields and frame calculations remain unchanged. The
prepared descendant requires complete qualification.

Run 50249251934 at cf146511 passed lint, formatting, types, seven
architecture tests, 2,641 unit and 508 source integration cases.
The two new tests omitted their required Given/When/Then descriptions.
The test-layout gate and two dependent verification tooling tests
therefore failed; CAD execution was blocked and the dependent API
evidence check failed. This was an avoidable verification cycle.
The descriptions are corrected in all four new tests, including
the prepared reference and naming cases. No assertions, verification
criteria or qualification gates are weakened. The combined descendant
now requires a complete exact-head run.


## R6 — restricted result metadata

At candidate 4d63c330, ShapeIR.__post_init__ repeats the same
metadata field exclusions for partition and scaled results. Its
scaled branch additionally enumerates ScaleIR, BodyMoveIR and
BodyRotateIR, despite the existing restricted material history and
exact Lineage.receiver contract used by all three.

Keep one owner-level restricted metadata validation on ShapeIR.
Complete and retained partitions admit no result name; scaled
results must preserve the immediate authored receiver's name.
Both reject feature and operation names, material, appearance,
initial suppression and nonzero local position. Retain the
existing diagnostics and validate before normalizing the name or
position. Select the rule through RestrictedMaterial and the
original operation lineage; do not introduce a second metadata
object, duplicate receiver state or a new operation family list.
An operation declaring a scaled result without a receiver is
inconsistent with that material contract and must be refused.
Joint result metadata and all other ordinary result behavior
remain unchanged.

Verify named Scale, Move, Rotate and selected Split roles through
direct neutral construction. Reject each prohibited field with
the correct diagnostic and confirm an otherwise unknown
same-receiver transformation declaring the existing MOVE
relationship receives the same restriction. Preserve the existing
frontend and adapter boundaries and serialized intent.

The prepared implementation removes the repeated result metadata
field exclusions and the concrete Scale/Move/Rotate family test.
The single ShapeIR validation uses the declared material restriction
and the exact receiver in Lineage. One additional regression checks
all six excluded fields, names, complete and retained Split results,
transforms, and a synthetic same-receiver Move. Existing name
normalization, serialized fields and diagnostics are unchanged.
The new code is not qualified yet.

Run 50249901356 at 4d63c330 passed lint, formatting, types, 2,643
unit, 508 source integration and 539 tooling cases. Six of seven
architecture tests passed; the new private ShapeIR helper preceded
public methods, violating the established source organization rule.
The backend was blocked and the dependent API evidence gate failed.
This was a second avoidable verification cycle. Move both private
ShapeIR helpers after the last public definition, preserving their
bodies and all tests. The existing architecture check is unchanged.
The source definition order and five new Given/When/Then descriptions
were checked directly before preparing this descendant. Complete
qualification is still outstanding.


## R6 — shared sketch relationship curve classification

The driving size and angle dimension objects already own their
target rules, but both still identify concrete curve classes.
SketchGeometricConstraintIR separately repeats the same distinction
between a straight segment, circle and three-point arc. All three
resolve the original curve through resolve_sketch_curve.

Give the existing closed entity and segment objects one common
solver_curve_kind query. The closed entity default is unsupported;
the original line, circle and three-point arc declare their respective
kinds. Tangent arcs remain unsupported in this relationship scope.
The existing dimension and geometric constraint objects retain their
own operand compatibility, conflict categories, arity and shared-joint
rules. Do not equate every curved profile with a supported circular
relationship or broaden projection eligibility, seed admission or
SolidCraft binding. Shape and Component operations have no sketch-local
curve operands; this query does not belong on their operation contract.

Verify the independent size, angle, alignment and point-on-curve
compatibility matrix on the exact authored line, circle, three-point
arc, ellipse and tangent arc. Preserve their original relative
addresses, existing diagnostics, serialization and runtime tests.
This is a neutral ownership correction inside the approved R6 scope,
not a new public sketch constraint API.

The prepared implementation removes the three concrete curve-family
decisions from sketch_dimensions.py. Original closed entities and
segments provide the common classification; dimension and constraint
objects retain their compatibility rules. The regression checks five
original curve types against seven existing relationship kinds without
invoking a solver. No existing tests or wire fields are modified.
The candidate requires exact-head qualification.

Full Draft run 50250540909 at 609c39e5 passed 2,644 unit,
508 source integration, 539 tooling, seven architecture and 972
SolidCraft cases, including all five preceding new regressions.
Lint, formatting, types, test descriptions and API evidence passed.
The preceding two failed gates are resolved at this exact revision.
The new sketch relationship correction is not covered by that run.


## R6 — adapter receiver history reuse

The shell-relative face source, moved cylinder pattern tool, convex
Split source, stable Split source and stable Scale source each
implement their own receiver traversal. These repeat the neutral
identity and boundary walk already owned by ShapeOperationCollection.
The stable Split and Scale paths also repeat the same material
metadata exclusions.

Reuse the existing newest-first snapshots iterator for all five
queries, including the original creation and boundary snapshot.
Keep the adapter's operation-specific continuation and producer
eligibility checks: shell rotation and applied pattern restrictions,
the exclusive unannotated moved-cylinder chain, the Box-only selected
Split roles, the bounded complete Split profiles and the stable
analytic Scale families. Share the stable source selection and
metadata checks between Split and Scale in the existing translator;
the allowed transforms remain explicit adapter inputs. Do not
change command planning, selected result keys, source annotations
permitted by each policy, or observed topology checks. No new
neutral operation API or producer registration is necessary.

Verify exact shell identity across a same-receiver join and Move,
refusal of a shell confined to a tool or independent copy, exact
moved-cylinder snapshot order, and Scale/Split lowering from the same
symbolically moved stock with unchanged rejection of source
annotations. Existing saved-edit and CAD verification is required.
This is a receiver-walk reuse correction, not proof of broader
SolidCraft topology or material support.

The prepared implementation replaces five adapter-specific receiver
loops with the shared snapshots iterator. Stable Scale and Split
use one source-root validation with their original supported
transform sets and metadata exclusions. The shell-specific and
cylinder-specific eligibility and the Box-only selected Split rule
are unchanged. Three regressions check exact receiver/tool and
equal-object separation, moved-cylinder identity, and shared
Scale/Split source acceptance and metadata rejection. The candidate
requires its own full qualification.

Full Draft run 50252396360 at afd51005 passed 2,645 unit,
508 source integration, 539 tooling, seven architecture and 972
SolidCraft cases. Lint, formatting, types, test descriptions and
API evidence passed. This includes the new sketch relationship
compatibility matrix. The subsequent adapter receiver-history
correction requires its own full qualification. The architecture
review tables and relationship diagram now distinguish implemented
ownership from remaining observed solver and topology boundaries.

## Maintainer correction — remove replaced history paths (2026-12-18)

The maintainer explicitly rejects keeping the old pattern-history path
beside the common operation model. The previous R6 legacy-role change
moved an obsolete decision into OperationIR instead of eliminating it.
It is not a completed architecture correction, despite passing tests.
This supersedes the earlier requirement to retain source_step and its
filtered index order. Remove the obsolete path within S185 before Ready;
do not add a compatibility adapter, deprecated alias or new legacy role.

Concrete current source at a3f3b4b:
Shape._pattern_source still prefers a filtered pattern_history index
and only falls back to operation_offsets. Feature._reference also
consults that filtered history. BodyPatternIR resolves feature,
source_step, operation_ref and operation_refs separately. The adapter
then applies different eligibility and feature-span checks depending
on whether the source was encoded as operation_ref. Merely renaming
source_step would either reject previously working cut patterns or
silently admit unverified combinations.

Use the existing exact receiver OperationCollection and its offset
resolution as the sole source identity. The public applied-object and
Feature handle forms should resolve the same exact authored operation;
a label is metadata, not an alternative history. Normalize them before
planning, keeping existing owner checks and feature-name/suppression
behavior. Remove source_step, LegacyPatternRole, legacy_pattern_history,
ShapeIR.cut_history and ShapeIR.pattern_history and all overrides and
callers. Replace encoding-dependent backend branching with actual
selected operation/receiver and command-span eligibility. Keep the
existing supported cut, hole, composed-cut, full-revolve join, modifier,
repeat and detached-tool cases and explicit unsupported combinations;
do not expand CAD capabilities as a side effect. Mirror and Pattern
must consult the same exact operation identity model.

Migrate current tests, examples, IR fixtures and applicable consumer
models to exact references. Preserve independent geometry, command,
identity, save/reopen, edit and refusal assertions. Historical accepted
snapshots and reports are immutable; no rewriting accepted history.
Inspect the actual diff against DEV and report removed product paths,
remaining justified exceptions and any product size growth. No new
legacy route or numerical code-size target. Full exact-head
qualification and explicit removal evidence are required before Ready.
The same removal-first rule applies to other replaced R6 paths:
consolidation alone is insufficient if superseded code still executes.

Full Draft run 50253661576 at a3f3b4b passed 2,648 unit,
508 source integration, 539 tooling, seven architecture and 972
SolidCraft cases. This verifies the adapter receiver-walk reuse;
it does not satisfy the newly clarified removal requirement.

### Removal implementation

The product correction 69b4511a deletes the legacy role enum,
operation overrides, filtered history function, cut_history and
pattern_history methods, and both source_step and operation_ref
fields. BodyPatternIR now stores the same operation_refs tuple as
FeatureMirrorIR for single and grouped selection. The former pattern
feature-name field is removed; a completed Feature resolves its
exact original snapshot through the existing operation-offset path.
The source snapshot retains its name and suppression metadata.

The actual selected operations and their planned command spans
determine SolidCraft eligibility. The separate direct-pattern demand
set is deleted. Named composite cuts retain their existing Combine
command regardless of how selected; unnamed composed cuts retain
the existing multi-command rule. This deliberately eliminates the
old disagreement where choosing the same named composite via its
applied operand was refused. The existing singular cut/revolve
replay bounds, immediate modifiers, detached Draft joins and
grouped source restrictions remain adapter checks, not an
alternative identity model.

Compared with the preceding candidate, the product correction
changes 12 files, adding 85 and deleting 204 lines before the
subsequent whitespace cleanup (net reduction 119 lines).
The current tests and eight example IR fixtures are migrated to
the new tuple. The existing negative geometry and command-span
checks are retained; tests of removed index ordering are replaced
with exact chronological identity assertions, and the same named
and direct source now serializes identically. A static regression
checks the entire active product tree for retired identifiers.
Historical records and accepted snapshots remain unchanged.

This is source-level removal evidence, not completed qualification.
Full exact-head testing and downstream consumer verification remain
outstanding. The public Pattern method signatures are unchanged;
direct neutral IR consumers must use operation_refs=(offset,) or a
tuple of several offsets. No compatibility alias is provided.

### Removal verification correction

Draft run 50278113021 at 22896488 passed lint, types, all eight
architecture tests (including the retired product path check), test
contracts, 508 source integration cases and API examples. Formatting
failed on three files; 17 unit cases failed because four test modules
still used removed selectors or history methods. CAD verification was
blocked and dependent API evidence failed. This was an avoidable
migration/preflight failure, not a reason to restore compatibility.

The correction migrates those four unit modules and the corresponding
SolidCraft drafted-tool replay fixture, applies the three formatter
diffs, and extends the retired-path check to active tests. Existing
geometry, exact command and unsupported-case assertions are preserved;
the redundant joint history assertion is replaced by the already
present receiver-history assertion. The next exact-head full run must
verify the complete change.

Run 50278722891 at 187c7668 passed formatting, lint, types, all
2,648 unit cases and 508 source integration cases. The extended
retired-path regression identified another unmigrated SolidCraft
fixture in test_adapter_linear_extent.py before CAD execution;
the dependent API evidence again remained unavailable. An
exact-revision inspection of the related adapter tests also found
the rectangular distances and symbolic cylinder repeat fixtures.
All three are migrated without changing geometric assertions.
The existing guard now reports every remaining source location in
one result instead of stopping at the first file. This is a second
avoidable migration cycle and is retained in the change record.


### Remove remaining name-dependent span mode

The common Pattern/Mirror command-span resolver in translators/plan.py
still accepts a named flag. It changes only the diagnostic text for a
missing, overlapping or unrelated span; it does not change planning.
Pattern computes that flag from metadata, Mirror does not. This is
unnecessary now that both select the same authored operation objects.
Remove the flag and use the exact applied-operation diagnostic in all
cases. Keep the error code, phase, ancestry, uniqueness and empty-span
checks. Verify a missing span on both an unnamed and a named cut,
plus a valid exact span and unrelated or overlapping spans. This does
not change named Combine realization or configuration metadata.
No additional history or planning abstraction is needed.

The prepared correction deletes the named argument, its caller
calculation and its diagnostic branch. Eight source test cases check
the same planned ancestry, missing-span, overlap and unrelated-span
decisions with and without a feature label. The generic error message
now refers to the planned operation history. No geometry path or
command eligibility is changed. Full verification remains required.


### Remove individual offset resolution paths

The unified Pattern/Mirror selector uses operation_offsets and
resolve_operation_refs, but these still call history_offset or
at_history_offset separately for each selected operation. The
individual helpers have no remaining product consumer outside those
two collection queries. Multiple sources repeat the same receiver
walk. The new ShapeOperationCollection already owns that traversal.

Put both collection queries on the existing ShapeOperationCollection,
with one original snapshot sequence per request. Preserve exact
identity, newest-first offsets excluding the creation snapshot,
oldest-first selected results, eligibility, empty/duplicate rejection
and model-definition diagnostics. Remove the four free offset
functions rather than retaining forwarding aliases. The existing
receiver_history and material-application functions remain consumers
of the same collection, not additional histories.

Pattern and Mirror authoring and neutral decoding must call these
same two owner methods. Migrate the singular and group tests to that
interface, retaining independent expected offsets, foreign-source
refusals and type checks. Add an exact walk-count regression for a
group containing a non-feature intervening transform; do not cache
new history state or alter public Pattern/Mirror signatures.

The prepared implementation removes all four free offset functions.
ShapeOperationCollection now performs encoding and decoding against
one original receiver traversal per request. Frontend Pattern and
Mirror and both IR classes use those methods directly. Existing
identity and invalid-source tests are migrated, with an additional
walk-count regression; the retired-path check includes the four
removed function names. Full verification remains outstanding.

### Completed removal verification

Full Draft run 50279405402 at b95a5e5d passed lint, format, types,
eight architecture, 2,648 unit, 508 source integration, 539 tooling,
972 SolidCraft cases and API evidence. The source-wide retired-path
test passed for the product and current tests. Thus the original
filtered history and alternate selector removal is verified at this
revision. The subsequent name-independent span diagnostic and
collection-owned single-walk offset implementation require a
separate full exact-head run. No permanent DEV acceptance or
downstream catalog build is claimed.

Run 50280947538 at 1891dfe8 passed lint, types, architecture,
unit and source integration. The formatter rejected one new test
line; dependent CAD and API evidence was blocked. The exact
formatter correction is applied without changing test assertions.


### Remove centralized ScalePivot geometry dispatch

The remaining _scale_pivot_relative helper in ir/shape.py enumerates
three transformation producers and four primitive families. It owns
both source traversal and geometry-specific calculations despite the
existing OperationIR/PrimitiveGeometryIR ownership model. The relative
length vector is not a rigid datum frame: symbolic rotations and
anisotropic scale require their existing point arithmetic.

Replace the helper with a producer-owned relative point query.
ShapeIR delegates to its exact producing operation with the authored
anchor. Move preserves the relative vector, Rotate transforms it and
Scale applies its factors. The centrally symmetric primitives (Box,
Cylinder, Sphere, Torus) share the same center calculation through a
semantic primitive base; Box alone resolves a material corner. The
default producer rejects unsupported geometry; Cone and other
operations retain their previous refusal. Do not introduce a second
history or change the SolidCraft vertex binding or scale eligibility.
Remove the old recursive dispatcher and unused concrete imports.

Verify the existing independent symbolic origin, parameter and CAD
replay evidence. Add neutral tests for the four anchored centers,
unsupported corner/producer cases, and an ordered Move/Rotate/Scale
chain retaining a material vertex. The public ScalePivot contract and
serialized fields remain unchanged.

The prepared implementation removes the centralized recursive dispatch.
The symmetric primitive class owns center selection and Box owns its
material vertex. Move, Rotate and Scale own the relative vector
calculation. Eleven additional neutral cases cover anchored centers,
unsupported producers and the ordered material point. Existing
serialization and backend qualification remain required.


### Remove the remaining primitive type alias

ShapeIR still exports PrimitiveIR as a compatibility alias for
PrimitiveGeometryIR. The active implementation has no second primitive
contract. Replace the remaining ShapeIR annotations and type checks
with their existing common base and remove the alias and export.
The SolidCraft adapter already imports PrimitiveGeometryIR directly.
Add the retired name to the existing source check and update the
current architecture description. Historical records stay intact.
Direct IR consumers must import PrimitiveGeometryIR from its defining
module; public model constructors and serialization remain unchanged.

The prepared descendant removes the PrimitiveIR alias, migrates all
remaining ShapeIR uses to PrimitiveGeometryIR and extends the retired
identifier check. The current architecture diagram shows the shared
centrally symmetric primitive base. The exact-head qualification of
these changes remains outstanding.

Run 50283653979 at e065ab69 passed 2,657 unit, 508 source
integration, 539 tooling and eight architecture cases. Three CAD
shards passed (712 cases); the remaining shard was cancelled when
92559c64 was published. This was an avoidable interruption of
qualification. Run 50285062826 at 92559c64 passed 2,668 unit,
508 source integration, 539 tooling and eight architecture cases,
with lint and types passing. One blank line removed with the
PrimitiveIR alias failed formatting, blocking CAD and dependent
API evidence. Restore the exact formatter spacing without changing
behavior. Do not advance the branch while the corrected full run
is active; prepare any further source work separately.


### Complete the existing sketch operand contract

SketchGeometricConstraintIR is the remaining sketch relationship
that exposes a field called operands instead of the common
AuthoredOperationIR.operands() query. Its ordered typed addresses
already represent the entire operation input. Rename that field to
references, retaining the positional constructor and serialized
"operands" key; derive the same immutable operand view as the
driving dimensions and projections, with one "reference" role per
original address. Update validation and the SolidCraft binder to use
the single typed tuple. No additional storage, fallback or
compatibility property. Do not invent a chronology for constraints
or put them in the sketch copy-operation sequence.

The length and angle driving dimension serializers also duplicate
the same dictionary construction. Keep that implementation once on
SketchDimensionIR; the coordinate dimension retains its explicit
axis field and existing wire layout. Preserve exact diagnostics,
units, identity, ordering, validation and observed solver binding.

Verify exact identity and role order on unary, paired and projected
constraints, including the common operand view and unchanged
serialized addresses. Reuse existing independent solver and saved
CAD evidence. The internal keyword operands= for direct constraint
construction is replaced by references=; there is no public sketch
constraint API expansion.

The prepared correction removes the separate constraint operand field
contract and the duplicate length and angle serializers. All three
relationship families use the existing common operand view. The
constraint retains a single typed reference tuple and the same wire
representation. Three neutral tests verify unary, paired and projected
operand identity and serialization. Full verification remains required.


### Remove repeated named profile planning

The mixed operation/profile selection in plan_named_member resolves
the same material contour once to validate the two names, then calls
plan_named_edges to resolve and translate that contour again. It also
reads the same operation-name history for each name. The existing
ContourBoundary is already the owner of the cap-boundary mapping.
Reuse that exact resolved boundary for the validated profile name
and read operation names once. Keep the existing collision, missing
name, unsupported Revolve profile-face and observed topology rules.
The selector still requests both profile caps. No additional cache,
planner or geometry-specific path is needed.

Extend the existing mixed operation/profile test for both operand
orders to witness one translation of the original extrusion and
unchanged independent cap and plan-index expectations.

The prepared implementation reuses the already resolved boundary and
operation-name collection. Both existing mixed-selector cases now
assert one translation of the original section and cap extents 0/15 mm.
The recursive planner re-entry is removed; no additional implementation
or compatibility route remains. Full qualification is still required.

Full Draft run 50285635461 at 71b55ba1 passed lint, format, types,
test contracts, eight architecture, 2,668 unit, 508 source
integration, 539 tooling and 972 SolidCraft cases, plus API evidence.
The collection-owned selectors, associated ScalePivot and primitive
alias removal are therefore verified at that revision. The prepared
constraint and named profile corrections require a separate full
run. No permanent DEV acceptance or catalog build is claimed.


### Remove duplicate observed edge-pair validation

select_operation_edges and select_provenance_edges in the SolidCraft
edges module independently validate every edge index and resolve its
adjacency against the same face inventory. Both use identical
diagnostics and ignore single-face seams; their actual selection
criteria differ. Retain the distinct selection policies and use one
iterator over validated two-face edge pairs, constructing the
observed face-name set once per call. Do not change selection order,
edge-index checks, name resolution, exactness requirements, or the
rule that malformed unrelated edges also invalidate the observation.

The ordinary and sheet selectors retain their distinct diagnostics and
sheet-specific edge record/name checks. Test both provenance consumers
on repeated or invalid indices, ambiguous and missing adjacency, and a
valid pair with a single-face seam. Preserve the existing generated
face, join, and saved-edit CAD evidence. No new topology representation
or public selector is introduced.

The prepared correction removes the identical validation loop from both
provenance selectors in favor of one iterator in the existing module.
Fourteen cases cover invalid observations after a valid match and the
single-face seam rule. The geometry-specific selection criteria remain
unchanged. Full exact-head verification is still required.


### Remove unused internal backend forwarding modules

The source-organization review in #809 requires explicit consumer
review before deleting compatibility modules. Five current modules
contain only forwarding imports and __all__: backend/execution.py,
backend/references.py, backend/mcp_session.py, backend/stub_connector.py
and backend/solidcraft/stub_connector.py. The recorded source maps
show no product consumers except the SolidCraft package facade's
StubConnector import. Default-branch code search identifies five
test modules using the old paths. The current R6 diff contains no
new product or test consumers. Code search of the catalog, reference
CI, remote and runtime repositories returns no cbpf.backend imports;
this is not proof of all external or nondefault-branch consumers.

Prepare deletion of these five redundant modules, migrating their
identified tests to the original backend.core owners. Retain the
existing public cbpf.backend contract exports and the SolidCraft
package-level StubConnector export, which imports the core object
directly. Do not change transport, execution or face-binding behavior,
or add new forwarding modules. Direct imports of the five obsolete
internal module paths must migrate; record this in CHANGELOG.
The current full candidate must pass the complete source and CAD gate,
including an active-source check for the retired module paths.
Downstream compatibility remains part of the existing catalog gate.

The prepared deletion removes all five forwarding files and migrates
the known product facade and test consumers to backend.core. The
static module boundary inventory is updated and a regression refuses
retired paths and imports in the active trees. The public SolidCraft
package export retains the same StubConnector class object. Exact-head
qualification and downstream verification remain outstanding.

Full Draft run 50287244268 at 0e05a28e passed lint, format, types,
eight architecture, 2,671 unit, 508 source integration, 539 tooling,
972 SolidCraft cases and API evidence. The sketch relationship and
mixed-profile planning corrections are verified. The backend forwarding
module removal and common provenance validation still require a
separate exact-head gate. The maintainer requested productive independent
work during qualification, including comparison with the latest SolidCraft
version; this must not interrupt the active run or silently change its
engine pin or approved API scope.

### Correct forwarding-removal qualification

Run 50288804936 on ff396f38 passed lint, format and types, but
architecture found the private edge iterator before public
functions and remaining old execution imports in three test modules.
The source integration collection also found a test explicitly
asserting the removed service aliases. Move the iterator after
public definitions, migrate the ledger imports, and retain the
identity assertions for the supported transport and SolidCraft
package exports. The new retired-path test replaces the obsolete
alias-identity assertions for the deleted modules. No geometry
assertions or test cases are dropped. Full qualification is still
required.


### Full backend cleanup verification

Full Draft run 50289581440 at 965f45de passed lint, format, types,
nine architecture, 2,685 unit, 508 source integration, 539 tooling,
972 SolidCraft cases, test contracts and API evidence. The five
forwarding-module deletions and shared observed edge-pair validation
are verified. Permanent acceptance and downstream catalog verification
remain open. The focused SolidCraft 0.67.1 source comparison is
recorded in docs/notes/research/solidcraft-0671-s185-delta.md; the
pinned qualification runtime remains 0.61.0.

### Remove redundant restricted-history lookups

ShapeIR.positioned and OccurrenceDatum validation currently each
query the same receiver history separately for Scale and Split.
The existing restricted_material query already returns exactly one
restriction or none. Use one query at each site and dispatch on
the existing enum; remove the now-unused has_scale_history helper.
The center_position and orientation_frame methods also check for
concrete Split/SplitSide geometry before calling split_history, which
already recognizes those exact original roles. Remove the redundant
concrete checks without altering their separate direct-Scale and
transformed-result frame behavior. Retain split_history where callers
need the actual partition/role object. Do not change material
continuation, anchor handling, public signatures, wire fields or
backend capability.

Verify direct complete and direct/moved retained/selected Split results and
direct/moved/rotated Scale results, including exact diagnostic codes
for absolute placement and occurrence datum, and independent ordinary
placement. Existing frame and saved-edit tests remain unchanged.

The correction removes the separate Scale-history helper and its two
call sites, the redundant concrete partition checks, and adds a counted
receiver-walk test covering both placement and occurrence datum refusal.
The static retired-path check also guards the deleted helper. Exact-head
qualification remains required.


### Complete restricted-history consumer migration

Draft run 50323168079 on a2567e524 failed before CAD execution.
The Mitcad preflight still imports the removed Scale history helper,
and the Scale composition test still asserts its old boolean view.
Type checking, the retired-symbol architecture test and test collection
identify these remaining consumers; API evidence consequently cannot
be established. The previous green run is not evidence for this head.

Use the existing restricted_material query in Mitcad preflight and
compare its result to RestrictedMaterial.SCALED. Retain the existing
direct Split refusal, supported Box/Hole/Fillet subset and diagnostic.
Migrate the composition assertions to the same enum-valued query,
checking the exact retained role and scaled classification independently
of restricted_origin. Do not restore the retired helper or relax
the architecture check. Re-run the complete candidate gate.


### Maintainer direction — freeze the experimental MitCAD scope

The maintainer clarified that MitCAD remains an initial adapter slice,
not an active feature-development target. Do not add product or neutral
IR support solely for MitCAD. Keep the existing Box, supported Fillet
and Hole translation and shared backend boundary working. Unsupported
models must fail before CAD mutation using the existing adapter
capability checks; do not enumerate newer unsupported feature families.

The current MitCAD plan explicitly recognizes Scale history, Split and
occurrence patterns only to reject them. Its existing single-Shape-root
and Box-based supported-chain checks already reject these inputs.
Remove the three redundant feature-specific guards and imports, and
retain the general BACKEND_UNSUPPORTED_OPERATION diagnostic. Update
the two tests that assert feature-specific message text to assert the
general diagnostic code and unchanged authored intent instead. Other
existing rejection and supported-slice tests remain. No new MitCAD
capability or change to the SolidCraft contract is authorized.


### Remove redundant material Move paths

ShapeIR.translated and BodyMoveIR.__post_init__ currently ask
_move_partition for a concrete Split object to select a separate
Move path. Both complete and retained partition classifications
are already exposed by restricted_material. Retained Split results
are composite geometry and their name is necessarily None under
ShapeIR's existing metadata validation. The separate construction
branch therefore produces the same BodyMoveIR as the ordinary
ordered Move path, including the zero-offset identity rule.
Use the existing material classification for the shared source
guard; remove the special construction path and rename the guard
to describe its validation-only responsibility.

Frontend Shape.move currently resolves the identical split history
twice when the original result is not a selected side. Resolve it
once. Keep selected-side activation atomic and keep the existing
ordinary versus exclusive material root ownership rules.
The owner audit separately rejects selected sides with exactly the
same admission condition as retained Split; collapse the duplicate
condition while retaining the existing role-specific diagnostic.
Exact producer/role registration and ownership accounting remain
unchanged.

Exercise retained and selected results on either side, with literal
and symbolic moves, zero-offset identity, unnamed result metadata,
exact original receiver and refusal of the complete partition.
Preserve existing frontend atomic ownership, backend binding and
saved model tests. This is removal of duplicate admission and
construction paths, not support for new material continuations.

The implemented correction removes 11 net production lines and
extends the existing neutral retained-side Move test from two to
eight cases. Draft 50326464148 at 44fa1bca passed lint, types, nine
architecture, 2,692 unit, 508 source integration and 539 tooling
tests. The single Ruff formatting mismatch blocked CAD execution
and observed API evidence; apply the exact reported format change
and requalify. Earlier MitCAD run 50325606596 was cancelled when
this candidate superseded it. S184 predecessor archive and permanent
qualification are verified; S185 remains Draft.

### Remove superseded section-plan inspection aliases

The previous section-feature change deliberately kept the derived
PlannedCommand.revolution and PlannedCommand.loft properties for
source tests. The removal-first review at 168a04d2 identifies those
as redundant inspection paths: product execution already consumes
section_feature, including the existing sketch_dependencies and
bind_sketches methods. The generic standalone/applied witness also
uses that contract. Remove both aliases and their concrete plan
imports. Migrate the original Revolve and Loft tests to the common
plan, verifying exact original sketch identities and retaining the
existing wire, material receiver and operation assertions. No
additional abstraction, behavior or public API change is needed.

This correction is prepared separately from the active qualification
of 168a04d2; do not interrupt that run merely to publish it.

## Test-first review checkpoint 47a49338

The following is the complete test-review decision record from Change
0454 at revision 47a49338, retained before summarizing its current
state in the active change. Earlier proposals may have been superseded.

### Test design and efficiency review — maintainer priority

Before more product changes, review the entire active test suite.
Incremental regression tests must be reconciled with the current
object model just as production code is. Test count is not an
acceptance target: a parameterized contract may exercise several
operation types while preserving separate failure identities.

The verified baseline (run 50328604425) contains 4,720 passing
cases, not 4,720 separate test functions. Its qualification took
503.4 seconds, of which the CAD phase used 422.4 seconds (84%).
The 2,692 unit cases took 12.5 seconds, source integration 3.7,
tooling 37.6 and architecture checks 1.7. Four CAD workers
reported 1,061 CLI launches. Case durations include fixture time.
The slowest case was Luxury Star Knob (147.58 seconds).
The source tree contains 389 product test modules (including
legacy, retired and extended) and 93 tooling test modules.
These inventory counts do not establish redundancy.

Review common contracts by behavior rather than by historical
feature or step: Shape/Sketch/Occurrence quantities, operations
and source identity, material roles, placement, and adapter
binding. Inspect current source assertions and verification IDs,
then choose the cheapest adequate layer. Preserve separate
evidence for distinct geometry, ownership, errors, persistence
and public-chain collaboration. A Cartesian parameter matrix is
justified only where both dimensions can change the outcome.
Do not reduce the count by hiding separate cases in a loop or
by moving primary coverage to Extended.

Initial reviewed changes (test-only):

| Existing test responsibility | Intended correction | Preserved evidence |
| --- | --- | --- |
| Public Scale and Split examples repeat the same model/execution/measurement JSON writer eight times. The existing conftest writer accepts only one body. | Change that writer to accept the measured body sequence and migrate its existing callers and all eight examples; no second writer or compatibility wrapper. | Existing test IDs, model/command/geometry assertions, measured body order, artifact names and session traces. |
| Retained-side Move test repeats identical complete-partition refusal for each sign and selection variant. | Separate the refusal from the eight positive cases; exercise it once for literal and once for symbolic offsets. | All eight exact retained-side identities and both direct/convenience refusal contracts. |
| Standard Star Knob builds an identical literal reference before and after the drill-tip round trip. | Reuse that already measured independent reference at the final identical input state; still perform the actual saved edit, volume restoration and reopen. | All saved states, cone-volume check, ring identities and separate Luxury control and literal rebuilds. |

The remaining review must map test responsibilities and actual
independent assertions to their verification obligations, identify
duplicates and expensive setup/replay, and record old-to-new
identities before deleting or consolidating tests. Compare source
size, case collection, verification relationships and comparable
CAD wall time against the baseline. Do not claim a complete review
or improved runtime from a few refactors. Existing acceptance
gates and historical snapshots remain unchanged.

### Consumer model separation and shared test responsibility

The maintainer directed test cleanup first and agreed that the
complete Star Knob is a catalog acceptance model, not a permanent
library regression. The current library test copies its source,
builds coordinate-picked controls for both finishes, rebuilds Luxury
at each size and repeats full-model saved edits. The complete model
also tests a known interrupted upper grip limitation unrelated to
the lower surviving circle contract. Its two cases took 158.43 s
of summed case time in the verified baseline.

The functional obligation remains unchanged. Keep the existing
stepped annulus cases for each semantic selector, rigid history,
applied hole pattern and saved geometry. Add one simple case using
a direct cylindrical cut, its circular pattern, and a patterned
rim modifier before selecting the original lower rings. This
exercises the material and modifier repeat history without copying
the knob or its crown. Check independent volume (three blind
cylindrical cuts and their rim chamfers), bounds, both surviving
lower ring identities and saved dimensional edits. In the existing
annulus cases also measure the outer bevel ring directly, not just
the total volume and unchanged inner ring.

The dedicated Hole-family replay and pattern tests already check
flat/pointed transitions, conical volume, target identity, and
restoration. The modifier pattern suite independently checks
grouped and separate fillet/chamfer repetition. Do not repeat
those full matrices here. Replace the product-specific VER and
TEST relationship with the existing named-ring VER and its
generic composition case; preserve old evidence in the recorded
verified revision, not in another executable library copy.

Catalog DEV already owns Standard analytical geometry and saved
edit checks, and independent Luxury nominal geometry checks.
Luxury saved edit acceptance remains open there; its existing
upper grip failure must not be interpreted as a successful edit.
Do not claim catalog migration to the S185 selectors until the
accepted dependency is available and the actual model is updated
and verified in that repository. No catalog source is changed by
this library-only correction.

### Correction of the test evidence migration

Run 50332475478 passed 2,694 unit, 508 source integration, 539
tooling and nine architecture tests, lint, formatting and types.
CAD qualification failed because the evidence writer's two Draft
callers still passed a single BodyMeasurement. The initial search
had returned an incomplete caller inventory. Read all 64 public
CAD test files, 43 adapter files, 48 legacy CAD files and the
11 extended/retired files at 0e34758a; only the two Draft calls
still need the sequence argument. Correct them without a
compatibility wrapper or altered assertions. The same run printed
two edge-group failures from another worker; the root diagnostic
must be examined separately and rechecked, not dismissed or fixed
by changing expected geometry. API evidence is incomplete because
qualification failed. The new exact head must pass.

### Common transaction test — next bounded cleanup

Both test_material_commit_is_shared_and_atomic and
test_profile_creation_reuses_atomic_material_commit in
tests/unit/frontend/test_material_authoring.py repeat the same
failure injection, root rollback, retry and exact result checks.
They have no explicit TEST marker. Consolidate their ten cases
into the first function, with one failure injection and retry.
Use the actual import site for each group (Shape authoring or
solid creation) and retain the original producer profile
identities, participant identities, result step and root
expectations. Only selected Split roles may complete their
intermediate registration before the injected failure. Move the
four old creation node IDs to the common function with unchanged
parameter labels. Do not remove the independently marked
joint-cut rollback test as a side effect: the present traceability
collector associates one literal VER/TEST declaration with the
entire function, and a joint-specific obligation must not be
claimed by unrelated cases.

The baseline occurrence replay has 30 cases (five directions,
two direction signs and three initial count/pitch states). Each
repeats ten saved edits and reopen checks. Review the initial
geometry and edit-transition obligations separately before
reducing that matrix. Its 35.58 s summed duration does not by
itself establish unnecessary coverage. In particular retain
directional transport, negative initial spacing and count-one
growth/shrink behavior. The Worktop and HUB75 witnesses contain
distinct grouped feature/linked-owner and retained-section
comparison obligations; do not delete them solely because their
names refer to consumer projects.

### Occurrence replay: separate editing from persistence checks

The existing VER-OCCURRENCE-PATTERN-REPLAY requires editable
quantities, exact poses, measured bodies, shared definition ownership,
unrelated roots and saved reopening. The 30 initial direction/count
cases and all ten edit transitions remain necessary to the existing
matrix. Repeating the save/open/measurement sequence after every
scalar edit is not necessary to prove those distinct behaviors.

Keep the initial save and independent reopened measurement in all
30 cases. Keep each of the ten edit commands and the complete
geometry, pose, owner and feature check immediately afterward.
Save and reopen again at negative pitch with expanded membership,
count one after the pitch restoration and height change, regrowth
from one after the source pose edit, and final restored offset.
These four states distinguish the persisted sign, retirement,
regeneration and combined edited state. Every edit is still
measured and the last edited model is still retained. This removes
six redundant save/open/measurement rounds per case (180 across
the matrix) without removing cases or changing expected positions.
The other assembly and retained member identity tests remain
unchanged. No fixture, production code, worker count or test
selection change is needed. Compare actual case and qualification
times after verification; do not claim a speedup from command
counts alone.

### Common primitive Boolean and example evidence tests

The legacy curved-primitive test repeats the same source, target,
volume and command assertions in its cut and contained join/intersect
functions. Use the existing contained Boolean test for all three
operations on Cone and Torus. Preserve the six cases and their
independent expected volumes and bounds; only the two unmarked cut
node IDs move to the common function. Assert one measured result
for all operations. No geometry or command support changes.

The two Revolve public examples and two legacy Cone/Torus examples
also serialize the standard four evidence files manually. Use the
existing sequence-aware writer with unchanged expected IR,
measurements, artifacts and TEST IDs. Keep bespoke failure records,
additional command evidence and the legacy generic shape example's
different verification schema intact. No second evidence writer or
new test infrastructure is required.

### Adapter test isolation

SolidCraft-specific tests must not import or call MitCAD. The
54-module backend unit review identified seven mixed-owner modules:
Scale, Scale composition, Split, Split retention, Split roles,
Joint Cut and Occurrence Pattern binding. Remove their incidental
MitCAD calls; retain all neutral and SolidCraft assertions.

Four standalone refusal tests have explicit existing VER/TEST
identities. Move those checks, unchanged in scope, to one MitCAD-only planner
module under the backend unit owner. The existing flat adapter test
also exercises Forge and public authoring; moving it into backend
unit ownership would violate the existing test import boundary. Do not add three
new Split-specific cases or a shared cross-adapter test framework.
The existing generic unsupported preflight test remains unchanged.
The Occurrence Pattern and Split retention verification methods
describe their actual SolidCraft planning responsibility, not an
additional MitCAD capability requirement. Historical evidence
remains at its original revision. The explicit legacy refusal
requirements are not silently retired in this correction.
