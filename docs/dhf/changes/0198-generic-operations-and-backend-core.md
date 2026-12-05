# Change 0198 — Generic operations and backend core (M1)

Maintainer authorization 2026-12-05 15:14 UTC: start the architecture/code improvements from the reviewed DSD while the independent DHF/documentation track proceeds. Source baseline: accepted S97 9956a0bac933980c0505c434eaac86f4c48a7cd4, archive ed524849c409654ad65daa7cfc2c1c1c461a89c3, permanent run 47533050875. Design: #477 at 8dd857187d3a675e2d07753ccd5433ba1a9c5bc1, packages L0/A0–A2, implementation plan 06. Issue #475. Production comparison pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Scope and design impact

REQ-001/002/006/008/014/015/023: make the existing generic backend contracts/services explicit under backend/core, without adapter imports or duplicated class definitions. Public forge.backend exports and existing adapters remain compatible. No transport/command/result-schema behavior change. Preserve authored source, exact application, and observed realization as distinct identities. One shared operand/history contract for Shape, Hole and native target-dependent features; retain existing API call syntax and old source_step semantics. No new public feature class, generic CAD command framework, native joints, consumer workaround or unsupported native pattern claim.

## Ordered work plan

1. L0: relocate existing general backend contracts/services, retain necessary stable exports, update imports and architecture tests, assert class identity. Pure source relocation, not a feature claim. Cheap source/unit/integration checks only. Keep all existing tests and adapter behavior.
2. A0/F0: freeze exact eligibility/identity and atomic authoring rules from reviewed DSD; establish three independent native feasibility cases for Boss, additive cylinder and attached extrusion patterns, using actual engine schema. No full native suite at this gate. Stop unsupported capability rather than substitute geometry.
3. A1: common operand/application and receiver history; preserve exact ownership, Feature capture, legacy selectors, inspection IR and prior errors. Cheap tests for caught exceptions, foreign/ambiguous/equal-but-distinct sources, lineage boundaries and all four pattern selectors.
4. A2: common native feature source binding and ordered realization spans; generic additive and subtractive Shape and Boss regression coverage. Native evidence: one receiver, exact feature/owner identity, independent geometry, save/reopen and editable dimensions. Focused native checkpoint after source gates; no consumer qualification dependency.
5. Reconcile documentation and test-track changes on current dev; update relocated change and design-impact record to canonical DHF paths. Assign the actual next step number with maintainer/track coordination (S98 sheet-metal slot and concurrent documentation work not silently renumbered). Full exact-head required qualification only at coherent readiness; /merge squash, permanent qualification and immutable archive. Separate Markdown Step Report with measured results and deviations.

## Boundaries

The branch initially retains S97's step marker for exploratory source feedback only; it is not eligible for software merge or publication as S97. No edits to frozen snapshots, no changes to other workstreams, no independent reorganization of docs. Preserve source-only API inventory checks before CAD and existing final evidence gates. Unproved native capabilities are explicit review gates. No B–E implementation until M1 accepted.

## Baseline reconciliation — 2026-12-05

Merged approved DHF integration #469 into this isolated candidate from dev a617a3a440c2aba3826c56410fc0444f79761639. No production source overlaps between L0 and #469. Move the branch-local change record to the controlled DHF location and use 0198 because documentation integration has already allocated 0196; leave 0197 available to the independent infrastructure track. S97 accepted snapshot/evidence remain unchanged. Actual milestone number not allocated. Updated architecture design #477 head cc5b8808 remains the reviewed design source. Initial contracts-only run 47535428115 passed (1281 unit, 68 integration, 228 tooling, 3 architecture; 54.1 s, no native). Repeat cheap checks on reconciled tree.

## L0/A0 and native feasibility checkpoints

L0 85678e723c9e0204b4cd0f7425fd1e2a7d920347, run 47537401614: 1282 unit, 68 integration, 257 tooling (9 skipped), 5 architecture; 69.7 s, no CAD. Six backend service/contract modules moved to core; legacy paths re-export identical objects. A0 4c1a3adeed780afddaaaf555eac49d84e4c4782e, run 47537884745: 1283 unit, 68 integration, 257 tooling, 5 architecture; 67.5 s, no CAD. Structural direct-revolve eligibility replaces a native-named IR predicate; legacy cut-first indices are unchanged.

F0 isolated diagnostic #480, head 677617a8773057b83ce1b52623541004a744f100, run 47537912442, artifact 15940645440: 77 passed, 1 failed, 398 deselected, 86.5 s. Native cylinder and attached extrusion pattern cases passed geometry and save/reopen/height/pitch edits. SolidCraft CLI 0.54.1 explicitly rejected the native Boss feature with "Boss1 cannot be patterned or mirrored yet". Mandatory Boss acceptance is blocked; no engine pin changes, substitutions, loops, skips or weakened gate. Independent A1 authoring improvements can be prepared without claiming A2 support. Maintainer decision or engine support is required before accepting M1.

## A1a implementation detail

