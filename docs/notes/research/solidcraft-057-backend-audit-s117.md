# S117 — SolidCraft 0.57.0 backend audit (working record)

Refs #597, #611, #595. Status: source audit, not a qualified milestone.
Baseline: dev `7d4ecf5072b7d67d44a66e47c360e5e2aca70f67`, step0116.
The accepted S116 snapshot `516e7a0a8566bd3cfc1756946e321bea00ebd79c`
remains immutable. Native reference: tool.cad.reference/dev,
reference/solidcraft/versions/0.57.0 (SOURCE.md pins upstream 7e2995b7).
No production SCPF, model API, neutral IR, test oracle or runtime change
is proposed by this audit itself.

## 1. Baseline responsibilities and size

Counts exclude the terminal empty line. Line spans refer to the baseline,
not to suggested extraction sizes.

| Owner | Physical lines | Observed responsibility |
| --- | ---: | --- |
| backend.py | 2297 | Session, execution lifecycle, component and solid orchestration, sketch realization, bindings, inspection, export |
| backend.py:592–758 | 167 | Component owner realization, active owner validation, linked occurrences and placement |
| backend.py:1000–1610 | 611 | Solid plan execution and heterogeneous binding, observations, commits |
| backend.py:1862–2175 | 314 | Sketch creation, entity/constraint identity, construction, profile and face/datum validation |
| backend.py:2176–2244 | 69 | Sketch pattern realization and suppressed grid cells |
| translators/shape.py | 890 | IR lowering, copy/group planning, ownership validation |
| results.py | 476 | Native result and atomic transition contracts |
| edges.py | 364 | Exact/cardinal/generated/provenance edge selection |
| session.py | 29 | Native MCP session specialization |
| embedded_connector.py | 122 | Host-provided direct execution |

The source already has distinct command, translator, results, face, edge,
configuration, drawing, presentation and assembly ownership modules.
Do not replace these with a second parallel abstraction. The principal
problem is mixed operation responsibilities in one orchestration loop,
not the number of files or an arbitrary line-count threshold.

## 2. First priority: host policy must not enter guest execution (#611)

**Classification: SIMPLIFY / urgent compatibility repair.**

- connector.py imports os eagerly and reads CBPF_SOLIDCRAFT_ALLOWED_PATHS
  inside SolidCraftConnector.__init__. backend.py:66 imports that
  module even when an EmbeddedConnector is supplied. The embedded host
  must not need OS facilities merely to import the backend.
- core/transport.py already defers process-only imports to the native
  constructor/open path. Follow that separation rather than weakening
  the guest sandbox. Do not solve this by only moving the os import
  into the connector constructor.
- __main__.py:55–75 composes native or scripted execution. This is a
  suitable trusted host boundary for optional compatibility environment
  parsing, but only on the native branch.
- modules/build/src/forge_dev_tools/native_batch.py:43–74 sets a
  process-wide variable from runtime.yml. RuntimeBatch.command owns the
  actual Docker/CLI launch and already records the allowed paths. The
  managed runner has many direct callers (test fixtures, legacy native
  tests, model_probe.py and direct connector users). Migrating only
  tests/conftest.py would silently break those callers.
- The existing subprocess regression
  tests/unit/test_embedded_connector.py:97–129 blocks seven OS-facing
  adapter modules, but not os itself. Extend the witness to reject
  direct OS imports in the CBPF guest path, while accounting for
  ordinary CPython standard-library initialization. Keep actual
  RustPython/WASM execution as independent consumer qualification.
- Change 0266 records the native Linux font failure and the successful
  scoped probe using /usr/share/fonts. Preserve this independent native
  behavior and the same geometry oracles. An allow-path grant is
  general directory access, not a font-only or read-only grant.

Bounded design: native connector receives explicit trusted allowed_paths
(empty by default), translates them to startup flags and never reads
environment variables. Native CLI/CI/host composition owns configuration;
injected connectors do not accept guest-controlled filesystem grants.
Choose and verify one managed runner migration that covers direct callers
and preserves historical snapshot qualification. A host-side launch
adapter or explicit factory are candidates; do not introduce implicit
policy in geometry code, global monkeypatching, double-grants, or change
archived S115/S116 sources. Retain the native workspace grant.

