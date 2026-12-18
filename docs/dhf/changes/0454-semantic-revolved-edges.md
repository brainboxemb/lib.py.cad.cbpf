# Change 0454 — Semantic revolved edges (S185)

**Status:** Draft — functional implementation and current software
candidate verified; architecture impact review and acceptance open.

**Decision:** Extend the existing semantic edge selectors to full-turn
Revolve results, and correct the shared object model within the same
milestone. Functional scope selected on 16 December 2026; common
Shape and Operation design subsequently directed by the maintainer.
Updated 18 December 2026.

**References:** #968, #972, #947, #948, #1127, [PR #1128](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1128).
Accepted predecessor: S184, DEV `f902da01`, archive `eda3921b`.
PR comparison base: `ca889fd3`. Latest fully verified software and tests:
`64e64ba4`, SolidCraft 0.61.0. Test review remains active.

## 1. Context and objective

A CAD designer should be able to refer to an edge by the authored
profile that generated it, rather than by a coordinate that changes
when the model is edited. In the Star Knob, for example, the stem
shoulder and outer bottom edge originate at identifiable vertices
of a revolved profile. The existing extrusion selectors express
that intent, but the original Revolve implementation does not.

The initial correction exposed a deeper problem: the frontend,
neutral model and SolidCraft adapter each contained separate
decisions about where an operation came from and which earlier
operations belonged to the same material result. Adding another
Revolve-specific exception would make the next operation family
harder to implement and could leave inconsistent selection behavior.

The objective is therefore twofold: deliver the approved edge
selection behavior, and ensure that new operations participate in
the same Shape, Operation and operand model without duplicating
history or replacing one special case with another. The change is
complete only when the affected existing implementations have
been migrated and the superseded paths have been removed.

## 2. Scope and compatibility

The existing public edge selectors, including `Edges.from_vertices`,
`between`, `at_start` and `at_end`, apply to the supported full-turn
named closed contour revolved about an in-plane axis. A non-axis
vertex generates a circular edge. A vertex on the axis does not
generate such an edge. A missing, ambiguous or interrupted ring
must not silently resolve to a different edge.

A full revolution has no extrusion end caps. Do not reinterpret
`from_profile(top/bottom)` as a Revolve cap selector. Partial turns,
general Loft section correspondence, interrupted grip edges and
unverified transform or copy mappings remain outside the initial
physical edge-mapping scope.

The documented public modeling signatures remain unchanged.
The internal applied Pattern and Mirror selectors now share the
same `operation_refs` tuple. Direct neutral IR consumers of the
removed `source_step`, `operation_ref` or feature-name selector
must migrate; there is no compatibility alias. Current fixtures,
source tests and applicable consumer sources require reconciliation.
Accepted snapshots remain unchanged.

MitCAD remains an experimental initial adapter. Its existing
supported paths and general capability rejection are retained; it
does not determine the neutral architecture or restrict new
SolidCraft functionality. No engine upgrade, new public sketch
solver API, Sweep/Pipe/Coil implementation, production Forge change
or MAIN promotion is included.

## 3. Architecture decision

### Previous design

The earlier implementation described a Shape using a concrete
producer list. Different consumers then recovered the relevant
source with their own traversal. Applied feature selection also
maintained competing history and index representations. This
made the result of a composition depend on how the source was
selected, rather than which actual operation it represented.

~~~mermaid
flowchart LR
    S["Shape and its concrete geometry"] --> F["Frontend profile search"]
    S --> I["Filtered pattern history"]
    S --> B["Adapter profile search"]
    F --> C["Selection"]
    I --> P["Command planning"]
    B --> P
    P --> H["Command-kind origin search"]
    H --> O["Observed topology"]
~~~

### Target design

One Shape represents authored material geometry, whether primitive
or composed. Its producing Operation retains the original typed
participants: receiver, tool, profile, guide or other reference.
An ordered OperationCollection provides a derived view of the
original operations on the continuing receiver. An independent
material result is not another entry in that receiver's history.

The same principles apply to Sketch and Component operations,
while their local addresses and ownership rules remain distinct.
A selected Split side refers to its original producer and output
role. Multiple material results must not be collapsed into a
single body identity just because they share an operation.

~~~mermaid
flowchart TD
    F["Frontend authoring"] --> S["ShapeIR"]
    S --> P["Original producing operation"]
    S --> C["Derived OperationCollection"]
    P --> A["Original typed operands and lineage"]
    C --> P
    C --> T["SolidCraft planner"]
    T --> L["Existing material result ledger"]
    T --> O["Physical topology observer"]
    L --> O
~~~

The planner translates supported operation objects into actual
SolidCraft commands. The execution ledger owns observed material
identities; the topology observer establishes the exact surviving
edge. A common authored source is not proof that its evaluated
edge survived. Geometry-specific calculations and measured adapter
capability checks remain legitimate responsibilities.