Use an internal operand preparation contract and an explicit private relation check before ownership/configuration preflight. This extra private method preserves prior unsupported-operator behavior and diagnostics without adding family-specific dispatch to Shape. Prepare immutable receiver snapshots and validate all steps before one atomic authoring commit. Placed operations retain non-root identity tokens, including composition/copy transformations; their owner is checked on application. Named feature capture is prepared before the commit and restored on failure. Public signatures and serialized source_step semantics remain unchanged. Source tokens are not serialized.

A1a first source checkpoint 908ec06f8c98fc8de6180de6b468a3d3a181eba9, run 47539212125: 1296 unit tests, 68 integration tests, 257 tooling tests (9 skipped), 5 architecture tests, API inventory and test contract gates passed, 59.0 s. Earlier iterations caught a shadowed dataclass field and formatting before runtime, then missing Given/When/Then test documentation after all 1296 unit tests passed; all corrected without changing the checks. Additional rollback, foreign support and already captured feature tests complete the reviewed negative-case matrix.

## A1b — receiver history source checkpoint

Maintainer confirmed on 2026-12-05 that SolidCraft itself does not support Boss patterns. This corroborates the F0 result; it is not acceptance of a changed milestone scope, and does not authorize an emulated Boss. Continue the backend-neutral work independently.

Introduce the neutral Lineage descriptor and explicit continuity. The existing origin hierarchy supplies default modifier ancestry; placement implements the small structural lineage contract independently because placement does not satisfy the symbolic origin contract. Receiver traversal never enters tool history or crosses independent-body boundaries. Legacy cut/direct-revolve indices still use the contiguous Boolean/Hole subset and cut-first ordering. Exact source-key and offset resolution are internal groundwork for A1c, not public pattern or native support. Add isolated IR tests for identity, repeated applications, branches, boundaries, legacy ordering and cycles. Qualification pending; no native run requested.

## A1c — exact applied pattern selectors

All four pattern methods delegate to the internal Operand source-key contract and common receiver resolver. Exact named Feature and contiguous legacy source_step selectors retain their existing wire format. Other eligible operation results use an optional receiver-spine operation_ref (no serialized process tokens). Multiple selectors, equal-but-distinct objects, foreign ownership and noneligible offsets fail before registration. This is neutral source selection, not native capability qualification. Until A2 proves native realization, SolidCraft explicitly rejects operation_ref during backend translation instead of interpreting it as whole-body repetition. API inventory records the widened source type and explicit Boss limitation; existing usage examples are unchanged. Add source-only frontend, IR and backend fail-closed tests. A1b exact-head CI was not yet visible when this work unit began; no full native run requested.

## Current dev reconciliation

Integrate accepted module-ownership Change 0197 from dev de9e848ae74aadef214cc194fc7a1181605f4c9e. Its tooling and workflow migration does not overlap M1 product source or tests. Only build.yml overlaps; retain this branch's existing cheap source-only draft configuration and branch name. Use the accepted module infrastructure without changing it. The prior candidate had no visible PR workflow run while dev had diverged; reconcile before further qualification. No accepted step marker or immutable evidence changes.

## A1d — bounded named and provenance policies

Consolidate naming and suppression eligibility in neutral history. Feature references reuse the unchanged legacy selector view. Modifier names and pure join operands follow explicit neutral relationships rather than reimplementing left/source traversal. Configuration and authored contour provenance deliberately retain their existing ability to follow copy/mirror ancestry (unlike feature-seed selection); neither claims native topology continuity. SolidCraft shell ancestry retains its existing stop policy for independent bodies, rotation, intersection and newly unqualified pattern selectors. Add narrow regressions for separate eligibility, copied configuration ancestry and observed shell face identity. The first reconciled A1b/c CI run 47542346100 stopped at a missing protocol docstring (lint 0.1 s); 47542463659 stopped at the exact Ruff format diff (format 0.1 s). Corrected both without changing gates. No native run requested.

The next cheap run 47542582333 passed lint, format, API preflight and type checks, then correctly rejected the new IR history dependency in the explicit architecture import inventory. Add only the reviewed neutral history imports for the exact owning modules; retain all layer checks. Independent module workflow 47542582293 succeeded. No test gate is removed or bypassed.

## A2a — unified planned feature identity

The A1 source gate 47542763376 passed all five architecture checks and reached unit tests. It stopped at 322 passed because the cycle-test setup incorrectly constructed a primitive BodyMoveIR; corrected the fixture to start from a valid composite (602ae4c2), then deliberately inject the cycle. No production validation changed.

Normalize all legacy named/direct selectors to the exact selected authored node and one ordered native feature span. Mark only target-bound feature-producing commands whose operation matches the selected geometry; do not silently bind a final transform. Preserve the existing direct-only composed-cut lowering rule separately from named feature selection, so named compound cuts keep their existing combine plan. Keep relative-placement scheduling unchanged while using neutral material dependencies for the old material traversal. Runtime binding already inspects a requested feature once; reject negative feature identities as invalid as well. A2a is source-only; operation_ref remains explicitly unsupported pending A2b. Separate typed-plan regressions compare exact named/direct spans and preserve the named-composite behavior.

