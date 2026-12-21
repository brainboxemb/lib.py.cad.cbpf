# Change 0454 — Semantic revolved edges (S185)

**Status:** Accepted — DEV 65c25d96, permanent 50474387794, immutable
snapshot 3177c3db; bounded R6 closed. See the [completion review](../history/reviews/step0185-semantic-revolved-edges.md)
for exact permanent evidence, architecture impact and efficiency.

**Decision:** Extend the existing semantic edge selectors to full-turn
Revolve results, and correct the shared object model within the same
milestone. Functional scope selected on 16 December 2026; common
Shape and Operation design subsequently directed by the maintainer.
Updated 19 December 2026.

**References:** #968, #972, #947, #948, #1127, [PR #1128](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1128).
Accepted predecessor: S184, DEV `f902da01`, archive `eda3921b`.
PR comparison base: `24f83b73` (historical review repair).
Accepted software and tests: `65c25d96`, SolidCraft 0.61.0.
Ready 50471787020, permanent 50474387794 and exact source archive passed.
The separate Star Knob diagnostic passed its existing checks within the
recorded replay bounds. The 180 s qualification objective remains open.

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
[software architecture](../architecture/software-architecture.md#30-shape-and-operation-domain-model-s185).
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
| Applied Pattern and Mirror | One exact operation reference tuple; remove filtered pattern history, legacy role classification, alternative singular and named selectors, and encoding-dependent planning. | Removed and tested; catalog source review and exact Star Knob diagnostic passed. |
| Primitive placement, reference and metadata | Use the actual primitive, placement and operation contracts; remove redundant primitive alias, ScalePivot dispatch, repeated restriction queries and separate retained-result Move construction. | Common datum and position admission verified at 59a7c0f; Boolean placement reuse verified at bd9a9136. |
| Sketch operations and relationships | Common ordered operation view, original sketch-local addresses, entity-owned placement, typed dimension/constraint/projection operands, shared curve lookup and one observed relationship binder. | Implemented and verified at ed880161 and later candidates. |
| Component and occurrence operations | Common action ownership, one authored pose fold, exact owner chronology, shared restricted material exclusivity and exact role accounting. | Implemented and tested; exact role serialization retained with the documented existing schema and regression evidence. |
| Section-feature planning | Revolve and Loft share registered lowering, ordered sketch dependencies and command binding. Remove separate plan fields and the remaining inspection aliases. | Implemented and tested. |
| Command and planned material semantics | Command owns result role, material demand and independent source lifetime; PrimitiveCommand shares operation/target serialization. One planned scalar receiver history supplies both authored path and feature spans. | Command semantics verified at 5af960de; planned history verified at bd9a9136. |
| Observed topology | Shared observation with physical linear/circular boundary mappings; remove repeated observed edge-pair validation. | Implemented and tested within the supported mapping. |
| Backend module dependencies | Remove five forwarding modules and migrate consumers to their actual core owners. | Removed and tested; no retired references in 261 inspected catalog model, verification and build sources. Star Knob diagnostic passed; general catalog pin adoption remains separate. |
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

The comparison from current DEV `24f83b73` to prepared product
revision `20e1e72e` changes 83 product paths. The documentation-only
historical review repair is included in the comparison base.

| Product area | Paths | Added | Removed | Net |
| --- | ---: | ---: | ---: | ---: |
| Frontend | 10 | 140 | 171 | -31 |
| Neutral IR | 32 | 1,988 | 1,354 | +634 |
| Backend | 40 | 1,097 | 835 | +262 |
| Package exports | 1 | 2 | 2 | 0 |
| Total | 83 | 3,227 | 2,362 | +865 |

Five product modules are deleted. The net change in `ir/shape.py` is
-206 lines. The earlier c82c0464 comparison recorded +903 net lines;
the current candidate is 38 lines below that checkpoint. The remaining
growth includes the common authored contracts and Revolve mapping.
The size figures do not substitute for the responsibility and
composition checks.

### Catalog source compatibility

Exact catalog DEV `df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1`:
all 152 Python files under model CBPF directories were read, with no
fetch failures. No removed pattern/history identifiers, removed backend
module paths or direct `from/import cbpf.ir` statements were found.
This is source evidence only, not a complete repository-wide
compatibility claim. The actual lower-edge consumer diagnostic below
establishes the separate Standard saved-edit and Luxury nominal results.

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

Review the test suite before further product changes. Test one
contract at the cheapest adequate boundary, parameterize common
behavior, and retain separate checks only for distinct failure modes.
A test must not repeat all lower-level assertions merely because it
uses a more complete model. Product acceptance belongs in the CAD
catalog. Each adapter test knows only its own adapter and the neutral
contracts.

The baseline was 4,720 cases in 1,892 test functions (702 functions
had multiple cases); 340 older functions still needed owner review.
The CAD phase used 422.4 of 503.4 seconds. The source inventory counts
include retired/extended files and are not counts of redundant tests.

| Reviewed responsibility | Correction | Evidence / status |
| --- | --- | --- |
| Standard model evidence | Use the existing sequence-aware writer instead of copied JSON blocks. | Passed, including Scale, Split, Draft and Revolve examples. |
| Material application transaction | Use one test for ten creation/application types, retaining exact operands and rollback. | Passed; four creation case names moved. |
| Primitive Boolean application | One Cone/Torus test for join, cut and intersect. | Passed; all six cases retained. |
| Semantic revolved edges | Replace the two full Star Knob cases with an analytic stepped annulus and a generic cut/repeat case. | Six named-ring cases passed; lower-ring identity, volume and saved edits retained. Dedicated Hole/Pattern tests cover their own contracts. Catalog migration is still open. |
| Occurrence replay | Measure all ten edits in each of 30 initial cases; reopen at four independent persistence checkpoints rather than after every edit. | Passed; 180 save/reopen rounds removed. |
| Linear extent and mixed-grid replay | Separate immediate edit verification from persistence. For six count/extent cases, reopen after the combined count/extent edit, collapsed count and regrowth; retain every intermediate count and identity check. For ten mixed-grid cases, preserve exact endpoint, nonuniform endpoint, shrink, collapse and regrowth reopen checks. The first gap edit and span edit while collapsed still receive full live geometry checks; the next reopened state contains their new values. The selected-profile cases stop at their original retirement boundary. | Passed at 21cded0a: 30 repeated save/open/measurement rounds removed without changing the existing case set, wire assertions, station oracles, edit order or verification IDs. |
| Observed sketch grid binding | The two unmarked first/second-axis ambiguity tests construct a public sketch merely to exercise the same SolidCraft GridBinding tolerance guard. Test both axes directly through one parameterized test. Move the marked centered-grid observation test to that same backend owner, constructing the neutral pattern before translation and retaining omission/return-order evidence. | Passed at 21cded0a: no change in count, centered-grid TEST ID retained and update its VER owner. All public distance matrices remain unchanged. |
| Adapter isolation | Remove MitCAD imports and refusals from seven SolidCraft-related unit modules. Preserve the four explicitly linked legacy refusal checks in the MitCAD planner owner. | Passed at 47a49338. Reviewed all 43 SolidCraft integration modules, none mentions MitCAD. |
| Core material-result ledger | Keep direct BodyExecution checks under the existing shared execution owner, not inside the pattern and fixed-participant feature test files. Merge the two identical scalar stale-result setups into one test with both scalar and final-root refusal checks. | Passed at 5bf3e93c; seven lifetime TEST IDs, ten fixed-selection cases and both transfer/recreation variants retained. |
| Core execution and transport | The complete 55-module unit import review found three core-only modules and one core transport test importing the SolidCraft re-export. Merge the separate atomic-commit module into the shared execution tests, parameterizing the two colliding-body cases while keeping the staged-feature conflict distinct. Move the three remaining core files to `unit/backend/core` and import StubConnector from its actual owner. | Passed at 761a6e52: no change to case count. Adjust the connector fixture path and preserve the assembly and material lifetime TEST identities. No production API change. |
| Adapter import boundaries | Extend the existing source architecture test owner to check concrete adapter imports in backend test modules. | Passed at 5bf3e93c: a backend module may use shared core and one adapter, never both. Explicit adapter directories cannot import the other adapter; an explicit core directory cannot import concrete adapters. No new framework or separate CI stage. |
| Complete adapter test ownership | The 49 remaining flat backend unit modules all import SolidCraft, none imports MitCAD. Move them without changing their assertions to `unit/backend/solidcraft`. Six modules use relative fixture paths; adjust their depth. Update the active architecture example link and extend the existing boundary check to require an explicit owner directory. | Passed at 32a2d532: all collected cases and TEST IDs preserved, no new test function, infrastructure or product code. Historic records retain their original paths. |
| Composite reference and model-loader ownership | The 38 remaining flat unit modules were reviewed for direct public, engine and adapter dependencies. Composite reference is the one additional module importing both SolidCraft and MitCAD; its MitCAD refusal is incidental. Remove it and the mixed module. Place the two attachment/plan functions with source attachment translation, the two observed face functions with shared reference collaboration, and the two neutral datum functions with associative IR tests. Move the CSG root discovery test from direct pattern sources to the existing loader owner. | Passed at 21cded0a: all seven composite-reference cases preserved and the loader case, migrate the explicit top projection VER owner, retain all geometry and diagnostic checks. No extra MitCAD cases. Other flat mixed-owner modules remain subject to method-level review. |
| Boolean and profile ownership | The remaining flat Boolean module mixes public operators, direct IR validation and a fresh-process package witness. Separate these into the existing frontend material, IR ownership and source-only owners; keep both marked operator contracts. The profile IR ownership module mixes pure profile type identity with public Hole application: place each function at its actual owner. | Implemented: two legacy modules removed, six original cases retained plus one case introduced by separating the combined frontend/IR invalid-operand test. No CAD or additional process launches. |
| Construction plane and component factories | Reusable plane tests already operate solely through frontend and neutral IR. Move to the frontend owner with the existing VER identity. Component decorator tests use six file compilations to exercise direct class declaration, invalid build return values and rollback; move these to the existing component authoring owner and assert exact root identity before and after each failed call. | Implemented: two legacy modules and six unnecessary file loads removed; retain all four invalid-build cases, failure propagation and no-geometry declaration. Preserve the separate source compiler tests. |
| Component context and scope | Eight legacy invalid component scripts and one exception restoration script use the file compiler for frontend-only behavior. Exercise the same context cases through the existing root collector and assert exact diagnostic classes and unchanged parent roots. Keep the explicit model-selection script in source integration, where loading semantics matter. | Implemented: nine file loads and one legacy module removed. Preserve all ten cases, with exact owner restoration instead of merely checking a root count. |
| Attached pattern replay | Eliminate no-change count edits in the four adapter geometry cases. Restore each dimension once; retain every distinct state, measurement and saved reopen. | Passed at 5bf3e93c: 14 redundant parameter calls and persistence cycles removed; no change to the public follow-up port witness or VER IDs. |
| Common grid omission | The positive applied-hole original-index matrix is executed twice, once in solid validation and again in the shared sketch/applied validation. Retain the marked solid matrix, add its unique odd-grid case, and let the existing sketch matrix cover only Sketch. Signed pitch still needs both domains. | Passed at bb8816c7: seven identical cases removed, preserve the original diagnostic, all unique counts and alignments, and existing TEST IDs. |
| Public rotation arguments | The same malformed axis-angle calls are tested in the direct Shape test and in file-loaded Component/Occurrence scripts. The production frontend already shares `rotation_arguments`. Use the direct rotation tests for all three receivers; preserve receiver-specific numeric validation and the six placement axis/form equivalence cases. | Passed at bb8816c7: two legacy file-loading matrices removed from `test_placement.py`, retain all distinct cases in the current frontend owner, and check exact roots and authored placement action. The existing actual file-loading placement witness remains. |
| Reusable hole seats | Both integration tests construct and close Forge and SolidCraft manually although the existing session fixture owns that lifetime and trace. The bore-center assertions repeat the stricter per-radius center/axis check. | Passed at bb8816c7: reuse the session fixture, remove the duplicate bore assertions and local JSON writer. Retain all sixteen commands, four seats, eight edits, exact radius/axis/apex checks and evidence files. |
| Combined Worktop witness | The source is already an analytic plate regression rather than a copied catalog model. Its exact recursive feature order, independent multi-face geometry and linked occurrence identity form a distinct collaboration obligation. | Retain pending the broader recursive-pattern review; do not remove based on its product-derived name or case duration. |

The [historical qualification performance analysis](../../notes/research/s185-qualification-performance.md)
reconstructs the 189.8 s S155 baseline and the present workload from
retained JUnit and command evidence. Approximately 180 s is the
maintainer's current intermediate goal; do not equate it with reused
or partial feedback. Refresh the existing scheduling weights from
two complete S185 samples and reduce redundant primitive-scale
persistence rounds as specified there. No coverage or gate change.

Remaining review: inspect common placement and pattern quantity
contracts, source and CAD replay matrices, and legacy product-like
witnesses. Retain distinct actual geometry, ownership, error and
persistence proofs. Do not waive primary coverage or move it to
Extended to reduce time. Match old-to-new case identities and
verification criteria, then qualify the complete suite.

The detailed decisions, prior migration failures and review rationale
are preserved in the [development record](../../notes/planning/s185-change-0454-development-record.md#test-first-review-checkpoint-47a49338).
The active document remains a design and acceptance summary rather
than a chronological implementation log.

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
[run 50469791008](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50469791008), revision `bd9a9136`.
All 4,744 primary cases, lint, formatting, types, composition and API
evidence passed, including shared command result semantics, primitive
serialization, logical source-result lifetime, planned receiver traversal
and Boolean primitive placement reuse.

| Test layer | Baseline c82c0464 | 21cded0a | 9548584f | ed880161 | 9160518c | 59a7c0f | 5af960de | bd9a9136 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Unit | 2,692 | 2,679 | 2,690 | 2,690 | 2,693 | 2,697 | 2,705 | 2,708 |
| Source integration | 508 | 514 | 516 | 516 | 516 | 516 | 516 | 516 |
| Tooling | 539 | 539 | 539 | 539 | 539 | 539 | 539 | 539 |
| Architecture | 9 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |
| SolidCraft | 972 | 971 | 971 | 971 | 971 | 971 | 971 | 971 |
| Total | 4,720 | 4,713 | 4,726 | 4,726 | 4,729 | 4,733 | 4,741 | 4,744 |
| CAD phase (s) | 422.4 | 378.7 | 228.4 | 273.5 | 234.5 | 293.8 | 281.3 | 284.6 |
| Full qualification (s) | 503.4 | 470.4 | 296.0 | 349.0 | 298.3 | 375.8 | 366.4 | 365.6 |

Separate runner observations are not controlled performance measurements.
The 180 s objective remains open. The bounded test-efficiency work is
implemented and qualified. The latest full review inventory reports
1,327 documented functions and 311 pending legacy functions; these
counts are not counts of redundant cases. No acceptance gate has changed.

The subsequent restricted-material planner change is in Draft. Run
50466913727 at `b799e335` failed one newly added unit fixture because it
requested a literal ordered Move of a direct primitive; the correction
uses a symbolic displacement as the existing contract requires. CAD was
blocked. Fresh run 50467076980 at `9160518c` passed the complete qualification.
The following datum and positioning correction passed full qualification
at `59a7c0f`. The command ownership and source lifetime corrections
passed at `5af960de`. Planned receiver traversal and remaining Boolean
placement reuse passed at `bd9a9136`.

### Acceptance checklist

| Gate | Evidence / status |
| --- | --- |
| Affected ownership and removal review | Complete for the bounded R6 scope. Section 4, the source inventory and the reconciled class diagrams identify the shared owners and retained physical/serialization boundaries. |
| Independent positive, negative and composition tests | Full Draft 50469791008 at bd9a9136 passed 4,744 primary cases and API evidence. Existing static tests assert removed selectors and forwarding modules are absent. |
| Downstream consumer evidence | Catalog PR #587, full run 50471002480; both variants passed existing checks, Standard completed 12 saved edits. No permanent catalog change. |
| Exact Ready qualification | Open; require complete current-head and current-base evidence. |
| Controlled DEV integration, permanent qualification, archive | Open; preserve existing owner merge and snapshot gates. |
| Retrospective and finding closure | Open until permanent acceptance; update the active closure table and final review against the accepted source. |

No additional functionality or new architecture design is necessary
to complete the existing S185 decision. New physical mappings or
engine capability changes require their own defined scope. S186
remains the next functional package after the R6 acceptance gate.


### 19 December — bounded test closeout and return to R6

The historical reviews have been repaired separately in #1130, integrated on DEV `24f83b73` (78 Markdown paths, no software changes). Exact S185 Draft `de5c962a` passed run [50455620710](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50455620710): 2,678 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases, plus API evidence. The 152 primitive-scale persistence reductions and refreshed weights are included. Qualification was 464.6 s, CAD 369.7 s, 1,061 launches and four workers. The measured budget remains open; this is not a controlled speed comparison.

Finish the bounded test correction with the affine-corner and repeated-pivot matrices. Keep every live edit, exact geometry, independent witness, ownership, timeline identities and initial reopened state. For the eight corner cases reopen after edits 3, 7, 9 and 11; for the four repeated-pivot cases reopen after edits 3, 7, 9, 12 and 14. These states cover signed orientation, combined dimensions, translated position, identity factor, later rotations and restored/changed factors as applicable. This eliminates 92 repeated save/open/measurement rounds without changing test identities or moving verification out of primary qualification. Do not remove the failed-edit and recovery checkpoints in Split replay as part of this bounded change.

Resume R6 at the two already identified ownership boundaries. The SolidCraft shape translator still enumerates AttachmentIR and AlignmentIR in three common paths (primitive realization, copy dependency collection and numeric position), although both inherit PrimitivePlacementIR and ShapeIR already uses that owner. Use PrimitivePlacementIR in those paths; retain the distinct observed-support AttachmentIR eligibility and explicit primitive translator registration. The observed BodyResponse lists are also checked separately for the same exact changed-only effect in physical sheet cuts, alignment, Draft, sheet continuations, perforation, feature mirror and managed transforms. Give the existing immutable BodyResponse the exact effect predicate (changed names in order, no created or removed bodies). Preserve target/ownership checks, command-specific feature identity and inventory rules and the permitted identity-scale or empty-mirror no-change cases. Do not move physical observations into neutral IR or introduce another ledger. Check the existing adapter and neutral tests and add an independent direct response regression. Update the class diagrams to show PrimitivePlacementIR as the actual common owner.

The neutral owner also maintains three equivalent exclusive-material
closure accumulators for Joint cut, Split and Scale. Share the existing
identity accounting and closure check, keyed by RestrictedMaterial,
with both Split restrictions using the same membership set. Preserve
validation precedence, exact diagnostic codes and messages, and the
explicit paired-role admission and ownership check. OccurrenceDatum
can use the same restricted receiver classification for Joint cut as
for Scale and Split, instead of importing a concrete JointCutIR.
Verify independent equal-valued material remains admissible and exact
source reuse is refused in the same or different component owners for
all four restriction values. No additional operation or backend rule.

The test implementation `59b87352`, placement and observed-effect
correction `67900a00`, and exclusive ownership correction `78be35e9`
are on the candidate. Draft 50465366055 at `78be35e9` passed lint,
types, 2,690 unit, 516 source integration, 539 tooling and ten
architecture tests, with 61.0 s elapsed. Two Ruff format changes
blocked CAD and dependent observed API evidence. Apply exactly the
reported format diff before the full rerun. The earlier stale-base
failure 50464744016 and Markdown-only synchronization 50464918290
are not accepted qualification evidence. See #1128 for downstream
Star Knob source inspection and #1102 for the independent Pages
rendering issue.

### Remaining sketch relationship binding ownership

The executor binds driving dimensions and anchors first, then separately
binds geometric constraints against the same observed source boundaries.
Only the dimension entry validates the complete boundary inventory; the
constraint entry assumes that preceding call. Both use the same local
reference resolver. Replace the two entries with one relationship-binding
operation in the existing adapter owner. Validate original and projected
curve inventories once, then return anchors, driving dimensions and
geometric commands in their respective authored order. The executor must
still execute anchors, geometric constraints and dimensions in that order
and independently validate every returned identity and solved value.
Reject malformed boundary inventory before executing any relationship.
Do not introduce a second sketch history or an observation ledger.
Both relationship reply validators require the same nonredundant solved
state with a nonnegative integer DOF; share that predicate in the existing
owner while preserving driving expression, measured value, unit, kind,
and newly created geometric constraint checks. Existing VER/TEST IDs and
all negative matrices remain unchanged. The projection tests must prove
that missing original boundaries fail before a projected constraint binds.

Full Draft [50465618647](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50465618647) at `9548584f` passed all primary layers: 2,690 unit, 516 source integration, 539 tooling, ten architecture and 971 CAD cases (4,726), plus API evidence. CAD elapsed 228.4 s, full qualification 296.0 s, four workers and 1,061 observed CLI launches. This verifies the bounded corner/pivot persistence correction (92 fewer repeated rounds), following the earlier verified 152-round primitive correction, and the placement, observed-effect and material ownership changes. The elapsed difference from 464.6 s is observed, not a controlled attribution to these changes; the 180 s objective remains open. The next sketch relationship binding correction is implemented on this successor and awaits exact-head qualification.

### R6 — one planned restricted-material continuation

At `ed880161`, ShapeTranslator.plan_model stores Scale and retained Split
history in two parallel sets, with duplicated continuation, independent
operand and final-root validation. Use one map from exact planned result
keys to RestrictedMaterial, and the existing accepts(MaterialUse) rule.
Keep selected Split role admission (exact producer and role) separate
from the result of a Move; never register a complete partition as a
scalar result. Preserve the existing retained Move lowering flag and
command-specific diagnostics. Share the stable scalar input and owner
configuration/annotation conditions between Scale and Split; the
Scale-only per-command presentation check and Split role-output rules
remain explicit. This is planning eligibility, not another execution
ledger or an expansion of the neutral contract. Extend the existing
policy consultation regression to Scale, retained Split and selected
Split, isolating the planner from neutral ownership; verify two distinct
restricted histories and an ordinary root can coexist without leaking
state. Existing complete/retained role, scalar and saved-edit matrices
remain unchanged. No public API or MitCAD changes.

Full Draft [50466280134](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50466280134) at `ed880161` passed all primary checks, including the unified sketch relationship binding: 2,690 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases, plus API evidence. CAD 273.5 s, total 349.0 s, four workers, 1,061 CLI launches. This is the latest fully verified candidate before the planned restricted-material continuation correction. Runner elapsed time varies; the 180 s objective remains open.

### R6 — datum admission through the existing material restriction

ShapeIR still uses split_history (returning a concrete partition object)
for simple material eligibility, and explicitly tests JointCutIR and
ScaleIR when resolving authored datums. SplitIR and ScaleIR also repeat
the concrete Joint/partition source check. Use RestrictedMaterial for
these decisions, including the direct scaled center/orientation refusal;
retain the existing distinction between direct scaled geometry and a
rigid transform of it. Rotation continues to reject partition history;
origin coordinates remain available for Scale. A complete partition and
its selected roles still have no scalar datum. The neutral construction
check continues to admit a Scale source for Split; owner/planner scope
validation is unchanged. Keep split_history only where its returned
exact SplitIR/SplitSideIR identity is used (role registration and owner
serialization), not for a boolean classification. SolidCraft still
owns measured Box/relative-Move eligibility and distinct role lowering.
Verify with a neutral operation declaring the same restriction without
inheriting a concrete Split or Joint type; existing physical cases,
error codes, direct/continued datum behavior and serialization remain.

Absolute primitive positioning also walks BodyMoveIR.source directly.
Reuse ShapeOperationCollection.snapshots and the declared MOVE lineage
instead of a second concrete receiver traversal. Stop at the first other
operation or continuity boundary. Retain the constructor anchor,
symbolic offset and exact receiver; an independently implemented neutral
MOVE provides a substitution witness. For retained Split, only the
owner-local position precondition is distinct: use the same transform
lowering call as ordinary Move.

Full Draft [50467076980](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50467076980) at `9160518c` passed 2,693 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,729), plus API evidence. CAD 234.5 s, total 298.3 s, four workers and 1,061 CLI launches. This verifies the shared planned restriction map, stable-scalar/owner eligibility and the corrected mixed-root regression. The 180 s objective remains open. The next candidate removes concrete result-type admission in ShapeIR, shares retained Move lowering and reuses the operation collection for absolute primitive positioning; it requires fresh exact-head qualification.

### R6 — command-owned result semantics and primitive lowering

At `59a7c0f`, PlannedCommand derives result_role by enumerating five
analytic primitive commands, Combine, Split, Pattern and Remove. Move
these command-dependent decisions to the existing Command contract;
fixed-participant and independent-text results remain plan metadata.
Pattern also owns its complete-set demand. Preserve the existing role
strings, list inspection behavior and exact operand keys. Observed
cardinality and command-specific response validation remain independent.

Box, Cylinder, Cone, Sphere and Torus duplicate body binding, creation
versus Boolean target selection, command construction and operation
validation. Use one PrimitiveCommand owner for these fields, with each
concrete primitive supplying only its geometric parameters and command
name. Box retains its optional creation feature name. The existing
BodyCommand can supply the identical optional-target binding shared
by the five primitives and Move; commands with different admission or
diagnostics retain their overrides. Keep all dataclass constructors,
wire keys, error text and physical capability checks unchanged. Verify
all five primitive families over new/join/cut/intersect, missing target,
invalid operation, tool rejection and immutable rebinding. Prove the
planner delegates result classification to the command using an
independent command witness. No frontend or neutral IR changes.

Full Draft [50467858840](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50467858840) at `59a7c0f` passed 2,697 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,733), plus API evidence. CAD 293.8 s, total 375.8 s, four workers and 1,061 CLI launches. This verifies the common datum admission, positioning traversal and retained Move lowering. Runner variation remains significant; the 180 s objective is open. The next candidate delegates planned result role and material demand to commands, shares primitive serialization and optional target binding, and adds six unit cases; exact-head qualification is required.