Acceptance: default/explicit launch argv, host configuration isolation,
scripted no-OS execution, unchanged Linux Text2D/shell attachment
geometry and saved edits, full primary exact-head qualification,
permanent acceptance and immutable snapshot; Runtime #180 and Remote
#276 independently qualify the accepted successor. #611 is a separate
bounded repair, not permission for all subsequent refactoring.

## 3. Native registry reconciliation

The published commands.json contains 1028 commands in 0.54.1 and 1090
in 0.57.0: 62 additions, no ID removals (set comparison). This measures
registry entries, not CBPF operations or proven native equivalence.

| Area | Classification | Evidence / qualification obligation |
| --- | --- | --- |
| Exact Boolean / extrusion participants | KEEP; INVESTIGATE native alternatives | solid.extrude adds all_bodies_touched and new-component options. The former explicitly selects every touching body at each rebuild, not CBPF's explicit target contract. Preserve target isolation, multi-body ownership and unrelated-body witnesses. New-component extrusion must not replace component ownership planning without linked assembly proof. |
| Fillet, chamfer, semantic edges | KEEP / INVESTIGATE | solid.fillet describe currently documents point or body/index edge inputs. model.edges explicitly says indices change when a body rebuilds differently. named_selection.apply skips missing items; select.parallel_edges works on a straight seed edge. None establishes exact authored provenance. Earlier notes about native named-face boundary selection must be checked against upstream implementation; the published describe examined here does not establish that input. |
| Sheet metal edge, hem and path flange | KEEP | sheet.flange, sheet.hem and sheet.path_flange take geometric edge points; SheetRimName appears in the sheet.flange schema but is not a general authored-edge selector. #595 follows the audit; do not lower symbolic selectors to unqualified persistent indices. |
| Component linking | KEEP | component.set_link_parameters describes an externally design-linked component, not CBPF internal linked occurrences. Preserve owner-local identity and distinct placement verification. |
| Parameters, configurations, suppressed operations | KEEP / SIMPLIFY orchestration | backend.py:924–999 declares/edits parameters and dispatches configuration; 1380–1391 records initially suppressed extrusions. Preserve native history and saved/edit replay, not simply initial geometry. parameters.name_driven is new but not evidence of equivalent configuration semantics. |
| Pattern sources | INVESTIGATE native response identity | backend.py:1233–1244 binds feature and path inputs; 1428–1458 inspects native feature identity/name before recording consumers. Review response schema and actual wire results before deleting any inspect call. Composed cut source identity is not interchangeable with body identity. |
| Sketch patterns and constraints | SIMPLIFY responsibility | backend.py:1905–2055 handles entities, constraints, text and generated identity; 2056–2175 validates the finished sketch, exact attachment, datum and profiles. Separate coherent sketch realization from solid orchestration; preserve actual observed curve IDs, construction flags, solved status, and exact profile membership. New sketch.group commands do not prove semantic equivalence. |
| Primitives, revolve, loft, hole, plastic | KEEP / SIMPLIFY dispatch | backend.py:1116–1132 and 1182–1232 bind specialized support, datum, sketch and section inputs. Existing native command classes remain owners of wire parameters. Changed solid.hole/cone/loft schemas are review leads, not grounds for replacing working geometry. |
| Shell, generated faces, join provenance | KEEP | backend.py:1066–1093, 1245–1353 and 1397–1427 collect demanded before/after topology. results.py validates native transitions. Only eliminate observations proven redundant for the same owner, feature, and state. |
| Drawing and presentation | KEEP | Separate drawing/presentation modules already exist; 0.57.0 adds drawing objects, GD&T and changed view schemas. Do not expand authoring API in this audit. Preserve S115 tangent-edge and saved-view qualification. |
| Export, inspection and transport | KEEP / INVESTIGATE | New file.verify_export and inspection commands are candidates for separately approved export verification; they do not replace measured geometry or actual artifacts. Shared line transport remains independent of CAD commands; #611 removes host policy coupling. |

Sources: both versioned commands.json files and 0.57.0 describe files
solid.extrude.json, solid.fillet.json, model.edges.json,
solid.pattern.rectangular.json, sheet.flange.json, timeline.inspect.json.
Schema facts are not native execution results.

