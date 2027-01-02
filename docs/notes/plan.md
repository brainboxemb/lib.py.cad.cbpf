# CBPF development plan

This is the authoritative execution-order plan on dev, not a normative product contract. For an explicitly
selected experimental track, consult that track's plan and handoff instead.
Main is a stable release snapshot, not an independently maintained live plan.
Inspect live GitHub issues, PRs and accepted evidence before acting.

## Active S0201 — Test execution efficiency

[CR 0484](../dhf/changes/0484-s201-test-execution-efficiency.md), #1216.
Reduce repeated CAD work while preserving independent geometry, meaningful
saved-state checks and exact full acceptance. Use focused tests during
development. Target 120 seconds for fresh full PR verification; keep
S0200 immutable. No product API or model migration.

## Accepted S0200 — Geometry-independent extrusion taper

DEV `6d2b76301`. Permanent and Extended passed; archive workflow 53315590147 passed.

[CR 0483](../dhf/changes/0483-s200-sketch-taper.md), #450. Remove taper-only profile restrictions from the shared extrusion operation; preserve existing extent and result contracts.

## Accepted S0199 — Original profile edge groups

DEV `b42ac80d`, snapshot `d512c0c8`. Permanent and Extended passed.

[CR 0482](../dhf/changes/0482-s199-original-profile-groups.md), #1205.
Use original entity references for cap rims and shared side boundaries.
The catalog bore corner difference is tracked separately in catalog #694.

## Accepted S0198 — End rims of named sketch joins

DEV `8655ec50`, snapshot `ca1e2b131`. Permanent and Extended passed.

[CR 0481](../dhf/changes/0481-s198-joined-extrusion-rims.md), #1205.
Select exposed pad and patterned rib ends through the named operation.

## Accepted S0197 — Original and mirrored cut rims

DEV `50930c5d`, snapshot `43352418`. Permanent and Extended passed.

[CR 0480](../dhf/changes/0480-s197-repeated-cut-rims.md), first bounded
part of #1205. Extend the existing operation selector explicitly for
mirrored cut rims; retain the other semantic edge requirements as follow-up.

## Accepted S0196 — Repeat positioned applied sketch extrusions

[CR 0479](../dhf/changes/0479-s196-applied-extrusion-repeat.md), #1206.
Remove the need for an auxiliary start plane in the clamp seam mirror.
Accepted DEV `d244c15a`, snapshot `15a52fa9`. Permanent and Extended passed.
Semantic edge selection #1205 is the active next work package.

## Active S0195 — Apply a patterned sketch

[CR 0478](../dhf/changes/0478-s195-patterned-sketch-boolean.md), #1203.
Apply the complete detached patterned sketch in one finite join or cut.
Independent multi-body creation remains #1202.

## Active S0194 — Join a complete detached sketch

[CR 0477](../dhf/changes/0477-s194-multi-profile-join.md), #440. Correct
ordinary finite multi-region join lowering for the Split Clamp Block.
Standalone multiple-body extrusion remains a distinct follow-up.

## Active S0193 — ISO 7200 drawing title block

[CR 0476](../dhf/changes/0476-s193-iso7200.md), #1197.
Restore the full named title cells needed by the three existing catalog
drawings through explicit ISO 7200 selection. Preserve default and compact
behavior. Verify S0192 archive before accepting this step.

## Active S0192 — Complete join/cut feature mirror