### R6 — one source-result lifetime declaration

At `62beb2d6`, the planner's _available and three parts of
validate_transition independently recognize CopyBodyCommand and
MirrorCommand as exceptions to target consumption. Both operations
create an independent material result; the source remains live under
its original logical key. Feature mirror and regular Move instead
advance the receiver's logical result, even if its physical body name
is unchanged. Use one declaration on Command for this distinction.
Retain separate exact creation effects, copy-name checking, required
feature identities, owner observation, tool and fixed-participant
consumption, and the dependent mirror removal check. Verify the same
source-result lifetime through planned availability, observed transition
and BodyExecution commits for both existing independent producers.
No change to the authored operation contract or CAD command payloads.

### R6 — one planned receiver history traversal

At `5af960de`, authored_source_path and resolve_feature_spans traverse
the same scalar planned target history separately. The former stops
when the exact authored ShapeIR is found; the latter collects all
ancestor indices, without cycle detection. Both need the same ordered
receiver path, not tool, fixed-participant or selected role paths.
Reuse one iterator in plan.py, preserving lazy termination at an exact
authored result, the role boundary and existing diagnostics. Reject a
cyclic path during complete span validation rather than hang. Use the
existing plan owner; do not introduce a graph, secondary history or
new public contract. Test exact identity (including equal independent
shapes), ordered spans, nonreceiver operands, selected role boundary
and malformed cyclic history with an independent plan fixture.