## 4. Proposed execution boundaries (design only)

The coordinator should retain session lifetime, preflight, ordered operation
scheduling, atomic result commit and publication. Reuse existing
BodyExecution and results.validate_transition rather than introduce another
body/feature store.

The 611-line solid loop has identifiable phases:

1. Demand discovery and operation planning (1015–1052): compute which
   prior body, feature, join and named source must be observed.
2. Resolve and bind operation-local inputs (1053–1379): dispatch coherent
   sketch-based, edge-modifier, sheet, hole and attachment handling.
3. Execute exactly once or record explicitly suppressed history
   (1380–1391).
4. Observe required feature/topology results (1397–1475).
5. Validate atomic transition and owner, then publish bindings
   (1476–1588); retain final owner and suppressed-feature checks (1589+).

First refactoring candidate after the urgent compatibility correction:
extract only one coherent operation family and its existing observation
contract. Use the existing command and result types; do not create a
generic manager or duplicate selector algorithms. Characterize with
unchanged test node IDs, request/response order, saved geometry and
negative/ambiguous ownership tests. Then assess sketch realization as a
cohesive module. Do not combine feature refactoring with new sheet-edge API.

## 5. Measurement and acceptance plan

Baseline wire lead from the #597 comment (accepted S116 evidence
6679dab1): composed_cut_pattern has 28 initial tools/call requests,
including eight timeline.inspect calls across four composed sources.
Reopen has 22 calls, including twelve parameter edits and four face
observations. These are reported observations, not newly reproduced in
this audit. Inspect actual traces and identity response fields before
claiming removable calls. Measure the same model, lifecycle state,
runtime, commands, geometry and independent oracle before/after.

Remaining audit work:
- Enumerate all actual command emissions, typed command and translator
  mappings against the 0.57.0 describe registry, including result
  schemas; distinguish unused new capabilities from regressions.
- Record complete per-module size/complexity baseline and representative
  measured MCP calls and duration by operation and saved/edit state.
- Confirm native alternatives with bounded witnesses, classify each as
  KEEP, NATIVE, SIMPLIFY, INVESTIGATE or REMOVE, and document tradeoffs.
- Prioritize separate approved implementation slices. No architecture
  redesign or removal of validation based on size alone.
- Reconcile with #611, #374 and accepted-step publication before
  changing step.txt. This document does not qualify S117.

## 6. Explicit historical workaround register (follow-up)

Maintainer requested that the audit actively identify obsolete workarounds,
not just move code into smaller modules. Distinguish a removable workaround
from independent verification, backend adaptation and intentional public
semantics. The following candidates are based on pinned S116 source and
the published 0.54.1/0.57.0 describe files; no removal is qualified yet.

| Candidate and source | Assessment | Required proof |
| --- | --- | --- |
| Native path policy in connector.py | SIMPLIFY, priority #611. The OS import and environment lookup are avoidable backend coupling; the scoped Linux font grant itself is still needed on the observed runtime. | Explicit trusted configuration, embedded import/execute, unchanged font cases. |
| Feature name lookups, backend.py:1428–1458 | REMOVE candidate. solid.cylinder, solid.cone, solid.extrude and solid.mirror describe outputs require both feature and name in BOTH 0.54.1 and 0.57.0. solid.pattern.rectangular solid-result branch has the same contract (occurrence branch is different). The extra timeline.inspect to recover name may be redundant; the opportunity predates the upgrade. | Compare actual mutation response name/id with independent timeline inspection, including generated names, duplicate owner-local names, saved edits and composed source binding. Keep inspection when it verifies other fields or when the applicable response does not establish the contract. |
| Global native timeline name refresh, backend.py:1783–1820 | SIMPLIFY candidate. Repeated document.inspect on owner entry/collision may be avoidable by tracking observed native names from all feature-creating responses. Not established that the underlying global namespace restriction is gone. | Test repeated authored names, implicit native defaults, collisions, sketch names, assembly and saved reopen. Keep namespace/owner correctness. |
| Temporary mirror labels, translators/shape.py:613–619 and backend.py:1474–1476 | INVESTIGATE. solid.mirror still documents copy or join; neither version exposes a remove-original flag. Do not delete the mirror/remove sequence simply because it looks awkward. | Same mirrored-only body identity, no original body, parameter edit, owner and feature history. |
| Sketch-grid suppression via construction toggle, backend.py:2217–2237, sketch_grid.py | KEEP for now. 0.57.0 solid.pattern.rectangular adds skip/skip_members but sketch.pattern.rectangular inputs are unchanged and have no corresponding skip field. Moving suppression to a solid pattern would change the one-sketch/one-extrusion contract. | Only revisit if an equivalent native sketch operation exists; verify grid membership, seed rules, edit and one extrusion. |
| Detached tool creation, translators/booleans.py:175–215 | NATIVE already used for a qualified subset: direct multi-region cut and grouped join avoid temporary bodies. Investigate remaining combine/tool branches individually; all_bodies_touched is not equivalent to exact explicit participants. | Preserve source grouping, target isolation, names, copy dependencies, and topology. |
| Face, shell and join topology observations | KEEP until independently disproved redundant. model.edges indices are explicitly rebuild-dependent; named_selection.apply may skip missing items. | Exact semantic provenance, ambiguous selection rejection, saved/rebuilt geometry. |

