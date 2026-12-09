# Parallel test infrastructure program

Status: maintainer-approved direction, 2026-12-04, #374. Implementation details and new architecture remain subject to normal change review. This is a workstream on dev, not a second Git development lane or a modeling step.

## Workstream boundaries and integration

| Workstream | Primary ownership | Delivery |
| --- | --- | --- |
| Modeling development | src/cbpf, public API, new feature tests, modeling change documents, ci.yml active_step and snapshot acceptance | One active modeling step at a time |
| Test infrastructure | tests/support, shared conftest fixtures, test/traceability tooling, migration of agreed existing test families, test documentation | Small independently reviewed packages T01–T10 |

Use independent continuing chats, one authoritative dev branch and short-lived issue PRs. Read current dev, #374, live PRs and the active modeling plan at the start of each batch. Do not edit another workstream's in-flight test family or shared file without coordination. Neither program is a prerequisite for the other's backlog.

**Snapshot/merge constraint (I001 / #675):** Ordinary test/software changes qualify and integrate independently without creating a functional step. Post-step reports are documentation-only. Only a deliberate change of ci.yml active_step at an integrated revision requests functional archive acceptance. Preserve accepted evidence and immutable tags; current qualification evidence is published separately. Coordinate an integration boundary with the modeling track and do not race a permanent step acceptance. No branch protection or release-lane changes. The previous maintenance-only integration restriction is superseded.

## Ordered packages

| Package | Deliverable | Acceptance |
| --- | --- | --- |
| T01 | Read-only inventory and baseline | Reproducible source/function/node counts, actual fixture closure, import candidates, explicit distinction between source, collected and executed; no new gate |
| T02 | Traceability design and Sphinx-Needs evaluation | Agreed source of truth, IDs, relation semantics, versioning and reporting boundary |
| T03 | Optional pytest metadata and validated links | Invalid explicit links rejected; unmapped legacy tests visible; no new enforcement on old code |
| T04 | Shared lifecycle fixtures/support | Independent native sessions, deterministic teardown and evidence; no cross-test helper imports in migrated examples |
| T05 | Developer impact queries | Explicit vs inferred vs observed links, unknowns, reuse #201; advisory only |
| T06 | Box/Hole/Shell pilot | Existing unique assertions, exact node inventory or reviewed mapping, and independent expectations preserved |
| T07 | Incremental enforcement | Ratchet based on specific IDs/exceptions; new debt forbidden only after qualified pilot |
| T08 | Generated verification documentation | Source/version-bound results, gaps and links on existing Pages; evaluate optional Needs report |
| T09 | Family-based legacy migration | Small PRs, coordinate with feature owner, preserve native scope and evidence |
| T10 | Quality/performance review | Diagnose duplication with proof, measured costs, no silent reduction |

T01 and T04 preparation can proceed independently; T02 approval precedes T03 and traceability architecture. T05/T06 follow a usable index; T07 follows qualified pilot. T08–T10 can be split. Live status and work package ownership stay in #374. Record numbered implementation changes and acceptance evidence; avoid changing existing modeling scope.

## Verified baseline (T01, Step0084)

Source: `3cc6140db2d1a081589ebbca554921af7098b913`, permanent qualification run [47331913397](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47331913397). Evidence read from the pinned build commit `58565e2747dced7212a5cdb43a793fbcc5cb4289`, directory `step0084`. Its manifest names that exact source and reports all five layers passed. Do not treat subsequent S85 source as the same baseline.

| Measure | Observed |
| --- | ---: |
| Unit JUnit nodes (all passed) | 1078 |
| Unit nodes in flat legacy modules | 945 |
| Unit nodes in owned modules | 133 |
| Native collection including retired | 408 |
| Primary native selected/executed (all passed) | 391 |
| Primary native legacy nodes | 375 |
| Primary native owned nodes | 16 |
| Native omitted from primary | 17 |
| Of omitted: explicitly retired | 14 |
| Of omitted: extended | 3 |
| Source integration JUnit nodes (all passed) | 52 |
| Static architecture JUnit nodes (all passed) | 3 |
| Tooling JUnit nodes | 164 (156 passed, 8 skipped) |
| Native docs JUnit nodes (passed) | 1 |
| Review inventory function records | 613 |
| Documented/owned function records | 78 |
| Legacy-pending function records | 535 |
| Composition cases / linked operation IDs / distinct proof nodes | 26 / 31 / 28 |
| Runner manifest wall time | 155.42 s |
| Backend check wall time | 105.35 s |
| Native CLI launches / container starts | 572 / 3 |

Sources: `tests/unit.xml`, `tests/backend.xml`, `tests/model-selection.json`, `tests/integration.xml`, `tests/static.xml`, `tests/tooling.xml`, `tests/docs.xml`, `tests/review-inventory.json`, `composition.json`, `manifest.json`. Node counts are distinct from source functions and from semantic coverage. Native selected + omitted equals collected; retired is a subset of omitted. The existing source review inventory excludes retired and static/tooling tests by design. Documented does not mean reviewed. Do not sum layer durations as wall time.

Legacy proportions: 945/1078 unit nodes (87.7%) and 375/391 primary native nodes (95.9%). Prior module-count inventory is not equivalent to node counts. Fixture closure and cross-test imports remain to be collected reproducibly; no claims about full semantic coverage or all code having been audited.

## Current completion work — maintainer direction, 2026-12-09

The accepted scope is test clarity and architecture, not another sequence of
micro-optimizations. Issue #374 owns this completion work. S136 is archived;
I038 is integrated. I039 and research-only I040 are not prerequisites for
this review. Do not start a new performance experiment without evidence of
a specific redundant obligation or avoidable cost.

Use the current controlled architecture and verification guides as the
authoritative documents. Update them in place. Historical change records
remain history; do not create an additional root report or a parallel plan.

| Order | Work | Acceptance |
| --- | --- | --- |
| 1 | CI and test architecture | Explain actual trigger, selection, execution, evidence and publication paths using diagrams; link the owning code and exact configuration. |
| 2 | Test review | Inspect actual setup, action, assertions and VER links. Explain the distinct owner boundaries; simplify only demonstrated duplication. Use ordinary engineering English and explicit Given/When/Then descriptions. |
| 3 | Repository hygiene | Restore conservative branch cleanup using the existing shared policy; protect permanent refs, active work and unique history. Review root file responsibilities. |
| 4 | Acceptance | Full active qualification, compare actual case identities and evidence, report remaining unmapped obligations honestly. No new modeling step, no relaxed criteria. |

Initial source audit at S136: the retained review inventory contains 1065
test function records, of which 584 have the documented owner structure
and 481 are legacy-pending. 426 have no function description; 171
documented descriptions still contain the prohibited descriptive term
"native". These are source-review findings, not counts of failed tests.
The Box/Shell/Hole family is the first concrete review: its existing
functional criteria and assertions are the authority. Keep all test IDs,
case identities and expected behavior unless an explicitly reviewed
equivalent migration is recorded. Do not rename protocol fields or stable
IDs merely to improve wording.

### Reviewed case relocation

The Box adapter module previously contained four pattern cases unrelated to
rectangular-solid geometry. Move the unchanged pattern test and its helper
to `tests/integration/backend/solidcraft/test_adapter_pattern.py`. The
logical TEST-SOLPAT-COUNT-ONE-EDIT and its VER identity are unchanged.
All four original suffixes (False-linear, False-rectangular, True-linear,
True-rectangular) map to the same function and suffix in the new module.
The original Box geometry case stays in place. Scope remains primary.
The two scheduling weights are derived from the exact S136 permanent JUnit
report (0.506 s Box; 0.751 + 0.522 + 0.862 + 0.860 = 2.995 s Pattern).
This is an ownership correction, not a performance claim.

The documented Shell example already asserts its IR, body identity,
closed state and independent 22112 mm³ material volume. Link it to an
explicit verification criterion instead of leaving it diagnostic-only.
The Shell lineage criterion must distinguish a unique surviving split
face from an ambiguous split: the existing test intentionally accepts the
former and rejects the latter. No product behavior changes.

### Source owner migration — Box and Hole

The Box dimension matrix currently mixes public construction and direct IR
construction. Separate the two boundaries without reducing its 60 cases:
the existing API test and VER retain 30 public cases; 30 direct IR cases
receive TEST-BOX-IR-DIMENSIONS and VER-BOX-IR-DIMENSIONS. Each retains the
same dimension, invalid value, diagnostic code and phase. Direct IR inputs
use ParameterIR and LiteralIR rather than a frontend Parameter. The literal
Box intent case stays with the frontend test. Update the developer command
and direct specification query to reflect both owners.

The existing four Hole composition functions use public authoring and neutral
IR only: move the complete module to unit/frontend. The first five functions
of the flat Hole module inspect both authored intent and translated commands:
move them unchanged to integration/source/test_hole_translation.py. The last
two functions exercise HoleIR option validation; move them to unit/ir using
a direct ShapeIR(BoxIR(...)) receiver. Do not mix public construction into
these IR tests. Keep all existing markers, parameter values and assertions.
The VER owner fields follow their test source. No modeling behavior or CAD
scope changes.

Acceptance: compare the full baseline and candidate JUnit sets, allowing
only the documented file/layer moves and removal of the Box owner suffix
from each separated matrix. Verify the 30 API and 30 IR cases, four
composition cases, eight translation cases and six option cases.
The old Box owner-specific VER coverage is partitioned, not removed.
All remaining cases and their outcomes must agree.

### Parameter edit and sheet verification ownership

The current evidence has thirteen sheet verification records using the
generic backend-integration label instead of the actual SolidCraft owner.
Use the concrete owner already used by the remaining sheet criteria; do
not change test code or acceptance values.

The flat parameter-edit module has two command-translation cases built
from neutral IR and one direct IR cycle rejection. Move the first two
to unit/backend/test_parameter_edits.py and the third to
unit/ir/test_parameter_edit_cycle.py. Keep all three test IDs and
assertions. The existing VER-PARAM-SET-IR retains the two translation
cases and their neutral input observations. Give the cycle rejection its
own VER-PARAM-SET-CYCLE, linked to SPEC-PARAM-SET and owned by unit.ir.
No change to the modeling contract or runtime; the verification relationship
now identifies the source boundary that can independently reject a cycle.

Acceptance: identical case outcomes and counts after the three documented
path changes, unchanged sheet criteria and primary/Extended selection.
The two explicitly held Tube criteria remain unmapped: retirement is a
prior maintainer decision and is not changed by this ownership correction.

### Backend source and attachment ownership

Review the remaining flat tests of command serialization, attachment
translation, face selection and the execution ledger. These cases do not
require CAD. Move each function to the boundary it actually exercises:

| Former module in tests/unit | Destination |
| --- | --- |
| test_attachment.py; first function of test_native_attachment_plan.py | tests/integration/source/test_attachment_translation.py |
| second function of test_native_attachment_plan.py | tests/unit/backend/test_commands.py |
| test_specialized_translators.py | tests/unit/backend/test_translation.py |
| test_native_edge_adjacency.py | tests/unit/backend/test_native_edge_adjacency.py |
| test_shared_backend_execution.py | tests/unit/backend/test_shared_backend_execution.py |
| test_shared_backend_references.py | tests/integration/source/test_shared_backend_references.py |
| test_backend_core_contracts.py | tests/integration/source/test_backend_core_contracts.py |

Keep the function names and parameter suffixes. The direct backend tests
import Plane and ForgeError from their shared owners, not the public
frontend facade. Preserve public authoring and compatibility import
observations in source integration. Consolidate only the small attachment,
command and translation modules with the existing relevant owner; do not
add new helper layers or remove any assertion. Add concrete descriptions
of the existing behavior, without inventing formal VER relationships.

Acceptance: identical full case identities and outcomes after the stated
path moves and source-layer changes. No change in CAD scope, product code,
formal requirements, or archived evidence.

## Execution

Both chats resume independently with the agreed autonomous roughly 30-minute productive-work target, subject to session limits. Continue independent approved tasks while CI runs. At batch completion report actual evidence, work done, blockers, decisions, necessary vs avoidable waits and the next package. Do not wait merely because a PR exists or claim unattended work.