The Boolean translator still enumerates AttachmentIR and AlignmentIR
in the join receiver ordering and direct primitive application checks.
These are the same PrimitivePlacementIR eligibility paths already
corrected in ShapeTranslator. Use the existing common type in both
places; retain AttachmentIR's exact observed-support check. The
explicit registered primitive translator remains responsible for
physical capability; no new placement or Boolean operation is admitted
merely by declaring the common neutral contract. Existing direct and
applied primitive plans are the regression witnesses.

Full Draft [50468838552](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50468838552) at `5af960de` passed 2,705 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,741), plus API evidence. CAD 281.3 s, total 366.4 s, four workers and 1,061 CLI launches. This verifies common primitive serialization and binding, command-owned result role and material demand, and shared logical source-result lifetime. The exact dependency correction is accepted by the existing static gate. The successor shares planned scalar receiver traversal and the remaining two Boolean primitive-placement classifications; exact-head qualification is required.

### Remaining ownership decisions and consumer source review

The 76 model verification Python files and 33 catalog build source
files at catalog DEV `df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1`
were also inspected against the same retired history identifiers,
backend paths and direct neutral IR import patterns. All 109 reads
succeeded without matches. Combined with the 152 model source files,
261 files were inspected. No catalog source was edited, built or
published. This is not a full consumer acceptance run.