[CR 0475](../dhf/changes/0475-s192-join-cut-mirror.md), #475.
The exact clevis feature group passes a direct SolidCraft probe on 0.79.
Remove the remaining receiver-history/consuming-span restriction for the
measured complete group; keep the API and independent model checks.
Drawing ISO 7200 selection (#1197) remains a separate change.

## Accepted S0191 — Assembly compatibility

[CR 0474](../dhf/changes/0474-s191-assembly-effects.md), issue #1191.
Accepted DEV `f4637acb`, immutable snapshot `a83e4ca6`. Full released-tag
verification and Extended passed. Both actual assembly consumers passed on
0.79. [Completion review](../dhf/history/reviews/step0191-assembly-effects.md).
Drawing ISO 7200 selection (#1197) and the clevis group mirror (#475) are
separate remaining catalog blockers; coordinate the next numbered change
with the modeling workstream.

## Accepted S0190 — Sweep, Pipe and Coil

[CR 0473](../dhf/changes/0473-s190-profile-path.md) added Sketch.sweep,
Sketch.pipe, Coil and Sketch.coil on DEV `c1e59026`. Permanent and
Extended verification passed. Snapshot `92a397a5` matches the accepted
tree. See the [completion review](../dhf/history/reviews/step0190-profile-path.md).

Sketch Offset is the proposed next modeling topic, followed by
associative construction references. Define the scope before allocating
another step. Track the independent [catalog assembly regression](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1191)
before adopting this runtime in the catalog.

## Accepted S0189 — SolidCraft 0.77.0 compatibility

[CR 0472](../dhf/changes/0472-s189-solidcraft-077.md) merged at `026cba2b`.
Primary and Extended passed. Snapshot `e062dc4f` matches DEV exactly.
[Completion review](../dhf/history/reviews/step0189-solidcraft-077.md).
Use this runtime for [S0190](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1190)
Sweep, Pipe and Coil. MAIN promotion remains a separate decision.

## Release recovery — 2026-12-26

Rollback under CR 0466 accepted on MAIN and DEV at `b2411b5f`.
S186 applied pattern replay (CR 0467) accepted on DEV `5e0a0f4f`,
permanent qualification 51924852687, immutable snapshot `c24293ff`;
Extended 51925948201 passed. The v0.2.1 release is withdrawn and its
historical tag is not reusable. S185 remains unchanged. The replacement
[v0.2.2](https://github.com/brainboxemb/lib.py.cad.cbpf/releases/tag/v0.2.2)
was published on 26 December from MAIN `824feb8d` under CR 0468.
The [S186 review](../dhf/history/reviews/step0186-applied-pattern-replay.md)
records the recovered step.

## Accepted S187 — applied operation composition

CR 0469 / #1178 merged to DEV `0df6ee61` on 27 December.
[Completion review](../dhf/history/reviews/step0187-applied-operation-composition.md).
Patterns and feature mirrors now share geometry-independent source
admission and SolidCraft feature-span validation. The measured Loft
rows, dependent box/extrusion groups and consuming cut-row mirror
pass. S187 has its own immutable snapshot `a5c39605`; MAIN remains
S186/v0.2.2.

Keep #475 open for the remaining bounded work: the exact #988
clamp consumer, general symbolic primitive placement and shell
face correspondence. The existing cylinder placement and shell
restrictions remain with their respective owners; no further
functional change is authorized by this completion record. Any
subsequent change of observable CAD behavior needs a new step.

## Accepted S188 — SolidCraft 0.74.0 compatibility

CR 0470 / #1181 upgraded DEV to SolidCraft 0.74.0 and immutable
Docker runtime v0.3.16. [PR #1182](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1182)
merged at `c5e52d37` on 27 December. The full primary and Extended
qualification passed, with all 4,303 functional test identities
retained and no product code change. Snapshot `0c9e5b2d` is immutable.
[Completion review](../dhf/history/reviews/step0188-solidcraft-074.md).

The maintainer authorized joint stable promotion and package release
v0.2.3 on 27 December under [CR 0471](../dhf/changes/0471-release-0-2-3.md).
The release is subject to exact permanent MAIN acceptance and package
publication. No new modeling feature
or change to the catalog is part of the runtime upgrade. Later
simplification and composition work must use the accepted 0.74.0
runtime and retain the established geometry/identity contracts.
The earlier instruction below to defer a runtime upgrade is
superseded by this specific maintainer-approved S188.

## Active priority — functional input and object-model consistency (2026-12-15)

The maintainer confirmed the architecture-first priority after the renewed
S176 audit (#1098) and the reassignment of S177. This section supersedes
earlier automatic progression into P4 feature coverage. Historical
accepted steps and existing qualification evidence remain unchanged.

### Implementation phase — completed input review (2026-12-16)

The maintainer clarified that consistent functionality, not shared code
alone, is the objective. Resume the original #947/#948 input specification:
the [SolidCraft capability matrix](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/160d7527d1385fab51b2b115b8295188035777cb/docs/notes/research/solidcraft-capability-matrix-s140.md),
[command comparison](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/160d7527d1385fab51b2b115b8295188035777cb/docs/notes/research/solidcraft-command-comparison-s140.md)
and [detailed composition matrix](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/160d7527d1385fab51b2b115b8295188035777cb/docs/notes/research/solidcraft-composition-coverage-s140.md)
are controlling design inputs, not merely historical discovery links.
The [S178 reconciliation](research/solidcraft-input-matrix-reconciliation-s178.md)
covers the 41 original scenarios and 30 detailed composition rows with
exact accepted evidence references, remaining gaps and the source-level
signed-spacing counterexample. The subsequent [audit #1106](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1106)
completed initial review of the 377 candidate commands and identified
the existing consistency corrections; [research #1107](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1107)
retains the independent measured counterexamples. Preserve the detailed
[audit revision](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/71216210cf6db52f4c117e7ad00c58a73ecfb252/docs/notes/research)
and the executed research revisions `32af0ce5399ba1179528819e5e01f48f4f78b44a`
(run 49643257105) and `127d4d1f3d7e77bf95c0692f8d19b8f07aaf86fd`
(run 49735906766). Retain failed evidence; do not integrate the research
branch's deliberately failing tests. The 0.65.0 delta is parked as research,
not an implementation or qualification baseline. This is not a claim
of complete upstream feature coverage.

The maintainer clarified that the inventory phase is complete. Execute
the known corrections rather than restart the audit: finish R4/S179,
then the bounded R5 Move, rigid datum and applied-operation planning
corrections, then one closing verification against the original findings.
Trace only the relevant existing command contracts and their independent
acceptance evidence in each implementation. Keep the original matrix as
the test input; distinguish semantic/ownership constraints and measured
backend limits from arbitrary historical restrictions. Do not schedule
optional coverage or a SolidCraft upgrade. Preserve accepted S177/S178
source and evidence.

**S179 and S180 are accepted and archived.** S179 #1103 merged at
`0d7f720ce1418671b4924a380e41612ee7a07965`, permanent 49741309881,
exact snapshot `929b8be7a2007e39577f297f9f964409166e1a10`.
S180 #1108 merged at `30c25f2f85e967483903d9564f75a2e85afe4b3c`,
permanent 49745636036, exact snapshot
`394bbe8a18ffc9afa9f3d2b629b65e8eb5b18efe`.
Both permanent manifests and matching source/archive trees were verified.
Closing verification #1109 adds eight signed Sketch replay/profile cases
without changing the product or milestone. Full draft 49746610182 and
fresh Ready 49749672300 passed (918 SolidCraft cases, including all eight
new cases). Merged DEV `588815c1124291a36c5565bcba1ba570a7e0d726`
has the exact tested tree `4fd4195c3a67d89895c921307a7237a5778050fc`.
Permanent follow-up run 49751609359 passed fresh qualification (419.8 s;
2485 unit, 504 source integration, 539 tooling, seven architecture and
918 SolidCraft cases). Current evidence `56988a8720a5770040fd6c435d4da02e44bfa21f`
under `current/step0180/manifest.json` identifies the exact merged source
and all five passed gates. The immutable S180 snapshot remains unchanged.
The bounded R1–R5 architecture audit is closed; no second audit step.

### Object-model audit closure

Change 0455 is implemented and accepted through PR #1133 (DEV
`7e9606cf`) and the reviewed MAIN promotion #1149. MAIN and DEV were
synchronized at `da04c1bc`, with fresh permanent product and module
verification on both lanes. See the [completion review](../dhf/history/reviews/change0455-model-construction.md).
The ordinary integration does not allocate S186 or replace the immutable
S185 snapshot. S186 and S187 were accepted separately, as recorded below.

Use the [current S176 audit](research/object-model-audit-s176.md) and
issue #947, not a feature checklist or a new architecture program.
The following table is the active finding-level progress record.

| Finding | Status | Accepted source and independent exit evidence | Remaining explicit bounds |
| --- | --- | --- | --- |
| R1 — Repeated continuation policy | Closed — S177 | At S180, frontend scalar guard, neutral material ownership and SolidCraft planning still consult `RestrictedMaterial.accepts(MaterialUse)` in `ir/operations/history.py`. S177 tests `test_frontend_consults_shared_continuation_policy`, `test_owner_and_planner_consult_shared_continuation_policy` and `test_existing_neutral_continuation_and_plan_agree`. Permanent 49589846781. | Ownership/exclusivity and command metadata checks remain separate. Existing Scale and retained Split continuation limits remain; no arbitrary Boolean operand admission. |
| R2 — Asymmetric material result keys | Closed — S177 | `PlannedCommand.target/tool/fixed_targets` use `ResultKey`; `BodyExecution.operand/fixed_operands` resolve exact keys through the ledger. `test_exact_operand_keys_do_not_flatten_roles` and `test_exact_fixed_keys_share_scalar_resolution`. Permanent 49589846781. | The legacy list inspection route rejects roles. Role-valued tool/fixed combinations are not newly qualified; neutral role serialization remains bounded. |
| R3 — Component/Occurrence placement | Closed — S178 | Both concrete classes inherit the same `_Placement` operations; `test_placement_methods_have_one_implementation`, `test_shared_placement_preserves_action_and_reference_identity`, and exact child/joint endpoint tests. Permanent 49599187217. | Definition configuration and feature lookup remain distinct. Managed linked/nested patterns are not supported by the measured backend path (#1033); other root pattern limits are current qualified scope. |
| R4 — Common pattern quantity semantics | Closed — S179 and #1109 | `ir/pattern_quantities.py` owns count, pitch, grid indices, original location and physical reversal. Shared `rectangular_row_fields` preserves domain wire fields. Cross-domain quantity/seed tests and saved body/applied/occurrence edits passed permanent 49741309881. #1109 full draft 49746610182 adds the remaining signed Sketch replay/profile evidence. | Positive extent is the existing upstream requirement; positive path spacing and the 500 solid count ceiling are current CBPF scope, not established upstream limits. Sketch circular expression count one is refused by the measured backend; body and sketch literal count-one probes passed. Sketch omission does not persist across retirement of a curve slot. Occurrence extent and extra distance modes not added. |
| R5 — Residual planner/reference duplication | Closed — S180 | Shared `_requires_ordered_literal_move`, `_move_partition`, `_rigid_datum_operation` and `has_applied_feature_targets`. Sixteen new unit cases include both Move authoring paths, exact retained side, rigid datum coordinates and applied span target/tool checks. Permanent 49745636036. | Exact source eligibility, unsupported symbolic datum angles and separately validated consuming exceptions retained. No generalized topology or dispatcher rewrite. |
| R6 — Common solid producer and source identity (missed in original audit) | Closed — S185 | Change 0454 and [completion review](../dhf/history/reviews/step0185-semantic-revolved-edges.md): common OperationIR/OperationCollection, exact operands, shared source and receiver paths, command-owned material semantics and static removal regressions. Permanent 50474387794 at 65c25d96 passed 4,744 primary cases; exact snapshot 3177c3db. Catalog diagnostic 50471002480 passed nominal Standard/Luxury and 12 Standard saved edits. | Loft multi-section mapping, partial/interrupted rings, arbitrary copy/mirror/scale bindings and unqualified generated topology remain separate capabilities. Luxury upper-grip saved replay and permanent catalog adoption remain open. |

The [current Change 0454](../dhf/changes/0454-semantic-revolved-edges.md)
separates the architecture decision, known impact, remaining review
and acceptance from the preserved chronological development record.
The [S185 source ownership inventory](planning/s185-source-ownership-inventory.md)
records the source baseline and method-level evidence. The bounded test design and efficiency review is complete. Library contract
tests and the catalog diagnostic are separate. The method-level impact
review is reconciled for Ready; do not infer acceptance from the original
declaration inventory alone.

S185 is accepted on DEV `65c25d96600187ce6a81e39b4b70af350705b545`. Ready 50471787020 and permanent [50474387794](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50474387794) passed all five primary gates (4,744 cases, including 971 SolidCraft cases, plus API evidence); exact snapshot `3177c3db440c8f46563b26f11a132bf37f90311f` matches source tree eb8a4227. Extended 50475106507 passed four cases. The [completion review](../dhf/history/reviews/step0185-semantic-revolved-edges.md) reconciles R6 source impact, independent catalog diagnostic and historical performance: 360.8 s archived qualification, 280.6 s CAD, four workers and 1,061 launches. R1–R6 are closed within their recorded scopes. The 180 s objective and permanent catalog pin adoption remain open. No new architecture program.

The [SolidCraft 0.61.0–0.67.1 source review](research/solidcraft-0671-s185-delta.md)
identifies future simplification opportunities; S185 retains 0.61.0.

S177 resolved repeated continuation and asymmetric exact material
binding in the existing implementation; see the
[accepted S177 review](../dhf/history/reviews/step0177-shared-operation-result-contracts.md).
S178 shared existing placement methods; see the
[accepted S178 review](../dhf/history/reviews/step0178-shared-occurrence-placement.md).
These are accepted internal corrections, not closure of all original
functional input obligations. R1–R3 are closed against their original findings.
S179 shares neutral pattern quantities and corrects existing signed pitch
and original omission consistency; see the
[accepted S179 review](../dhf/history/reviews/step0179-shared-pattern-quantities.md).
S180 shares the three bounded Move, rigid datum and applied span rules;
see the [accepted S180 review](../dhf/history/reviews/step0180-shared-move-datum-applied-feature-rules.md).
R4 and R5 are closed within the recorded scope. This is not complete
functional coverage. Independent
branch implementation may start after the preceding step is merged;
acceptance and publication must remain serialized. Apply the
[audit closure rule](../dhf/architecture/development-policy.md#audit-closure-and-roadmap-transition)
to every step and update this table with exact accepted source/evidence.
Do not proceed to optional features merely because a numbered step
has been accepted. Any deferral of an unresolved architecture finding
requires an explicit roadmap decision, with the remaining risk visible.

Parked: #1097, former S177 distance-mode candidate; preserve its source
and #1096 research without an active milestone number. Additional
distance options, extrusion extents and advanced feature coverage retain
their research/backlog status. A new capability is a witness only when
the current architecture contract cannot be proven with existing
functionality. Do not expand an already approved correction silently.

## Functional roadmap transition — 2026-12-16

The maintainer accepted the direction to return to functional prioritization
after the architecture corrections. Do not start another general audit
or architecture program. Keep #947/#948 and the original 0.61.0 input
matrix as the controlling functional specification. The 377-ID review
is an inventory, not a coverage percentage. Existing R1–R5 shared owners
and independent regression evidence are constraints on each feature change.

The following order is the maintainer-accepted functional direction;
only the previously approved one-direction contract is allocated first.
Other rows do not approve new public signatures or step numbers. Resume previously
approved bounded contracts after their scope, dependency and exact DEV
base are reconciled. Record new behavior and concrete step acceptance
criteria in the existing change-first process.

| Order | Work package | Reason and boundary |
| --- | --- | --- |
| 1 | P4 — remaining one-direction distance choices | Previously approved Shape/Sketch contract (#1097), already designed and directly measured on SolidCraft 0.61.0 (#1096, 60 cases). Reconcile the parked candidate with the S179/S180 shared owners before implementation. Preserve signed count-spacing and seed validation; no rectangular two-axis or occurrence API expansion in this slice. |
| 2 | P4 — independent two-axis distance modes | Direct mixed-grid and saved-edit evidence in #1096; requires a separately reviewed public contract after the one-axis implementation. Reuse its station and binding semantics; do not infer uniform pitch for a nonuniform grid. |
| 3 | P4 — independent extrusion extents | #1096 measured independent symbolic finite sides, mixed finite/through-all on an explicit target and zero-initial finite expressions. Review public spelling and exact target scope separately; no dynamic participant or To Next claim. |
| 4 | P2/P5 — public sketch constraints, associative references and feature coverage | Internal S147–S153 is accepted; public related-sketch authoring is not complete. Prioritize existing measured or consumer-needed contracts; use #948 designs, connected fillet and sheet/projection evidence without revisiting internal P2. |
| 5 | P3 remaining functional compositions and P5/P6 domains | Retain #1030/#1032/#1033 and measured scaled Boolean operands as explicit functional/backend questions; select according to consumer need and actual SolidCraft capability. Remaining modeling domains require scope review. No unconditional implementation promise. |

For the first proposed slice, keep these existing approved call forms:

| Existing or proposed form | Initial physical stations, mm |
| --- | --- |
| `linear_pattern(count=4, spacing=30)` | 0, 30, 60, 90 |
| `linear_pattern(count=4, extent=90)` | 0, 30, 60, 90 |
| `linear_pattern(count=5, spacing_list=[10, 20, 30])` | 0, 10, 30, 60, 70 |
| `linear_pattern(spacing=30, extent=80)` | 0, 30, 60 |
| `linear_pattern(spacing=30, extent=80, copy_at_end=True)` | 0, 30, 60, 80 |

Use the same applicable Shape and Sketch distance meanings. S181 has accepted the one-direction modes. The earlier conditional
approval applies to those one-direction forms, not to additional public
options. Preserve research #1096 and the former S177 candidate #1097
without reviving its superseded milestone number.

Current design reconciliation is in the
[linear distance continuation review](planning/p4-linear-distance-continuation-s180.md).
S181 is accepted and archived; see the [S181 review](../dhf/history/reviews/step0181-linear-distance-modes.md). The maintainer's continuation of the presented design on 2026-12-16 authorizes the bounded two-direction distance contract in [the rectangular design](planning/p4-two-direction-distance-contract.md). Allocate S182 to this extension; retain the distinct measured Sketch construction and applied omission semantics. No extrusion, occurrence, runtime or MAIN expansion.

S182 is accepted and archived. Permanent primary qualification 49772872640 passed all five gates; accepted DEV 8794bff5 and snapshot 4408399e have no changed files. See the [S182 completion review](../dhf/history/reviews/step0182-rectangular-distance-modes.md) for functional examples, measured behavior, exact acceptance evidence and execution interruptions. The maintainer approved the S183 extrusion extent API on 2026-12-16 at 11:40 UTC. [Change 0452](../dhf/changes/0452-independent-extrusion-extents.md) is accepted on DEV ef0fb26c. Permanent qualification 49806091904 passed all five gates; evidence 69bebb5b and snapshot 4889fe35 are verified against the accepted source. Extended 49807411203 passed four cases. See the [S183 completion review](../dhf/history/reviews/step0183-independent-extrusion-extents.md). Public sketch relations (#1115), associative references (#1118) and sweep/pipe/coil (#1119) remain separately prepared, unallocated candidates.

## Consumer-led priority correction — 2026-12-16

Maintainer direction at 15:28 UTC: park public sketch-relation authoring
(#1115). Python already expresses dimensions, placement and dependencies
directly; no current consumer limitation has been presented that justifies
exposing a second constraint-driven authoring style now. Retain the accepted
S147–S153 internals, all regression evidence, and the draft design. Do not
allocate S184 to this work or implement its proposed API.

The previous functional order above is historical planning, not the current
priority queue. The original matrix #948/#1106 remains the capability
inventory; missing upstream commands are not by themselves a priority.
Preserve existing architecture and one-to-one semantic contracts.

The following triage is proposed, not new implementation authorization.
First verify that historical consumer issues are still reproducible on
current accepted CBPF and the actual catalog source, without changing
catalog geometry or dependencies. Separate wrong geometry, genuinely missing
geometry and authoring conveniences.

| Priority class | Existing evidence / candidate | Disposition |
| --- | --- | --- |
| Correctness of existing operations | #1055 NRK mixed Path2D saved width edit reported 38.8047 mm³ volume deficit despite correct slot walls | Reconcile current source and reproduce a minimal witness; determine library vs engine vs consumer before fixing. |
| Concrete manufacturing capability | #1034 CNC dogbone reliefs (NRK), #1082 support-free FDM pockets (maintainer request), #967 blind drill points | Review actual current consumer needs and existing upstream support; present useful coherent packages before allocating a step. |
| Existing operations and composition | #968/#972 named revolved edges, #975 grouped cut/fillet pattern, #988 applied loft repetition, #999 selective draft | Historical consumer reports, not verified current blockers. Check whether accepted S147–S183 behavior or changed consumer requirements already resolve them. |
| Text and model input | #1029 actual ink sizing/centering, #985 character input | Retain consumer evidence; distinguish geometry correctness from source rebuild or saved-model parameter capability. |
| Engine-limited persistence | #1030 logical pattern member, #1032 changing participants, #1033 linked occurrence repetition | Keep measured limitations visible. No new architecture or speculative workaround; revisit when required and engine capability is established. |
| Optional new authoring and geometry | #1115 sketch relations; #1118 associative references; #1119 sweep/pipe/coil | #1115 explicitly parked. Other designs remain unallocated review candidates; neither is automatically next, and no new public API or implementation is approved. A missing geometry operation may justify priority when an actual use case is identified. |

The initial catalog issue inspection also found that the historical
plastic enclosure in-plane association request (catalog #51) is explicitly
deferred after acceptance of fixed XY behavior. Do not promote it into a
current blocker. Current open MFT modeling requests are largely geometry
design and fit questions; do not infer missing library features merely
from an unfinished model.

Do not launch a second audit of all commands or a new architecture
program. Use the existing concrete evidence and current consumers to
select the next substantive functional package. S184 remains unallocated
until its actual value and scope are reviewed. No runtime, MAIN, existing
snapshot, or production source change in this roadmap correction.

### Maintainer-selected next functional packages — 15:31 UTC

The maintainer selects blind-hole drill points (#967) as the first
practical extension, and identifies named revolved-edge selection
(#968/#972), selected-face Draft (#999) and Sweep/Pipe/Coil (#1119)
as valuable. Public sketch relations remain parked.

The maintainer approved the public drill-point API at 15:44 UTC.
S184 blind-hole drill points (Change 0453, #1126) is accepted on DEV
f902da01, permanent 50003789148, archive eda3921b verified, Extended
50004938551 passed. [Completion review](../dhf/history/reviews/step0184-blind-hole-drill-points.md).
S185 semantic revolved edges and R6 common producer/source identity
(Change 0454 / #1128) are accepted and archived. S186 applied pattern replay (CR 0467 / #475) is accepted and archived
after restoration of S185 under [CR 0466](../dhf/changes/0466-restore-s0185-boundary.md).
S187 geometry-independent applied operation composition (CR 0469) is
accepted and archived; see the completion review above.
Sweep/Pipe/Coil is deferred to the next available functional step; it
reuses the accepted operation contracts. Its design and research remain
unchanged. The [design PR #1119](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1119)
is reconciled with exact S185 DEV. Independent [research #1131](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50474966426)
passed 19/19 direct cases, including ordered tangent guides and all
three Coil quantity pairs for both measured section modes. Review the
proposed public spelling and physical composition scope before
allocating the product change. No new solver-authoring API or
speculative selector syntax.

Selected-face Draft is **already accepted** in S155 (cardinal faces),
S156 (named contour flanks) and S157 (bounded applied repetition).
Do not reimplement it merely because #999 remains open. Check the
existing public API and current consumer needs for any genuine remaining
gap before proposing another step. Preserve accepted Draft scope.

## Accepted milestone history — numbered sequence (maintainer direction 2026-12-14)

The maintainer approved the numbered milestone sequence at 12:53 UTC.
The general architecture program (#947 / #948) remains the modeling
priority. S162 is the accepted and archived milestone, consolidating P3a/P3b
without rewriting the history of #1028/#1027 or the S161 archive.
Ready 49292045898, permanent 49293564272 and exact snapshot
024337266d0959adf2b191302dfd76fc8247b95e are verified.

| Step | Scope | Status |
| --- | --- | --- |
| S162 | P3a/P3b — Material Result Architecture | Accepted; permanent evidence and exact archive verified |
| S163 | P3c — Multi-body Material Operations | Accepted; permanent evidence and exact archive verified |
| S164 | P3d — Component and Occurrence Ownership | Accepted; permanent evidence and exact archive verified |
| S165 | P3e — Editable complete material partition | Accepted; permanent evidence and exact archive verified |
| S166 | P3f — Fixed-point positive scalar Scale | Accepted; permanent evidence and exact archive verified |
| S167 | P3f — Ordered scalar Scale and rigid transform composition | Accepted; permanent evidence and exact archive verified |
| S168 | P3f — Scale of stable analytic primitives | Accepted; permanent evidence and exact archive verified |
| S169 | P3f — Receiver-relative associative Scale pivots | Accepted; permanent evidence and exact archive verified |
| S170 | P3e — Terminal oriented Split retention | Accepted; permanent evidence and exact archive verified |
| S171 | P3e — Relative Move after oriented retention | Accepted; permanent evidence and exact archive verified |
| S172 | P3e — Independent oriented Split results | Accepted; #1084 merged at fea0ca6d; permanent qualification and archive verified (49526114308) |
| S173 | P3 — Material result planning consolidation | Accepted; permanent and exact archive verified (49536349318); shared Move lowering and ResultKey binding |
| S174 | P3 — Shared material authoring and ownership | Accepted; permanent and exact archive verified (49542554711); shared commit and neutral accounting |
| S175 | P3 — Shared material transition validation | Accepted; permanent and exact archive verified (49549216079); shared managed effects |
| S176 | P4 — Linear pattern count and extent | Accepted; permanent and exact archive verified (49557430414) |
| S177 | Shared Operation and Result Contracts | Accepted internal correction; permanent qualification and exact archive verified (49589846781); functional reassessment above |
| S178 | Shared Component and Occurrence placement | Accepted internal correction; permanent 49599187217 and exact archive 323e95d6 verified; functional reassessment above |
| S179 | Shared pattern quantities | Accepted; permanent 49741309881 and exact archive 929b8be7 verified |
| S180 | Shared Move, datum and applied feature rules | Accepted; permanent 49745636036 and exact archive 394bbe8a verified |
| S181 | P4 — Remaining one-direction distance modes | Accepted; permanent 49760495303 and exact archive bcbf6ba3 verified |
| S182 | P4 — Independent rectangular distance modes | Accepted; permanent 49772872640 and exact archive 4408399e verified; [completion review](../dhf/history/reviews/step0182-rectangular-distance-modes.md) |
| S183 | P4 — Independent extrusion extents | Accepted; permanent 49806091904 and exact archive 4889fe35 verified; [completion review](../dhf/history/reviews/step0183-independent-extrusion-extents.md) |
| S184 | Blind-hole drill points | Accepted; permanent 50003789148 and exact archive eda3921b verified; [completion review](../dhf/history/reviews/step0184-blind-hole-drill-points.md) |

[Change 0431](../dhf/changes/0431-material-result-architecture.md)
and the [S162 review](../dhf/history/reviews/step0162-material-result-architecture.md)
record the closed milestone. [Change 0432](../dhf/changes/0432-joint-cut.md)
and the [S163 review](../dhf/history/reviews/step0163-joint-cut.md)
record the closed joint-cut milestone. [Change 0433](../dhf/changes/0433-root-occurrence-pattern.md)
and the [S164 review](../dhf/history/reviews/step0164-root-occurrence-pattern.md)
record the accepted occurrence pattern, permanent 49332358945 and exact
snapshot ba29a81b. [Change 0434](../dhf/changes/0434-material-partition.md)
and the [S165 review](../dhf/history/reviews/step0165-material-partition.md)
record accepted terminal Split, permanent 49342210523, evidence 5e781f82
and exact snapshot f0983202. Side retention research must prove its
bounded replay; general dynamic side selection remains open (#1032).
[Change 0435](../dhf/changes/0435-material-scale.md) and the
[S166 review](../dhf/history/reviews/step0166-material-scale.md)
record accepted fixed-point Scale, permanent 49350892898, evidence
9fae918a and exact snapshot 492a0b16. [Change 0436](../dhf/changes/0436-scale-transform-composition.md) and
[S167 review](../dhf/history/reviews/step0167-scale-transform-composition.md)
record accepted ordered Scale/Move/Rotate, permanent 49367910431,
evidence e9fdbc71 and exact snapshot 9f9ccef8.
[Change 0437](../dhf/changes/0437-primitive-scale.md) and the
[S168 review](../dhf/history/reviews/step0168-primitive-scale.md)
record the accepted five analytic primitive sources, permanent 49375899140,
evidence 4ade6496 and exact snapshot d6a720b2. [Change 0438](../dhf/changes/0438-associative-scale-pivots.md) and the
[S169 review](../dhf/history/reviews/step0169-associative-scale-pivots.md)
record the accepted associative center and original Box corner selectors,
permanent 49492648311, evidence b4cefa25 and exact snapshot 8ff6ecc4a.
[Change 0439](../dhf/changes/0439-oriented-split-retention.md) and the
[S170 review](../dhf/history/reviews/step0170-oriented-split-retention.md)
record accepted terminal Keep modes, permanent 49503180832, evidence
51d43def and exact snapshot 70d06091.
[Change 0440](../dhf/changes/0440-retained-side-move.md) and the
[S171 review](../dhf/history/reviews/step0171-retained-side-move.md)
record accepted relative Move after oriented retention, permanent
49511250802, evidence d9af0124 and exact snapshot 54dd5727.
S172 Ready 49524872532, DEV fea0ca6d and permanent 49526114308 are recorded;
permanent qualification and archive jobs succeeded and the snapshot has no
file differences against the accepted source.
[S172 review](../dhf/history/reviews/step0172-independent-split-roles.md).
S176 Ready 49555436410, DEV e3d8dfea, permanent 49557430414,
evidence 3e85eeaa and exact snapshot cc40e02a are verified.
[Change 0445](../dhf/changes/0445-linear-pattern-extent.md) and
[S176 review](../dhf/history/reviews/step0176-linear-pattern-extent.md).
The [next linear distance proposal](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/947-p4-count-extent-research/docs/notes/research/p4-count-extent-boundary.md#proposed-next-public-distance-contract--for-review)
is not approved product implementation; research #1092 remains isolated.
The maintainer's 2026-12-15
architecture-first direction below supersedes the earlier next-step focus.
Frustum-associated centers and dynamic side selection remain separate.
Independent #1074 run 49493538809 passed eight oriented convex retention
and stable side-operation cases. First terminal Keep proposal is restricted
to Box plus relative Move; general concave membership remains blocked. Preserve the earlier cylinder-grid work
(Change 0430 / #1024) on its branch without an assigned step number.
It may receive a new number when the general architecture permits it.
No historical snapshot or tag is rewritten.

Use the [composition evidence matrix](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/947-solidcraft-capability-matrix/docs/notes/research/solidcraft-composition-coverage-s140.md#11-architecture-reconciliation-at-accepted-s161-2026-12-13)
and [P3 architecture review](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/947-solidcraft-capability-matrix/docs/notes/research/p2-result-cardinality-ownership-s145.md#15-s161-architecture-reconciliation-and-next-decision).
Use one numbered product milestone at a time; independent feasibility
research may continue. P3b member identity and dynamic participation
remain separate backend gaps. P2 public sketch authoring remains open.
P4–P6 retain their backlog order, subject to the active audit closure above. Use consumer models as independent
witnesses rather than the order of the library program.

### P3 completion — architecture first (maintainer direction 2026-12-15)

The objective is a consistent Forge object model with composable operations
and fewer artificial consumer restrictions, not maximum individual CAD feature
coverage. Complete the existing P3 package; do not create a nested architecture
program, restart P1–P3, or use Scale/Split as a feature checklist. Preserve
qualified public behavior and immutable history. P4–P6 are deferred behind the active audit closure above.

**Source review baseline.** Compare accepted S164 source
`33250bc60be216c558acc8d615185bc18334f184` with S172
`fea0ca6da019596d40d6594997fd601890d607f9`:
26 changed product Python files, +1831/-133 lines; 34 changed Python test
files, +5795/-0 lines. These are diff counts, not measured complexity or
proof of duplication. Targeted static source review found these concrete
obligations, not a request for a wholesale rewrite:

| Priority | Observed code | P3 completion obligation |
| --- | --- | --- |
| 1 | `frontend/bodies/shape.py`: _require_scalar_result, move, scale, split; `ir/component.py`: exclusive material ownership | Reuse owner-local material result/demand semantics; avoid history-specific allow flags and duplicated registration. Retain frontend atomicity and direct IR validation. |
| 2 | `backend/core/execution.py`: ResultRef/ResultKey; `backend/solidcraft/translators/plan.py`: target_role restricted to Move | Make existing logical result references first-class in the relevant shared planning and binding paths, including tools where appropriate. Preserve exact identity, cardinality, ownership and current command checks. |
| 3 | `backend/solidcraft/translators/shape.py`: _realize_split_side duplicates Move; `translators/transforms.py`: normal transform planning | Resolve producer/output identity through one owner-local planning path; reuse normal operation lowering. Separate backend role binding and proven capability constraints from material source history. |
| 4 | `ir/component.py`: _shape_role_dict, _validate_exclusive_material_ownership; planner repeats specific restrictions | Consolidate neutral graph/role accounting and serialization for existing results, without inventing a second IR or changing external encoding silently. Keep layer-specific checks where they prove different invariants. |
| 5 | `backend/solidcraft/results.py`: _scale_transition, _retained_move_transition and fixed-owner checks; `executors/solid.py` | Share genuinely common material effects and ownership validation, retaining exact operation-specific exceptions, failure checks and feature identity. |

**Execution order.** S173 accepted (obligations 2–3; [Change 0442](../dhf/changes/0442-material-result-planning.md),
[review](../dhf/history/reviews/step0173-material-result-planning.md)).
S174 accepted: shared authoring and material graph accounting
(obligations 1 and 4 in part; [Change 0443](../dhf/changes/0443-shared-material-authoring-ownership.md),
[review](../dhf/history/reviews/step0174-shared-material-authoring-ownership.md)).
S175 accepted: shared material effect validation (obligation 5;
[Change 0444](../dhf/changes/0444-shared-material-transitions.md)).
The [P3 exit review](../dhf/history/reviews/step0175-shared-material-transitions.md)
records all five obligations, actual code changes, qualification and
remaining explicit compatibility and capability limits. The bounded
P3 implementation program is closed. No further feature-by-feature
Scale/Split milestones are allocated. No new public contract or geometry behavior is implied. Do not
stack dependent candidates before acceptance. Use existing Lineage,
Relation, Continuity, material_dependencies, ResultRef, BodyExecution and
atomic registration; extend their contracts only when demonstrated necessary.
No speculative registries, generalized geometry kernel, inheritance redesign
or file splitting solely to reduce line counts.

**Acceptance and exit.** Apply the permanent
[architecture acceptance rule](../dhf/architecture/development-policy.md#architecture-quality-and-composition)
to every candidate. Use current public examples, neutral IR and scripted
tests first; retain measured SolidCraft regression/parameter-edit/reopen
evidence at the appropriate layer. Verify ordinary and role-selected Move
use the same lowering, shared producer executes once, both roles remain
accounted for, equal-but-distinct producers remain distinct, invalid/stale/
cross-owner/duplicate references fail atomically, and shared definitions
remain independent of occurrence placement. Use existing Scale/Boolean/
Pattern contracts as additional representative witnesses where applicable,
not new per-combination implementations. Test unsupported demands explicitly
at their owning boundary. Review actual before/after diff, special paths,
duplicated rules and affected owners; count source changes as a diagnostic,
not a line-count quota. P3 is done when the listed obligations are resolved
or explicitly bounded with a concrete demonstrated reason, supported
ordinary/role results share composition infrastructure, remaining real
backend gaps are documented separately, and full qualification passes.
This bounded exit is recorded at accepted S175; the residual continuation
restrictions and role-valued tool gaps remain explicit, with review triggers.
Historical P3 exit decision: proceed to P4. Superseded for execution order by the current audit closure above; do not abstract for hypothetical cases.

**Parked research.** Preserve #1074, #1075, #1080 and related Scale/Split
evidence without allocating functional steps. Independent side Scale may
be used as a bounded architecture witness after shared result handling is
established and the concrete contract is approved; it is not the next
feature goal. Defer analytic frustum pivots, additional associative-pivot
variants, long expression workarounds and dynamic concave membership until
a concrete need or upstream capability change. Keep CNC relief and stacked
bridges in P5. No change to production Forge, runtime, MAIN, or accepted
snapshots.

Maintainer wishlist 2026-12-14 13:07 UTC: retain Split, Scale and
CNC dogbone/T-bone reliefs (#1034). Proposed architecture placement is
P3e result partition/selection, P3f scale/complete-set transformations,
and P5 machining feature/reference coverage. See #948 and #1036 for
measured first split/scale feasibility. The maintainer approved the Split/Scale target on 2026-12-14 16:23 UTC;
S165 starts with the terminal partition, then side selection and Scale
in dependency order. CNC relief remains a separate research item.

Maintainer wishlist 2026-12-15 10:37 UTC: add parametric FDM stacked
bridges for downward-facing counterbores and later nut traps (#1082)
to P5 feature/reference coverage alongside CNC relief (#1034). Proposed
square, hexagon, octagon and sacrificial membrane modes, layer height,
print orientation and optional seat preservation; review the concrete
contract and backend feasibility before implementation. Use the MIT
plugin as a reference, not a required dependency. Existing P3 and P4
priorities remain unchanged. No step number or immediate implementation.

## Completed compatibility work — Desktop Hole placement (#963)

Maintainer direction 2026-12-12: resolve the Remote/Desktop execution
blocker before beginning P3 implementation. Existing catalog Bracket
source must run unchanged on Linux and Windows Desktop and headless.
SolidCraft 0.61.0 and 0.62.0 both reproduce the world-ray response mismatch.
Maintainer approved direct absolute Hole delegation to SolidCraft in both
execution modes (Change 0420). Preserve target, expressions and feature
checks; replace the former planar-interior-only policy with supported
SolidCraft geometry. Keep exact shell-floor Boss checks and investigate
that separate ray limitation. No response relabeling or mode-specific
modeling semantics. Verify actual unchanged Bracket on Windows and Linux
before closing #963. Update CHANGELOG. No runtime upgrade or new step.
Change 0420 merged via #987 at ddf39ffb; permanent 49021276968 and
extended 49021836797 passed. The Remote retest is isolated in PR #283
with the exact matched API reference and SolidCraft 0.61.0. Run
49023048535 passed both Windows and Linux Standard and Secure jobs;
unchanged Bracket geometry, saved edits and earlier models are verified.
CBPF compatibility acceptance is complete; Remote dependency promotion
belongs to the separate Remote workstream. #989 / draft #992 tracks
the unresolved Boss support query; measured classification is not a
replacement for strict boundary rejection without review.

## Completed modeling priority — selected-face Draft

Maintainer direction 2026-12-12: resume the general modeling program at
S154 (#997, Change 0422); park the specific Star Knob cut/fillet group
#975 with its research branch #996 retained. General result and ownership
semantics and ordinary pattern composition remain the general program.
Maintainer direction 2026-12-12 21:51 UTC: after S154, prioritize the
selected-face Draft feature #999 (Acrylic Letter Clamp) before resuming
ordinary patterned Boolean tools #483. Research PR #1000 provides
direct SolidCraft evidence; review exact public syntax and feature
composition scope before implementation. Preserve #990 tapered extrusion
research separately; it is not selected-face Draft. #989 Boss Desktop
and #975 remain independent. No catalog migration is a library gate.

## Current status — S157 accepted (2026-12-13)

S157 (#1010, Change 0425) is accepted on DEV at `f4afab58`.
Permanent primary 49089796261 published `ce63312a`; immutable
`snapshot/step0157` at `7cde17ec` matches the exact tested source tree.
1759 unit, 479 integration, 539 tooling, 709 SolidCraft cases, all
required checks passed. Independent Extended 49090308617 is separate.
[Review](../dhf/history/reviews/step0157-drafted-tool-repeat.md).
Immediate drafted join rows and exact cut-plus-row YZ mirror are
accepted through measured count/pitch/angle edits and saved reopening.
The actual component-local two-/four-face Path2D profile witnesses
also passed. Full catalog assembly adoption remains independent; no
consumer or production SCPF changes.

## S159 accepted — attached extrusion pattern tools

Change 0427 follows S158 permanent and archive. Preserve the exact current
face, ordinary pattern and Boolean; reuse existing applied extrusion and
repeat. Literal rectangle or concentric annulus, positive one-sided height,
default XY grid, no independent use or other profile construction.
The continuation after the concrete S159 proposal is interpreted as approval.
Existing applied annular and front-port witness 49093928720 passed.
Full Ready 49100184357 and permanent primary 49100675450 passed.
Accepted DEV 945fe672; evidence ec82a2ea; exact snapshot 4f2e2dd7.
1807 unit, 479 integration, 539 tooling, 725 SolidCraft cases.
[Review](../dhf/history/reviews/step0159-attached-pattern-tool.md).
Complete Pi consumer-shaped research 49101097579 passed independently;
no catalog migration or STEP acceptance implied. Independent Extended
49101138563 is separate.

## S160 accepted — symbolic cylinder join repeat

Maintainer continuation at 17:02 UTC after the concrete bounded proposal
is interpreted as approval. #475, Change 0428: immediate applied
rectangular join repeat, limited to an exclusive relative move chain
and existing public signature. Default XY, start alignment, no
reversal or omission. #1014 public baseline 49100751773 confirms the
cylinder refusal and already-working sphere cut repeat. Retain the
existing sphere route. Source 49139170588 passed (1825 unit, 479 integration).
Focused SolidCraft job 49139410033 passed all four cases, including
BusPrint base with only the spacer construction replaced; independent
verification found missing test-description metadata, corrected before Ready.
Full Ready 49139666569 and permanent primary 49148293429 passed.
Accepted DEV 91d5a3f1; evidence 7eb9b8af; exact snapshot 824009c5.
1825 unit, 479 integration, 539 tooling, 729 SolidCraft cases.
[Review](../dhf/history/reviews/step0160-symbolic-cylinder-repeat.md).
Independent Extended 49149072827 passed (four cases).

## S161 accepted — ordinary patterned moved cylinder

Maintainer continuation at 18:54 UTC after the concrete S161 proposal is
interpreted as approval. Change 0429, #483 ordinary patterned
symbolically moved cylinder tools, immediate join/cut on the same
receiver. Reuse S160 move-chain recognition and center composition plus
S158 ordinary-pattern ownership checks. Research #1018 run 49148922431
passed ten cases: existing ordinary refusal, independent terminal and
explicit applied-cut routes, direct symbolic cut, overlap and original
outside cut. Existing S160 join and S158 ordinary literal paths remain
unchanged. Additional research 49149119813 passed all 14 cases,
including four public S160 signed horizontal-axis and center/top anchor
witnesses. Research 49149461271 passed all 18 cases including non-default
grid feasibility; retain default XY scope. Full Ready 49151328672 and
permanent primary 49151924837 passed. Accepted DEV 106652d1, published
evidence dc517cdc, exact snapshot 4c3f37f4. See the
[S161 review](../dhf/history/reviews/step0161-symbolic-pattern-tool.md).
Historical proposal, now parked in #1024: ordinary cylinder rectangular patterns
on the three principal planes with center/end alignment and reversal,
preserving attached-extrusion and explicit-source restrictions. #1022
run 49152545786 passed eight direct vertical-grid cases, including four
combined alignment/reversal cases. #1021 run 49151653446 passed four
separate direct sphere cases; the sphere pole-ray diagnostic remains
outside support. No new step or broader product contract authorized.

## S158 accepted — ordinary patterned Boolean tools

Return to P3 / #483 after the accepted Draft work. S158
(Change 0426, implementation candidate): one unshared direct cylinder seed
and ordinary rectangular pattern used as the right-hand join/cut
operand. Preserve the authored Boolean and pattern IR. Reuse the
receiver-bound material operation and existing feature-pattern
binding. Other independent tool sets remain terminal. The
[implementation design](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/issue/947-solidcraft-capability-matrix/docs/notes/research/p3-ordinary-pattern-boolean-implementation.md)
records the ownership preflight, exact source and geometry tests,
limitations and next attached annular extrusion scope. #995 proves
the dynamic applied route and disproves a static Combine list;
#1011 runs 49090012683 and 49090194297 additionally establish
overlapping cylinder stations and an unchanged original cut with
later intersecting stations. Maintainer continuation after the concrete proposal interpreted as approval
for this bounded change. Full Ready 49093065899 and permanent primary 49093637104 passed.
Accepted DEV 16d17cc9; evidence 687b46c9; exact snapshot 119ffbf18.
1786 unit, 479 integration, 539 tooling, 720 SolidCraft cases.
Independent Extended 49094334133 passed.
[Review](../dhf/history/reviews/step0158-ordinary-pattern-tool.md).

## S156 accepted (2026-12-13)

S156 (#1006, Change 0424) is accepted on DEV at `95e11a46`.
Permanent primary 49087586010 published `5d90b176`; immutable
`snapshot/step0156` at `a346174f` has the exact tested source tree.
1748 unit, 479 integration, 539 tooling, 703 SolidCraft, all required
checks passed. Independent Extended 49088211146 is separate.
[Review](../dhf/history/reviews/step0156-named-profile-face-draft.md).
Named straight profile Draft, including negative-offset extrusion and
mixed distinct selection, is accepted. #1008 run 49088152564 verifies
both actual parameter-dependent Path2D profiles standalone and in a
component, and the direct SolidCraft consuming Combine repeat/mirror
cases with initial count one and three, angle/count/pitch edits and
reopen. S157 / Change 0425 follows. The research branches are not part of the accepted product.

## S155 accepted (2026-12-13)

S155 (#1002, Change 0423) is accepted on DEV at `b26e7ee5`.
Permanent primary 49081606742 published `54febd82`; immutable
`snapshot/step0155` at `719e993b` matches the accepted source tree.
All required checks passed: 1733 unit, 479 integration, 539 tooling,
698 SolidCraft. Independent Extended 49082155076 passed.
[Review](../dhf/history/reviews/step0155-selected-face-draft.md).
Cardinal planar Draft is accepted; inclined profile face selection
and applied Boolean repeat remain review items. #1000 run 49075054423
passed 15 focused cases including exact named cap provenance. #1003
run 49081893221 passed the missing offset negative extrusion with
saved edits. Raw edge/corner picks can draft two faces unexpectedly.
The maintainer's continuation after the S156 proposal is recorded in
Change 0424 as authorization for that bounded selector. No catalog
migration or SCPF change.

## Current status — S154 accepted (2026-12-12)

S154 (#998, Change 0422) is accepted on DEV at `cb4b4c08`.
Permanent primary 49031003565 published `cb920e37`; immutable
`snapshot/step0154` at `2d9ac506` matches the accepted source tree.
All required checks passed: 1719 unit, 479 integration, 539 tooling,
691 SolidCraft. Extended 49031453839 is independent. Internal result
roles only; public behavior unchanged.
[Review](../dhf/history/reviews/step0154-planned-material-results.md).

## S153 accepted (2026-12-12)

S153 (#979, Change 0419) is accepted on DEV at `80adec91`.
Permanent primary 49014171986 published `82c11357`; immutable
`snapshot/step0153` at `3ddd986a` matches the accepted source tree.
Extended 49014847517 passed. Two original linked construction members
control an independent receiving circle; independently edited extrusion
and revolution roots retain geometry and identity through reopen.
No product-source or public syntax change. [Review](../dhf/history/reviews/step0153-integrated-sketch-verification.md).

S152 accepted (2026-12-12).

S152 (#977, Change 0418) is accepted on DEV at `f59f9e06`.
Permanent primary 49012192913 published `3c91eebf`; immutable
`snapshot/step0152` at `cba7af697` matches the accepted source tree.
Extended 49012801320 passed.
Exact earlier-root original circle/line construction projection, target
point-on-curve, saved edits and independent material are verified. No
public authoring syntax. S153 integrated verification followed.
[Review](../dhf/history/reviews/step0152-associative-sketch-references.md).

S151 accepted (2026-12-12).

S151 (#974, Change 0417) is accepted on DEV at `e6a5caf5`.
Permanent primary 49008713788 published `c850f013`; immutable
`snapshot/step0151` at `42fa64ea` matches the accepted source tree.
Extended 49009421672 independently requested; not asserted complete.
Shared open/closed three-point arc intent, both sweep directions,
exact open continuation and a 262-degree sheet contour roll are verified
through saved edits and reopen. Public syntax unchanged.

S150 accepted (2026-12-12).

S150 (#971, Change 0416) is accepted on DEV at `4a75cb71`.
Permanent primary 49002012452 published `83fce301`; immutable
`snapshot/step0150` at `007ce7f4` matches the accepted source tree.
Extended 49002668904 passed.
Positive driving coordinates, connected tangency, point-on-curve,
and a measured revolved crown with independent parameter edits,
restore/reopen and fresh construction are verified. No public syntax
change.

S149 (#964, Change 0415) is accepted on DEV at `b50af995`.
Permanent primary 48997829465 published `b70b25f0`; immutable
`snapshot/step0149` at `2a570739` matches the accepted source tree.
Extended 48998504716 passed. Geometric relationships, explicit
point coincidence, geometric-only solving and conflict refusal are
verified. Automatic free-point merging remains refused.


S148 (#962, Change 0414) is accepted on DEV at `4d7e994e`.
Permanent primary 48993678186 published `ba21e72f`; immutable
`snapshot/step0148` at `c175260f` matches the accepted source tree.
Extended 48994348171 passed. Typed driving sizes, line angles and signed
arc sweeps are verified on the bounded internal seed route. No new public
syntax or catalog changes. S149 geometric constraints are next.

S147 (#960, Change 0413) is accepted on DEV at `4fbaef3e`.
Permanent primary 48987547239 published `3d5ff11e`; immutable
`snapshot/step0147` at `5f94f6a5` has the identical tested and accepted
source tree. Thirty new reference cases passed; existing public API,
serialized sketches and CAD commands are unchanged. Extended 48988217324
passed. S148 followed this bounded internal checkpoint.

S146 (#956, Change 0412) is accepted on DEV at `a83d22e7`.
Permanent primary 48984438736 published `fa0ea88a`; immutable
`snapshot/step0146` at `dddcf95a` matches the accepted source tree.
The compact combined operation witness passed without changes to the
modeling implementation. Extended 48984946575 passed. Consumer model
migration is independent and is not part of this development plan.

S145 (#954, Change 0411) is accepted on DEV at `dc60c1e3`.
Permanent primary 48981548192 published `b177d7ed`; immutable
`snapshot/step0145` at `3c593b78` matches the accepted source tree.
S146 followed this bounded step.

S144 (#953, Change 0410) is accepted on DEV at `c42ce8f2`.
Permanent primary 48974374287 and identical-tree `snapshot/step0144`
at `081deef8` passed.

S143 (#952, Change 0409) is accepted on DEV at `e954c092`.
Permanent primary 48971424922, Extended 48971943231 and identical-tree
`snapshot/step0143` at `2d84cfaa` passed. S144 is the active candidate.

S142 (#950, Change 0408) is accepted on DEV at `c3069116`.
Permanent primary 48968965141 passed; immutable `snapshot/step0142`
at `08123fb9` has the same source tree. S143 is the next bounded step.

S141 (#949, Change 0407) is accepted on DEV at `3d7975a7`.
Permanent primary 48966125455 passed; immutable `snapshot/step0141`
at `af9f56bd` has the same source tree. S142 followed this bounded step.

S140 (#944/#945, Change 0406) is accepted on DEV at `e13ef0d4`.
Permanent primary run 48957414526 and Extended run 48957767331 passed;
`snapshot/step0140` was checked against the accepted source tree.
The S141 candidate was tracked separately in #949.

S139 (#939, #941, [Change 0404](../dhf/changes/0404-feature-pattern-recovery.md))
is accepted at `fe15634f`; permanent primary publication in run
48836088010 and Extended 48837197693 passed. Archive retry succeeded;
`snapshot/step0139` at `242fa0f5` matches the accepted source tree.
The subsequent evidence size correction #943 is integrated at
`eaea743c`; permanent 48839469418 and Extended 48840364877 passed.

Maintainer decision 2026-12-12: insert independent Text2D extrusion
as S140 (#944). Move the previously proposed edge-modifier and
consumer-verification steps to S141 and S142 respectively. Preserve their
scope and existing dependencies. Catalog changes and infrastructure work
remain separate.

Maintainer direction 2026-12-12 (#947): deliver P1 in small independently
accepted steps. Split the former S141 scope into shared selection, direct
feature mirror, recursive composition and multi-command groups. Preserve
integrated consumer verification after them. S146 is the accepted compact
verification checkpoint; the actual catalog consumer remains independent.
Each step retains the normal checks, DEV integration and snapshot cycle.

## Current modeling program — maintainer approved 2026-12-12

The maintainer approved placing Sketch Dimensions and Geometric Constraints
before result cardinality and ownership. Consumer issue #957 exposed a missing
generic authoring capability. Use the existing capability matrix (#947, #948),
not a Star Knob-specific solution. CBPF owns its API, neutral IR, backend and
independent verification. Catalog source, acceptance and promotion remain
independent; no catalog migration is an acceptance gate for these steps.

| Package | Scope | State |
| --- | --- | --- |
| P1 | Applied Operation Composition | Bounded S141–S146 scope accepted; retain recorded limits. |
| P2 | Sketch Dimensions and Geometric Constraints | Bounded internal S147–S153 accepted; public related sketch authoring remains for review. |
| P3 | Result Cardinality and Ownership | Bounded implementation accepted through S175; shared result planning, ownership and effects consolidated. See S175 exit review for remaining scope restrictions and member/dynamic participation gaps #1030/#1032/#1033. |
| P4 | Pattern Distance and Extrusion Extent | S176 accepted; remaining functional coverage parked behind the active object-model audit closure. Preserve existing design and research in #948/#1096. |
| P5 | Feature and Reference Coverage | Partial design in #948 (formerly P4); coordinate sketch references with P2. |
| P6 | Remaining Modeling Domains | Review scope (formerly P5). |

The earlier research filenames and historical identifiers retain their original
package numbers. Their mapping above is authoritative for future execution.
Do not rename immutable history or duplicate research merely to renumber it.

| Step | Scope | Acceptance boundary |
| --- | --- | --- |
| S147 | Sketch Entity and Reference Contract | Accepted #960; shared internal owner-local reference semantics for authored curves, vertices, centers and sketch datums; exact identity, validation and compatibility. [Change 0413](../dhf/changes/0413-sketch-entity-reference-contract.md). |
| S148 | Sketch Driving Dimensions | Accepted #962; typed driving radius, diameter, length, angle and signed sweep; explicit numeric seeds and exact observed binding. [Change 0414](../dhf/changes/0414-sketch-driving-dimensions.md). |
| S149 | Geometric Constraints | Accepted #964; bounded horizontal, vertical, coincident, parallel, perpendicular and equal relationships with exact solver evidence. Free-point merging is refused. [Change 0415](../dhf/changes/0415-sketch-geometric-constraints.md). |
| S150 | Arc Construction | Accepted #971; positive driving coordinates, connected tangency and point-on-curve with exact observed references, revolved crown and independent edit witnesses. [Change 0416](../dhf/changes/0416-sketch-arc-construction.md). |
| S151 | Path2D and Sketch Composition | Accepted #974; shared three-point arc semantics, exact open continuation and a measured major sheet roll. [Change 0417](../dhf/changes/0417-sketch-path-composition.md). |
| S152 | Associative Sketch References | Accepted #977; exact original circle/line linked construction projection from earlier independent extrusion roots, separate receiving circle and saved edits. [Change 0418](../dhf/changes/0418-associative-sketch-references.md). |
| S153 | Integrated Sketch Verification | Accepted #979; exact two-member construction projection and independently edited extrusion/revolution roots, restoration and reopen. No additional public syntax or transformed/repeated related-sketch support. [Change 0419](../dhf/changes/0419-integrated-sketch-verification.md). |

The bounded internal P2 sequence S147–S153 and the first internal P3
checkpoint S154 are accepted. The intervening selected-face Draft #999
and bounded pattern tools are accepted through S161. The current priority
is the general P3 architecture review at the top of this plan. Further
public API spellings, compatibility decisions and acceptance contracts
require the normal change-first review.
Public related-sketch authoring remains open (#957). No dependent
implementation before the preceding step's permanent primary and archive.
Prepare later designs during qualification without stacking implementations.

## Previous API documentation priority (2026-12-09)

The public API reference is the primary deliverable. Suspend the product
source restructuring program #809, including the unmerged A03b #841 and
the prepared A04a/A04b changes. Preserve their branches and evidence.
S137 (#840) is accepted on DEV with permanent evidence and its immutable
snapshot verified. The catalog consumer acceptance remains independent.
Resume the API review before starting A05/A06 or additional modeling
features. The independent documentation architecture and test workstreams
retain their approved scope.

1. Review the completed prose and presentation candidate #845/#846:
   173 operations, 11 geometry value types and 13 category definitions.
   The change record documents the family-by-family source review and
   the rendered-page checks.
2. Verify the current PR head and current DEV base, then publish the
   reviewed candidate through the existing TEST lane for maintainer
   acceptance. Keep older preview evidence distinct from the current tree.
3. After owner-authorized integration, verify permanent qualification and
   the actual published DEV API Reference and Cheatsheet. Track any
   outstanding reader issues; a green build alone is not visual acceptance.
4. Resume the remaining product architecture work only after the API
   documentation is corrected. The independent test-infrastructure
   workstream is not changed by this product-track priority decision.

Writing and acceptance rules: [API writing standard](../dhf/architecture/documentation.md#api-writing-and-review-standard).

## Existing execution order and accepted history (2026-12-04 onward)

| Step | Scope | State / dependency |
| --- | --- | --- |
| S81 | Test architecture adoption | Accepted #358, bc806835, permanent run 47307422674 green; source/native test ownership partly migrated |
| S82 | Cardinal datums, high-priority consumer blocker #349 / CAD #380; temporary native Tube and ellipse Shell performance hold | Accepted #361, 1d27a610, permanent run 47321038582 passed; #349 remains open |
| S83 | Single active source and immutable historical archive; repository/CI/Pages migration only | Accepted #365, 18dd59b2; permanent 47326767922 and extended 47327109825 passed; snapshot/step0083 verified |
| S84 | P0–P2 maintenance, consumer reconciliation, documentation and test ownership | Merged #367, 3cc6140d; permanent primary 47331913397 (publish passed), extended 47332414085 passed. #366 tracks live archive/Pages/maintenance closeout; stable infrastructure only #368 |
| S85 | Imported Python model libraries and fixed dimensional constants (#176) | Accepted #373, f3fcb496; full PR 47340063142, permanent 47340636279, extended 47341182057 passed; snapshot/step0085 verified |
| S86 | Composed geometry and Boolean patterns (#372; #371 dependent) | Accepted #383, 60f1be9f; permanent 47349397571 and extended 47349850489 passed; snapshot/step0086 verified; consumer #372 acceptance independent |
| S87 | Shell inner/outer face references (#327) | Accepted #385, abb0397c; permanent 47359175427 and extended 47359892609 passed; snapshot/step0087 verified |
| S88 | Native plastic geometry features: Boss, Lip, Rest, SnapFit (#326) | Accepted #387, 0b9c1877; full 47369161467 and permanent 47369960371 passed; snapshot/step0088 verified |
| S89 | Investigate corner radius and native mirror report (#369) | Accepted #395, 4409c898; full 47377460401 and permanent 47378905829 passed; snapshot/step0089 verified; CAD #408 owns correction |
| S90 | Native configuration tables, independent parameter drives, feature suppression (#399) | Accepted #401, 7be749cb; full 47388131348, permanent 47389010005 and extended 47389622166 passed; snapshot/step0090 verified |
| S91 | Valid asymmetric Edge native mirror/fillet saved round trip (#403) | Parked #403 / closed unmerged diagnostic PR #409; no accepted S91 snapshot, not a consumer blocker |
| S92 | Positioned and rotated sketch frames (#291, #297) | Accepted #416 + archive repair #422, 6430d952; full 47400418399 and permanent 47400891665 passed; snapshot/step0092 exact tree verified. Public reusable plane/mirror contract remains #297 for review. |
| S93 | Component material and appearance (#314) | Accepted #434 at `3f3ba428`; permanent qualification 47446822978; immutable `snapshot/step0093` |
| S94 | Generated face and edge references (#317, #294, #302, #349) | Accepted #443 at `20199281`, including test consolidation #442; permanent qualification 47452535471; immutable `snapshot/step0094`. Bounded named-operand join edge selection; actual MFT consumer and remaining face/datum cases stay separate. |
| S95 | Production API parity audit (#423); first bounded detached multi-profile cut repair (#440) | Accepted #457 at `1597f3dd`, permanent qualification/archive 47510112745, immutable `snapshot/step0095`. See [S95 parity inventory](research/production-parity-inventory-s95.md). Actual four-bay consumer and broader gaps remain open. |
| S96 | Consumer-driven modeling capability package (#435, #436, #349, #210, #450, #464) | Accepted #461 at `4b84ba1b`; permanent primary evidence `cd5630f9`, immutable `snapshot/step0096` at `224c361d`. 1256 unit, 68 integration and 445 primary native tests in exact-head qualification; actual consumer adoption independent. |
| S97 | Static assembly ownership, + composition, nested subassemblies and associative positioning (#412, #473) | Accepted #474 at `9956a0ba`; permanent run 47533050875 passed; evidence `b72b242d`, immutable `snapshot/step0097` at `ed524849`. Consumer HUB75 independent. |
| S98 | Generic applied operation identity and native additive patterns (M1, #475 / #477) | Accepted #490 (successor to #478), 3ae10e9d, permanent 47548010284 and extended 47548411178 passed; snapshot/step0098 at b0564bcb. Pi representative shell proven; actual consumer adoption separate. |
| S99 | Assembly execution planning and ownership (#487) | Accepted #491 at `2b337058`; permanent 47551523473 and archive succeeded; `snapshot/step0099` verified. |
| S100 | Explicit component instances and immutable material/appearance variants (#489); bounded shell lineage (#493); telemetry investigation (#494) | Accepted #496 at `a9668ebd`; permanent 47557561044 and archive green, `snapshot/step0100` b17d4678. #494 native telemetry contract remains independent. |
| S101 | Backend operation ownership and response contracts (M2, #477 / #506) | Accepted #508, af9402ea, permanent 47562251321 and archive passed; snapshot/step0101 at 56bb5f62 (exact tree verified). |
| S102 | Neutral geometry and parameter ownership (M3, #477 / #509) | Accepted #510, 8acccfc6, permanent 47565522405 and archive passed; snapshot/step0102 3820a44b exact tree verified. | 
| S103 | Remaining bounded architecture ownership cleanup (M4, #477 / #511) | Accepted #512, 34a58bbc, permanent 47568515147 and archive green, snapshot/step0103 4b14c5f7 exact tree verified. |
| S104 | Sheet-metal rules, sheet base and contour flange (#413) | Accepted #513 at b18e01874; permanent 47576881865 and archive passed, snapshot/step0104 035656d4 exact tree verified. |
| S105 | Native sheet fold and edge flange (#413) | Accepted #518 at c06504385; permanent 47580997550 and archive passed, snapshot/step0105 6cedb1d2 exact tree verified. |
| S106 | Sheet-metal hem, path flange and perforation (#413) | Accepted #523 at `4e177781`; permanent primary passed, `snapshot/step0106` retained. |
| S107 | CBPF identity migration (#526) | Accepted #527 and promoted; immutable `snapshot/step0107` at `dc18a844`. |
| S108 | Native drawing parity and unified export (#522) | Accepted #539 at `b1e856fa`; permanent primary 47661322825 and extended 47661887362 passed; immutable `snapshot/step0108` at `8beff013`. [Final review](../dhf/history/reviews/step0108-native-drawing.md). Consumer adoption independent. |
| S109 | Physical sheet cuts and native rectangular feature pattern before folds (#413; Mounting Rail M8) | Accepted #552 at `6a0d6e2f`; primary 47667958572, extended 47668503075 passed; `snapshot/step0109` at `2b5ebfea`, exact tree verified. [Review](../dhf/history/reviews/step0109-sheet-cut-pattern.md). Actual rail consumer remains separate. |
| S110 | Configurable Python module search directories with glob patterns (#556) | Accepted #557 at `a77105bf`; primary 47671542558, extended 47672018921 passed; `snapshot/step0110` at `d17d63ae`, exact tree verified. [Review](../dhf/history/reviews/step0110-import-paths.md). Catalog adoption and Remote integration separate. |
| S111 | Dedicated test infrastructure and verification improvement (#374; #564/#566/#568) | Accepted #569 at `75fdccac`; permanent primary 47679989984 and extended 47680573009 passed; `snapshot/step0111` at `575ea086`, exact tree verified. [Review](../dhf/history/reviews/step0111-test-infrastructure.md). Normal modeling ownership resumes; remaining T07/T09/T10 independent. |
| S112 | Native sheet component and occurrence ownership (#413, catalog #5/#84/#85/#86) | Accepted #580 source `33de6e39`, permanent 47693331559 and extended 47693936146 passed; exact snapshot `4bc0de06`. Rail and keeper consumers green. |
| S113 | Standard physical cuts and holes on native sheet history (#413) | Accepted #581 source `da542ecd`; permanent primary 47697888465 and exact snapshot `ab007c5e` verified. Consumer latch separate. |
| S114 | Parametric pattern boundaries and final model edits (#175, #587; catalog #84) | Accepted #583 source `b22cb6db`, permanent 47774630405 and extended 47775220812 passed; exact snapshot `a2d758b1`. Actual folded rail consumer remains separate. |
| S115 | SolidCraft 0.57.0 runtime qualification and drawing tangent edges (#596) | Accepted #600 `9f75c238`; permanent 47789764267 passed, snapshot `56641275` exact tree verified; extended independent 47790688773. |
| S116 | Sheet consumer parity: length-driven folded rail/MFT assembly (#594, #175), grouped Latch (#603) | Accepted #606 at `a0ad4a96`; final 47802119959, permanent 47802869980 primary/archive passed; exact `snapshot/step0116` at `516e7a0a`; [Review](../dhf/history/reviews/step0116-sheet-consumer-parity.md). Consumer qualification on accepted dev independent. |
| S117 | Native host path policy separation (#611); backend and architecture audit (#597) | Accepted #614, `230e0135`, permanent 47827977257 passed, snapshot `ff4778db`. Runtime/Remote acceptance independent. |
| S118 | Native backend simplification and workaround removal (#618, #597); integrate #616 | Accepted #619, ef237a47, primary 47842103478, permanent primary/archive 47843387741, snapshot 98b99a93; optional later test-track delta separate. |
| S119 | Independent automatic sheet switches and fixed rail arguments (#620) | Accepted #624, 180869b7, primary 47848197638, permanent 47853121452 and archive a0821354 exact tree verified; catalog #102 independent. |
| S120 | Native Hinge revolute joint (#412) | Accepted #628 at fe922819, permanent 47866438559 and archive be0183bf; Extended 47867655182 passed. |
| S121 | Fixed scalar expressions in automatic sheet switches (#620) | Accepted #633 at 378aacfe; permanent 47877954744 and exact archive 84e95338 verified. [Review](../dhf/history/reviews/step0121-fixed-sheet-driver-expressions.md). Actual Simple MFT consumer acceptance remains open. |
| S122 | Semantic sheet-metal edge selection (#595) | Accepted #635 at 5964128d; permanent 47904612416 passed, exact snapshot ec5d60a1 verified. [Review](../dhf/history/reviews/step0122-semantic-sheet-edge-selection.md). Catalog bracket acceptance separate. |
| S123 | Native exploded views and bounded verification-cost pilot (#604) | Accepted #644 at 7811650f; permanent 47926198546 passed, exact snapshot 2d4c1da4 verified. [Review](../dhf/history/reviews/step0123-native-exploded-views.md). Actual Simple MFT presentation/interference acceptance independent. |
| S124 | Native backend simplification and topology inspection reuse (#647); integrate #649 | Accepted #648 at be7e40e2; permanent 48008933132 passed, exact snapshot 31622656 verified. [Review](../dhf/history/reviews/step0124-native-backend-simplification.md). No public API change. |
| S125 | Stabilization, public API readability and release readiness (#654) | Accepted #669 at 543063d1; permanent 48035562285 primary and archive passed, exact snapshot f18d8963 verified. [Review](../dhf/history/reviews/step0125-stabilization.md). MAIN promoted #671; permanent 48037996541 passed; consumer and independent CI follow-up separate. |
| S126 | Parametric dimensional compensation and reusable component properties (#638, #598) | Accepted #674 at 3526f7fe on I001-integrated DEV; permanent 48062505850 primary and archive passed, exact snapshot e6006399 verified. [Review](../dhf/history/reviews/step0126-compensation.md). MAIN promotion separate. |
| S127 | Automatic exclusive pattern-cut suppression (#626) | Accepted #681 at ae2c76e7 on I003-integrated DEV; permanent 48087751264 primary and archive passed, exact snapshot 656e2b6d verified. [Review](../dhf/history/reviews/step0127-pattern-suppression.md). MAIN promotion separate. |
| S128 | General reusable construction planes and native arbitrary-plane mirror (#297) | Accepted #687 at 7c2e2c1 on I004-integrated DEV; permanent 48120777894 primary and archive passed, exact snapshot 18dfc7c3 verified. [Review](../dhf/history/reviews/step0128-construction-planes.md). Actual catalog MFT STEP qualification [#176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/176) and MAIN promotion separate. |
| S129 | Assembly configuration examples (#693) | Accepted #694 at `8a434573`, permanent 48136880942 and exact snapshot `0f415216` verified. [Review](../dhf/history/reviews/step0129-assembly-configurations.md). Feature-owned component placement feasibility transferred to S130. |
| S130 | Independent component configuration suppression (#700); direct creation-feature route | Accepted #712 at `f8c6121c`; permanent 48244667195 and current evidence `335a3b7f` verified. Rejected snapshot unchanged. [Review](../dhf/history/reviews/step0130-component-configuration.md). |
| S131 | Modeling fundamentals, specifications, verification and Hugo traceability (#702) | Accepted #719 at `a1b8b6ce`; permanent 48257268631 and exact snapshot `69989ce0` verified. [Review](../dhf/history/reviews/step0131-functional-specifications.md). Test selection accepted in S132; further family reviews in #562. |
| S132 | Direct test selection and retirement of the active model group registry (#734, #201) | Accepted #737 at `9bb23bdba`; permanent 48264754441 and exact snapshot `b4814567` verified. [Review](../dhf/history/reviews/step0132-direct-test-selection.md). |
| S133 | Signed principal axis directions (#741) | Accepted #744 at `3555e92d`; permanent 48277546828, Extended 48278500546 and snapshot `e516b0b0` verified. [Review](../dhf/history/reviews/step0133-signed-principal-axis.md). |
| S134 | Symmetric rounded slot investigation (#752) | Investigation closeout integrated #781; both mirror constructions and exact grouped mouth feasibility passed. Archived research closure `83c58c59`; no qualified software milestone, cut selector or catalog implementation. [Change 0348](../dhf/changes/0348-cut-contour-edge-lineage.md). |
| S135 | Reconcile functional design and current architecture (#784, #477, #475) | [Architecture and design preparation](proposals/s135-operation-composition.md) integrated #786 at `06e1b2f7`; archived design closure `244d69ba`; no qualified software milestone or blanket public extension. |
| S136 | Applied operation identity and history (#807) | Internal preparation #800 integrated at `a221c0487`, permanent 48339997947 passed by validated adoption. [Change 0366](../dhf/changes/0366-s136-operation-reference-eligibility.md), #808 accepted at `154e257e`; permanent primary qualification passed and snapshot `889dc2fc` verified. Neutral modifier source selection only. |
| A01 | Source structure: frontend scalar authoring (#812) | Accepted #813 at `a7354e12`; Ready 48365750444 and permanent 48366606922 passed. No milestone advance. |
| A02 | Source structure: compilation (#826) | Accepted #830 at `5e503e35`; Ready 48377714899 and permanent qualification 48378524715 passed. No milestone advance. |
| A03a | Common body facade ownership (#833) | Change 0373; candidate implementation and qualification pending. Source structure #809 remains planned; the maintainer prioritized consumer #840 as S137. |
| S137 | Positioned sketch revolution (#840) | Accepted #898 at `5d128adc`; permanent primary evidence `5485490b` passed (227.0 s, SolidCraft phase 151.2 s); `snapshot/step0137` at `a85f37be` matches the accepted source tree. [Change 0397](../dhf/changes/0397-s137-positioned-sketch-revolve.md). Catalog consumer acceptance independent. |
| Deferred | Feature patterns | Qualify individual modifiers, then dependent operation sets if supported; retain existing cases. |
| S138 | SolidCraft 0.61.0 compatibility (#930) | Accepted #931 at `ce6a2b6e`; permanent 48778459949 and Extended 48779268647 passed; exact snapshot `7719327b` verified. [Review](../dhf/history/reviews/step0138-solidcraft-061.md). Catalog acceptance separate. |
| S139 | Feature patterns and named hole-rim selection (#939) | Accepted #941 at fe15634f; primary publication, Extended and exact snapshot verified. |
| S140 | Standalone Text2D extrusion (#944) | Accepted #945 at `e13ef0d4`; permanent primary 48957414526 and Extended 48957767331 passed. Independent lettering, preserved counters and saved parameter edits. |
| S141 | Shared applied-operation selection (#947) | Accepted #949 at `3d7975a7`; permanent 48966125455 and snapshot verified. No public API or backend behavior change. |
| S142 | Direct applied feature mirror (#946) | Accepted #950 at `c3069116`; permanent primary 48968965141 and snapshot verified. Same receiver, original preserved. |
| S143 | Recursive applied pattern and mirror composition | Accepted #952 at `e954c092`; permanent, Extended and snapshot verified. |
| S144 | Multi-command feature spans and additive groups | Accepted #953 at `c42ce8f2`; permanent primary 48974374287 and snapshot verified. |
| S145 | Named cut-generated rims | Accepted #954 at `dc60c1e3`; permanent primary 48981548192 and snapshot verified. One-slot and eight-slot chamfer/fillet witnesses. [Review](../dhf/history/reviews/step0145-named-cut-generated-rims.md). |
| S146 | Combined applied worktop operations | Accepted #956 at `a83d22e7`; permanent primary 48984438736 and snapshot verified. Compact worktop and linked rotated occurrence; no product implementation change. Actual catalog migration deferred. [Review](../dhf/history/reviews/step0146-combined-worktop.md). |
| Deferred | Associative in-plane plastic feature placement (#210) | Maintainer decision 15:34 UTC: extra capability, not missing production parity; no reserved step. |
| Later | Sheet-metal manufacturing/export and unfold/refold (#413) | Existing verification evidence retained; new public API deferred for separate review. |
| Later joint phase | Native rigid/as-built/revolute relationships (#412) | Separate delivery after static assemblies; exact milestone position remains for review. |
| Later | Remaining work | See open issues |

CI Change 0103 continues with shared support dependency selection (#360,
accepted d5736c18). Ordinary Markdown-only edits do not need software
qualification. Keep build.yml branch-local, final qualification in ci.yml,
and work through independent packages during CI. Consumer #380 merged on exp with qualified S/M/L edits; exp subsequently
qualified the S83 root layout (47327918934). #349 remains open for generic
datum coverage, not the Center Coupler blocker. #344 is superseded, not a future step.

## Immediate governance correction (#470)

Main #471 at 5f4cc27b owns the active merge workflow and script; no external
tool.cad.ci dependency. Offline governance tests and actual GitHub primary-job
metadata passed. Live docs-only squash #472 at d25e1ec6 succeeded without
republishing S96. Required merge gate: exact primary qualify-read-only success,
not Pages or Extended. Local policy source and test step carried into accepted S97. Preserve the frozen S97 evidence during the approved documentation/tooling integration (Change 0196).

## Non-blocking investigations and remaining production parity

Maintainer direction 2026-12-04: do not let an unresolved investigation
block unrelated modeling if a verified consumer workaround exists. Park
#403 with exact diagnostic evidence in [Change 0141](../dhf/changes/0141-asymmetric-edge-mirror.md).
No S91 implementation was accepted; S92 was based on snapshot/step0090.
Archive policy explicitly recognizes parked S91 (Change 0147 / #421);
S92 is now archived without a fabricated S91 tag. Leave #403 open for a future solver update
or a concrete consumer blocker. Do not silently relax native checks or change
consumer geometry. Preserve numbering, not an invented accepted snapshot.

S92 closeout: #416 modeling merged cde3dd9 with full 47398011579 and
permanent software/evidence passed; archive initially rejected the parked
gap. #422 corrected only archive policy and tests. Accepted repaired source
6430d952e3912258f5fd3f598ea6f858137ab837, permanent 47400891665, evidence
350f31225b95708f43b4a7b3b905b11ea1a85664, archive
5f39012dae5a2a3b0c40363d2e37064dd5903906. Verified exact source tree and
S90 archive/source parent links; no S91 snapshot. 223 tooling, 1136 unit,
68 integration, 421 native passed. Independent catalog/Extended/Pages
remain separate. S93 and S94 are accepted and archived. S94 permanent evidence
is `8d2c2286088666e0aae9e5f70ebec8af024960ec`, source
`20199281e7d68dc9833647116fd748861955ae89`, snapshot
`bdf6d1c224e1d0eb5263f12c14cf2d28ff24a973` (identical qualified source tree).
Full PR qualification: 1181 unit, 68 integration and 425 native passes;
442 native collected, 17 omitted including 14 retired. The consolidated
132 TEST identities and 307 concrete verification links are preserved.
S95 accepted and archived: #457 source
`1597f3dd5772375eb880a06a366954407173b295`, permanent evidence
`3bdad53da2197306c249fa8c14e140738ff33bec`, snapshot
`e1bbe82b149fbd12642b14310c8f9b467c1f70e1` with exact source tree.
Permanent qualification 47510112745 passed 1216 unit, 68 integration,
432 primary native (449 collected, 17 omitted) and 228 tooling tests.
The #454 test payload is merged; all 431 previously selected native IDs
and 203 TEST rows retained. Accepted evidence has 206 TEST identities,
479 passing concrete case links, clean source and primary native scope.
The [S95 parity inventory](research/production-parity-inventory-s95.md)
reconciles the S92 audit and the [live consumer blocker register](planning/consumer-blockers.md).
#440 is qualified at Forge level for its bounded detached-cut contract;
actual four-bay consumer acceptance remains open. #210, #435, #436 and #349
are confirmed upstream blockers; #450 native taper remains a requested
parity extension. #294 remains open for actual MFT consumer qualification;
#302 retains its separate scope. Maintainer direction 2026-12-05:
group the six modeling work items in S96, not six numbered snapshots.
Maintainer follow-up includes #464 and consistent explicit function/component
root imports as the seventh internal checkpoint.
S97 is split: static assembly composition and positioning first, mechanical
joints later. M1 occupies S98 following the maintainer's 2026-12-05 instruction to finish and merge this step; S99 is allocated to assembly execution planning, S100 reserved for the requested explicit component-instance API; M2 is assigned to S101 following maintainer approval 2026-12-05; M3 is approved for S102. M4 accepted in S103; S104 accepted the first production sheet-metal parity slice. S105 accepted fold and edge flange; S106 accepted hem/path/perforation; S107 accepted the CBPF identity migration (#526); S108 Drawing (#522) is accepted. The broader test audit remains separately owned; its resumption is a maintainer priority decision. New manufacturing/export remains deferred. Knowledge #339 / design PR #459 is a
parallel workstream, subject to its own review, not a CAD delivery gate.

DEV S90 already supports nested Component/@component, linked occurrences,
explicit placement/move/rotate, child feature references and configuration.
Production Assembly/@assembly, semantic attachment, assembly-owned anchors and
native joint relationships remain distinct gaps (#412). Restore the joint-free
assembly and positioning subset first, preserving the existing Shape.attach
and Boolean behavior. Native occurrence joints are a later delivery. Reuse the
existing component architecture. Treat drawing/exploded/BOM
parity as separate scope. Sheet-metal modeling (#413) is a separate capability
from material/appearance (#314); native sheet rules, base, bends and continuation
features, formed/flat state and manufacturing evidence must be explicitly
qualified. The proposed sheet-metal subdivision is a planning proposal, not approval of new public
syntax; adjust the decomposition after reviewing the pinned production API.

## External CAD architecture research (non-blocking)

Maintainer request 2026-12-04: [#418](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/418) tracks the [PythonSCAD/build123d architecture review and improvement proposal](research/external-cad-architecture-review.md). Retain the current modeling sequence; revisit IR/backend boundaries, topology/provenance, dependency analysis, safe operation planning, modularity and measured reuse/caching at relevant milestones or concrete consumer/performance triggers. This research is not an approved implementation step or a delivery gate. Coordinate any independent geometry verification with #374 and obtain approval for separately scoped architectural changes.

## S96 implementation scope and ownership

One numbered S96 step with seven internal checkpoints:
- #435 component-local sketch and feature names.
- #436 dependent mirror/remove body identity.
- #349 composite cardinal datums.
- #210 typed constants and associative occurrence translations.
- #450 generic native tapered Extrude.
- #450 dedicated TaperedBox using the shared tapered extrusion capability.
- #464 consistent explicit root binding for ordinary functions and decorated
  components, local or imported by name or via a module. No special imports;
  ordinary Python helpers and module-level imported assignments stay ordinary.

Use change-first records, explicit contracts, cheap tests, minimal native
reproductions, applicable saved-edit checks, and combined full qualification
and permanent S96 snapshot. Approval of this work package does not freeze
every detailed new API signature.

Forge owns library correctness, representative regressions, native geometry,
identity and parameter verification, and versioned delivery. Consumers own
actual model migration, reference comparison, model-specific saved edits,
fit/design acceptance, and their own CI and PR merges. Forge uses consumer
reports as input and hands off qualified versions and scope; actual consumer
validation is not a Forge step acceptance gate. Close resolved Forge scope
on Forge qualification; leave broader unimplemented scope open and track
consumer adoption separately.

Knowledge #339 / design PR #459 continues independently of numbered CAD
development. Coordinate eventual integration at an appropriate boundary.
#302 and #297 remain separately tracked; no new step allocated here.

## Parallel test infrastructure (independent of modeling step order)

Maintainer-approved 2026-12-04: [#374](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/374) tracks T01–T10 in a separate continuing chat. See [the program](planning/test-infrastructure-program.md) for ownership, integration boundaries, the measured baseline and incremental enforcement. Modeling continues on the existing step roadmap; the test track does not allocate modeling step numbers or require wholesale legacy migration. Both deliver to dev using short-lived PRs and existing qualification rules.

## Backlog and open issues

Keep actual open issues authoritative for details. S83 is the approved repository restructuring, not a new modeling feature.
S84 addresses the bounded documentation/readability and test-ownership review.
The maintainer prioritized S85–S88 on 2026-12-04. Qualification and concrete consumer regressions belong to each step, not a separate maintenance milestone.

Current consumer reconciliation (2026-12-04): CAD #385 also merged after
full catalog regression 47331711559. Exact-arc control remains editable;
reported radius/mirror issue #369 (invalid CAD input, not a library gap) and imported fixed-dimension constants
#176 are distinct from the accepted Center Coupler baseline. CAD #386 exposes the public-only boundary and composed cutter pattern gap #372. #176 is resolved in Forge S85 for ordinary canonical fixed numbers; actual CAD consumer migration remains independent. #372 is closed after actual Center Coupler qualification; #327 is accepted in S87. S88 native plastics accepted. S89 investigation proved the original Small radii violate tangent order; valid radii pass native fillets and mirrors. CAD #408 owns the model correction. No Forge API change; Edge and Corner remain independent but must check their own radius domains. Wall Hook #253 requires a current-revision actual consumer rerun
before a new implementation, since the original numbered-edge parser case
is covered in Forge. Specific new public contracts remain subject to design approval.

| Area | Open tracking |
| --- | --- |
| CAD consumer parity and associative placement | #349, #210, #249, #302; #180 consumer baseline accepted |
| Edge / feature parity and generated topology | #261, #184, #294, #327, #326, #372, #371 |
| Sketch transformations and profile selection | #103, #303, #304, #297, #291 |
| Parameter and component dependencies | #145, #122, #288, #314; #176 accepted in S85 |
| Assembly and joint parity | #412 |
| Native sheet-metal parity | #413 |
| Parked non-blocking native solver investigation | #403; preserved evidence, revisit only on trigger |
| Runtime and test architecture | #374, #201, #347, #246 |
| Forge-owned knowledge / authoring | #339 |
| Licensing | #359 |

The [former main roadmap](archive/plan-history-20261204.md) retains all prior
reservations and detailed qualification history. Those reservations are
historical; use the current execution order above and current issues.