The detailed class and object relationships are maintained in the
[software architecture](../architecture/software-architecture.md#30-shape-and-operation-domain-model-s185-candidate).
The [object model review](../../notes/planning/s185-object-model-review.md)
explains the original defects and cross-operation relationships.
Do not create a second mutable history, dependency graph, execution
ledger or public CompositeShape hierarchy.

## 4. Impact analysis and migration

The following table reconciles the known affected responsibilities
with the implemented target owners. It is not a declaration that
every method in the product has been reviewed. The
[source ownership inventory](../../notes/planning/s185-source-ownership-inventory.md)
contains the source baseline, method-level evidence and remaining
review coverage.

| Responsibility | Change and removal | Status at the verified candidate |
| --- | --- | --- |
| Solid creation and application | Use OperationIR and the existing atomic application transaction; remove separate frontend extrusion construction; group the operation modules. | Implemented and tested. |
| Solid history and source identity | ShapeIR exposes its actual producer and OperationCollection. Replace separate frontend, adapter and command-history searches for authored origins. | Implemented and tested. |
| Applied Pattern and Mirror | One exact operation reference tuple; remove filtered pattern history, legacy role classification, alternative singular and named selectors, and encoding-dependent planning. | Removed and tested; downstream migration check open. |
| Primitive placement, reference and metadata | Use the actual primitive, placement and operation contracts; remove redundant primitive alias, ScalePivot dispatch, repeated restriction queries and separate retained-result Move construction. | Implemented and tested; remaining datum admission review open. |
| Sketch operations and relationships | Common ordered operation view, original sketch-local addresses, entity-owned placement, typed dimension/constraint/projection operands and shared curve lookup. | Implemented and tested; solver-binding responsibility review open. |
| Component and occurrence operations | Common action ownership, one authored pose fold, exact owner chronology and material role accounting. | Implemented and tested; complete material result and serialization review open. |
| Section-feature planning | Revolve and Loft share registered lowering, ordered sketch dependencies and command binding. Remove separate plan fields and the remaining inspection aliases. | Implemented and tested. |
| Observed topology | Shared observation with physical linear/circular boundary mappings; remove repeated observed edge-pair validation. | Implemented and tested within the supported mapping. |
| Backend module dependencies | Remove five forwarding modules and migrate consumers to their actual core owners. | Removed and tested; downstream import check open. |
| Experimental MitCAD | Remove the redundant Scale, Split and occurrence-pattern refusals. Use existing supported-scope admission. | Implemented and tested without expanding MitCAD. |

### Removed and replaced interfaces

The principal concrete deletions are the legacy Pattern role and
history queries, `ShapeIR.cut_history`, `ShapeIR.pattern_history`,
`source_step`, singular `operation_ref`, the alternative Pattern
feature-name selector, the direct-pattern demand set, the primitive
type alias, `has_scale_history`, and the two derived
`PlannedCommand.revolution` / `PlannedCommand.loft` properties.
The five removed forwarding modules are
`backend/execution.py`, `backend/mcp_session.py`,
`backend/references.py`, `backend/stub_connector.py` and
`backend/solidcraft/stub_connector.py`.

The old `_move_partition` helper is replaced by the validation-only
`_require_move_source`; the previous separate construction path
is gone. Existing authoring and serialization consumers must use the
replacement contracts, not recreate the removed selectors or imports.
Historical occurrences of these names in the development record
describe the change; they are not active implementation paths.

### Actual source impact

The comparison from `ca889fd3` to `c82c0464` changes 69 product
paths. The product delta is +2,891/-1,988 lines, including both
functional Revolve mapping and the common object model.

| Product area | Added | Removed | Net |
| --- | ---: | ---: | ---: |
| Frontend | 140 | 171 | -31 |
| Neutral IR | 1,945 | 1,316 | +629 |
| Backend | 804 | 499 | +305 |
| Package exports | 2 | 2 | 0 |
| Total | 2,891 | 1,988 | +903 |

Within `ir/shape.py` the net change is -221 lines. These figures
do not establish architectural quality. The new common contracts
and physical edge mapping account for part of the growth; the
final review must justify the retained and new responsibilities
against the actual diff, not use a line-count target.

## 5. Remaining impact review and implementation plan

The change-first design and impact analysis must be reconciled
before further local code corrections. The earlier review collected
all source declarations, but did not complete the method-level
impact analysis before implementation. This is a process gap
within S185, not a reason to open another architecture project.

The following review areas delimit the currently identified gaps.
No remaining code-change count or complete removal list is claimed
until these areas and their consumers have been inspected.

| Review area | Existing source owners | Required decision before implementation |
| --- | --- | --- |
| Authored material results | ShapeIR, OperationIR, SplitIR, SplitSideIR, JointCutIR, component material ownership and owner serialization | Identify duplicate role, continuation and exclusivity decisions. Preserve exact selected-role identity and valid independent ownership. |
| Datum and placement | ShapeIR origin/center/orientation/positioning, frontend Shape, OccurrenceDatum, adapter datum translation | Separate neutral datum semantics from the measured Box/primitive/reference restrictions. Eliminate only proven redundant decisions. |
| Planner and material execution | ShapeTranslator, PlannedCommand, SolidExecutor, results.py, core BodyExecution | Reconcile authored restrictions with actual command eligibility and observed cardinality. Retain the existing ledger and necessary observation checks; identify obsolete special paths. |
| Sketch and topology binding | SketchIR, sketch dimension/projection owners, SketchExecutor, named-edge and topology owners | Check exact curve/edge identity, shared validation and the boundary between authored definition and observed geometry. Preserve solver and topology checks with independent evidence. |
| Consumers and source boundaries | Product import graph, source tests, examples, catalog models | Identify every caller of removed or changed contracts; migrate current consumers, verify no retired product paths remain and justify required exceptions. |

For each affected class or method, record its present responsibility,
target owner, exact caller impact, whether it is retained, changed or
deleted, and an independent acceptance check in the existing source
inventory. Reconcile this with the actual candidate and this change
record before applying the next product correction. Do not make
speculative abstractions or defer known design defects silently.
The remaining implementation scope and its exit conditions must be
explicit before Ready.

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

## 6. Verification and acceptance

The initial Star Knob research compared semantic selection with
independently rebuilt coordinate-picked geometry. That evidence is
retained in the historical qualified revision. The current library
verification uses the stepped annulus and independent analytic
geometry, including the exact outer and inner rings, shoulder,
volume and saved dimensional edits. Dedicated Hole and modifier
pattern tests retain their separate obligations.

The Luxury variant has a separate existing interrupted upper
`grip_top_fillet` saved-edit failure, reproduced with the original
coordinate-picked control. That is not repaired by lower circular
edge selection. Do not claim unrestricted Luxury replay.

The latest complete Draft verification is
[run 50336437672](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50336437672),
revision `64e64ba4`. All six generic named-ring cases passed,
including the direct cut and repeated rim modifier. The two
Draft evidence callers are corrected, and the previous edge-group
console messages did not correspond to failed cases in the retained
worker JUnit; both pass in the new full run.

| Test layer | Baseline c82c0464 | Verified 64e64ba4 |
| --- | ---: | ---: |
| Unit | 2,692 | 2,694 |
| Source integration | 508 | 508 |
| Tooling | 539 | 539 |
| Architecture | 9 | 9 |
| SolidCraft | 972 | 971 |
| Total | 4,720 | 4,721 |
| CAD phase (s) | 422.4 | 262.7 |
| Full qualification (s) | 503.4 | 332.5 |

The measured full qualification time decreased by 34%, and
the CAD phase by 38%, with four workers in each run. These are
single-run observations, not a controlled benchmark; CLI launches
remained 1,061. The principal structural removal is the two
complete catalog-model cases, replaced by one small analytic
composition case. The common named-ring cases now measure both
lower rings and keep their identities through edits and reopening.

Lint, formatting, types, composition and API evidence passed.
Run 50337880073 at f33cd40b passed the unit, source integration,
tooling and architecture tests but failed Ruff formatting on one
blank line in the merged transaction test. CAD execution was
blocked and API evidence incomplete. Apply the reported format
change. The subsequent full run 50338426912 at 1b281ff1 passed all 4,721
cases and API evidence (397.6 s total, 310.9 s CAD). Both the
transaction consolidation and the reduced occurrence persistence
checkpoints are verified. The timing varies between runners; no
additional controlled speedup is established. Earlier failure
records and the complete original design remain retained.

Before Ready:

1. Complete the impact review in section 5 and reconcile every
   identified removal or retained exception with the existing
   architecture and actual diff. No second implementation of a
   superseded responsibility may remain.
2. Retain the current public modeling contracts and independent
   positive, negative, owner, identity and saved-edit tests.
   Verify current downstream catalog consumption and any required
   direct IR or import migration.
3. Reconcile the original R6 finding with its exact source and
   executable regression evidence. R1–R5 remain accepted within
   their existing scopes. No unresolved architecture finding may
   be treated as closed merely because CI passes.
4. Qualify the exact final candidate, use the existing controlled
   DEV integration and permanent evidence process, and verify
   the immutable S185 snapshot. Update the design summary,
   CHANGELOG, final review and active closure table.

No additional functionality or new architecture design is necessary
to complete the existing S185 decision. New physical mappings or
engine capability changes require their own defined scope. S186
remains the next functional package after the R6 acceptance gate.

## 7. Supporting records

This change document contains the current decision, scope, impact
and acceptance conditions. The
[development record](../../notes/planning/s185-change-0454-development-record.md)
retains the original chronological technical details in full,
including all intermediate proposals and evidence. It is not an
additional active plan. The
[active plan](../../notes/plan.md#object-model-audit-closure)
remains the single finding-level progress record.

The [SolidCraft 0.61.0–0.67.1 comparison](../../notes/research/solidcraft-0671-s185-delta.md)
identifies potential later simplifications, including direct Split
retention. It is a source review, not runtime qualification or
approval to change the S185 engine pin.