The owner serialization review retains one owner-local producer index
map in component.py. SplitSideIR exposes its exact producer and role;
material_ownership validates distinct sibling roles and the same owner
using exact identity. _shape_role_dict serializes the original subtree
once per root and _bind_role_payload binds its existing serialized
producer field. The latter follows the concrete BodyMoveIR payload
because ordered relative Move is the only supported continuation of a
selected side; this is schema handling rather than a second material
eligibility policy. The existing test_role_identity_and_serialization,
test_role_parameter_dependencies, test_invalid_role_ownership and
test_role_serialization_reuses_source_payload cover this distinction.
No generalized serializer or new role representation is necessary.

The remaining concrete checks in PlannedCommand.bind_material are
for the actual fixed extrusion and complete-set pattern binding
contracts. They preserve exact keys and observed material demands;
command-owned role/demand classification is already verified. The
Boolean historical-cap and composed-cut checks still describe the
supported physical source families; do not broaden them into general
lineage admission without measured evidence. Independent response
checks remain necessary, even though commands declare intended result
semantics. These are retained boundaries, not claims that all backend
combinations are supported.

The bounded impact review reconciles the known owners and retained
exceptions against the verified product revision. Exact Ready,
controlled DEV integration, permanent evidence and immutable archive
are complete. Permanent catalog migration remains a separate delivery.
The performance target remains open and no qualification gate is weakened.