Do not count defensive schema or geometry checks as removable workarounds
without proof. In particular, keep the current independent tests when
removing redundant production wire requests. Measure actual call reduction
and elapsed time on the same initial and saved/edit states. The next
high-value wire investigation after #611 is direct mutation response
identity; the schema comparison gives a concrete testable hypothesis
but no observed speedup or qualified deletion.

## 7. Measured response identity redundancy in accepted S116

Read the immutable published evidence at build commit `6679dab1`,
`step0116/examples/<case>/session.json`. Correlate requests and
responses by JSON-RPC ID; count only tools/call requests. An immediate
identity-match candidate has a numeric timeline.inspect feature
argument equal to the immediately preceding mutation's response
feature, with the same returned name and inspected ID. This is a
deliberate conservative sample, not the complete regression inventory.

| Initial session | Tool calls | timeline.inspect | Immediate ID + name matches |
| --- | ---: | ---: | ---: |
| composed_cut_pattern | 28 | 8 | 8 |
| shape_pattern_feature | 10 | 1 | 1 |
| component_configuration | 28 | 3 | 2 |
| native_configuration_combined | 28 | 1 | 1 |
| public_configuration | 17 | 2 | 1 |
| sheet_pattern_initial_absence | 21 | 2 | 0 |
| sheet_pattern_suppression_saved_edits | 32 | 5 | 1 |
| pattern_one_rectangular_True | 9 | 2 | 2 |
| native_hub75_revolve_pattern_locator | 19 | 1 | 1 |
| sheet_cut_pattern_fold_saved_edits | 25 | 1 | 1 |
| Other ten initial sessions (listed below) | 186 | 0 | 0 |
| **Total** | **403** | **26** | **18** |

Other ten: owner_local_feature_names, owner_local_body_names_extrude,
owner_local_body_names_mirror, named_operation_fillet,
named_operation_chamfer, body_name_named_extrusion,
dependent_mirror_removal, plastic_boss_shell_face, contour_copy_mirror,
shape_pattern_path.

All 18 matches have the same native ID/name without any intervening
operation. The composed source alone could lose 8 of 28 initial calls
(28.6% fewer requests); across this sample the upper bound is 18 of
403 (4.5%). These are trace-derived candidates, not achieved reductions
or speedups. Keep the eight other inspections: they follow different
operations or inspect by name, and configuration/absence/rebuild checks
use state beyond the initial mutation identity. In particular,
configuration.py checks name-to-ID correspondence and suppression,
which a creation response cannot substitute for.

Next bounded proposal: replace the immediate name-recovery lookup in
backend.py only where the actual native mutation contract returns
both identity and nonempty name. Confirm all affected mutation kinds
and existing scripted response fixtures, then preserve exact binding
and transition validation. Do not mix this change into the urgent
host path policy qualification unless separately approved. Require the
same geometry, exact native pattern source names, repeated owner-local
names, saved edits, and no weakened assertions. Measure actual wire
counts and elapsed time after qualification.