A1 complete source checkpoint at 602ae4c227a9be58806a86beb1bdc80d8644289d, run 47542979513: 1334 unit, 68 integration, 261 tooling (9 skipped), 5 architecture; API preflight/inventory, test contracts, API examples and docs generation passed; 67.8 s, no CAD. This establishes source-level A1a–A1d, not M1 native acceptance. Proceed to isolated A2a source-plan qualification.

A2a checkpoint 372a4e36, run 47543186582: 1336 unit, 68 integration, 261 tooling (9 skipped), 5 architecture; API and test contracts passed; 52.9 s, no CAD.

## A2b — scope clarification and direct additive native pattern

Issue #475 was updated by the maintainer at 2026-12-05 16:23 UTC: the Pi requirement is a joined sketch extrusion followed by feature repetition (2 × 2, 58 × 49 mm), not a native Boss feature. This supersedes the mandatory Boss gate stated in the F0 checkpoint. Retain the F0 failure and explicit unsupported Boss behavior. Do not emulate it or weaken other Boss tests. Body-pattern union (#483) remains separate.

Initially qualify immediate native rectangular repetition of a direct cylinder join or exact face-attached extrusion join. Require one target-bound native cylinder/extrusion join command, no tool body, and the selected feature's exact native result. Other new source/mode combinations fail closed; existing qualified legacy modes remain unchanged. The native tests must independently establish geometry, exact timeline binding, saved-document reopen and independent height/pitch regeneration. No step allocation or acceptance until the required gates are satisfied.

Add a public Forge native regression for the cylinder, rectangular attached sketch and concentric-circle annulus. It verifies the actual native seed identity, one target, absence of combine/body-pattern substitution, four independent stations, volume, bounds, saved reopen and three independent parameter edits plus restoration. Annulus uses the existing default sketch extrusion with no profile coordinate picks; qualification must establish its actual region behavior rather than assume it. The annular fixture uses a small independent plate, not the consumer Pi assembly.

A2b focused qualification: exact head 10a8a447, run 47543826690 passed: 1338 unit, 68 integration, 265 tooling (9 skipped), 5 architecture and 138 native (338 deselected), 150.6 s total including 84.53 s native. Cylinder, rectangular sketch and concentric-circle annulus public cases each passed, including saved edits. Initial format-only failure 47543596118 and follow-up format regression 47543721515 were corrected before requesting CAD. The first public fixtures do not yet exercise the shell floor. Add an exact representative rounded 95 × 66 × 24 tray with inner-floor annular join, 2 × 2 at 58 × 49, independent wall edit as well as height/pitch edits and bore/floor ray verification. Also add backend rejection cases for rectangular box, linear cylinder, intervening move and native Boss. Update API usage with the qualified simple annular example. Retain the focused gate before final full acceptance.

## S98 final candidate — 2026-12-05

Maintainer requested completion and merge to dev after reconciling current documentation. Assign next unaccepted S98 to M1, moving the proposed sheet-metal/stabilization slots to S99–S102; no accepted snapshot changes. Focused 8c4f1d8d / run 47544311683 passed all four additive native cases including the rounded shell floor; 1341 unit, 68 integration, 265 tooling (9 skipped), 5 architecture, 139 native (338 deselected); 220.7 s total, 129.34 s native. Previous candidate 59996cb8 stopped at formatting (1.1 s); fixed without CAD. Adopt latest accepted dev 1bc093462d607cae42568564e31aff1ba20902dc (Changes 0199/0200, no overlapping product paths). Update canonical DHF SPEC/BKS/VER and TEST links, architecture, design log, plan and separate step report. No Hugo refactor changes. Full primary gate with no model selection remains required; no acceptance claim before merge and archive.

## Final PR qualification and merge-policy correction

Full primary gate 47545559957 on c4759fa5 against dev 1bc09346 passed: 1341 unit, 68 integration, 265 tooling (9 skipped), 5 architecture and 460 native passes across three primary lanes, 221.6 s. API validation, independent module checks and Pages passed. /merge on PR #478 was refused because refactor/ is not an allowed temporary branch prefix. Preserve the qualified code, correct only the branch configuration and record this evidence, then open a successor PR on step/0098-generic-operations and qualify the exact new head. No merge-policy changes or bypass.

## Accepted S98 — 2026-12-05

Successor #490 on the allowed step/ branch passed full primary 47547381723 (239.2 s) and merged by repository policy using squash at 3ae10e9d2c098ee1ea34cee33d9f3141cd362a55. Permanent qualification 47548010284 passed (193.3 s; 1341 unit, 68 integration, 265 tooling with 9 skipped, 5 architecture and 460 native passes), published 7ac1be7a7320e7d67b4f7d02e0583df7c43437aa. Archive job succeeded, snapshot/step0098 at b0564bcb674c25f75cdb25e541a5f54f312d210b read back. Extended 47548411178 passed three tests (64.8 s). The prior failed merge-policy invocation was only the unsupported branch prefix; no policy change. Current-dev report updated without modifying the archived snapshot. No consumer pin or production change; #487/#489 are subsequent work.