### Final downstream verification

The [catalog diagnostic PR #587](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/587) ran at exact catalog head `214d58b6421235ce98ad50b89559831ff0eeaa00`, pinning S185 `bd9a91366df1961bf03a8c7ba3d79631c7ea80e8` and SolidCraft 0.61.0. [Run 50471002480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50471002480) selected one owner and both Star Knob variants in full mode. The only model changes were names on the three existing profile segments and replacement of two lower coordinate picks by Edges.between. No verification source, dimensions, tolerances or command counts changed.

| Variant | Expected volume (mm³) | Observed (mm³) | Absolute limit (mm³) | Saved edits | Result |
| --- | ---: | ---: | ---: | ---: | --- |
| Standard | 41762.777833 | 41762.777833 | 0.05 | 12 | Pass |
| Luxury | 41629.367913 | 41629.299111 | 0.10 | 0 (not established) | Nominal pass |

Both nominal geometry checks used the existing 0.0001 mm dimensional limit. Both drawings were exported. Standard's six relief axes, bevel, stem, bore and independent volume were checked after all saved edits, including restoration. CAD build and verification took 20.99 s with two workers and four process starts; the total build pipeline took 34.55 s. These are catalog timings, not library qualification timings. Luxury retains its known upper-grip saved-edit limitation and existing independent nominal tolerance. The diagnostic was closed without merging and [issue #586](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/586) was closed with evidence. No permanent catalog pin, model or published output changed. The actual consumer migration is proven for the two lower selectors within these bounds; catalog adoption remains an independent delivery after library acceptance.

Full Draft [50469791008](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50469791008) at `bd9a9136` passed 2,708 unit, 516 source integration, 539 tooling, ten architecture and 971 SolidCraft cases (4,744), plus API evidence. CAD 284.6 s, total 365.6 s, four workers and 1,061 CLI launches. This verifies the common planned receiver traversal and remaining Boolean primitive placement reuse. No product or test changes follow this exact verified revision in the documentation checkpoint. The 180 s objective remains open.

### Permanent acceptance — 19 December

Ready [50471787020](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50471787020) at a5776b0b passed 4,744 primary cases and API evidence (302.2 s). The DEV squash merge is `65c25d96600187ce6a81e39b4b70af350705b545` with the exact Ready tree. Permanent [50474387794](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50474387794) passed all five gates; [published manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44a29ad92c5352e79acc6690537faa4ab28d32f5/step0185/manifest.json) identifies the exact DEV source, 360.79 s overall and 280.57 s CAD. Snapshot `3177c3db440c8f46563b26f11a132bf37f90311f` matches tree eb8a422744f71c728d097c41f7087c31c6f3d9b7. Extended 50475106507 passed four selected cases. The completion review records the actual source delta, predecessor comparison, failed runs, interruptions and retained limits. R6 is closed within the bounded accepted scope; no additional physical topology claim or MAIN promotion.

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
