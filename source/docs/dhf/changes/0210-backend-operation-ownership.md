# Change 0210 — M2 backend operation ownership (#506)

Maintainer approved S101 architecture continuation 2026-12-05, following the S100 reconciliation. This is the change-first execution contract. Accepted baseline S100 a9668ebd, snapshot b17d4678. No API or IR change, no native capability expansion. B1–B4 and C1–C3 are one acceptance milestone; retain final full and permanent gates. The implementation sequence and acceptance criteria below are adopted from reviewed design PR #477, revision f65c61cf.

## 1. Verified baseline and dispositions

- S98 M1 accepted: 3ae10e9d; permanent 47548010284 and extended 47548411178. Shared backend core contracts, neutral receiver continuity and exact applied-operation source binding are implemented. The immediate rectangular additive cylinder and face-attached extrusion subset is qualified. Native Boss pattern remains unsupported in SolidCraft 0.54.1; do not reopen A2c or add a frontend workaround in M2.
- S99 accepted: 2b337058; permanent 47551523473. Assembly dependency planning is now a separate backend/core/assembly.py owner; all definitions, linked occurrences and captured placements are realized in their qualified order. The independently observed owner membership checks remain mandatory.
- S100 accepted: a9668ebd386b1858b1803d767fb71b290a026807; full PR run 47557142175 (161.8 s), permanent 47557561044 (242.9 s), archive job 145792757199; snapshot/step0100 at b17d46787812aecd44dfc4d9e02e8a6fe316f5cc. Permanent evidence: 1366 unit, 69 integration, 281 tooling (9 skipped), 5 architecture and 469 primary native tests. Actual consumer migrations remain separate.
- S100 implements owner-local explicit factory reuse, fresh identity pose versus copy-time inheritance, immutable presentation variants, and standalone/imported root parameter binding. #493 reuses one qualified pattern-eligibility predicate in shell lineage and lowering. #494 native counter discrepancy is independently reproduced; reporting semantics remain open. No M2 fix to counters, shell scope, instancing API or assembly behavior is proposed.
- Current canonical DHF paths are docs/dhf/{changes,architecture,specifications,verification,risks}; step reports in docs/notes/step-reports. Infrastructure lives in independently owned modules. Documentation/Pages work through Change 0207 is integrated in S100. No change to those modules or historical archives is part of M2.

## 2. Concrete residual evidence (source at a9668ebd)

| Current owner | Observed responsibility and issue | Proposed owner |
| --- | --- | --- |
| backend/solidcraft/translators/shape.py, ~1412 lines | _realize_geometry at 454–1023 combines primitive, pattern, modifier, transform, sketch and Boolean lowering; _apply at 1024–1073 has a 13-type exclusion list for direct native application | Keep ShapeTranslator as traversal, scheduling, final metadata coordinator; extract only cohesive native operation families |
| same, _realize at 360–434 | Exact demand tracking and copy scheduling already exist, including S98 feature spans, named feature metadata and source eligibility | Preserve one owner; do not replace neutral history or add a second memoization store |
| same, BodyPatternIR branch 489–571 | Exact applied span, ancestry, seed restrictions, count and native argument mapping; shell shares pattern_sources.py eligibility | Extract pattern lowering into one module; keep the shared predicate and current feature-vs-body semantics |
| backend/solidcraft/backend.py, ~2034 lines | _execute_solids at 689–1280 contains preparation, native mutation, validation, feature bookkeeping, topology observation and presentation | Ordered executor retained; pure native result contract moves out |
| same, 1020–1230 | Named feature is recorded before final body identity, owner evidence and join validation complete. Pattern feature ID checks only exact int, whereas several other operations also require nonnegative value | Prevalidate current body and feature transition together; preserve exact existing effect policies first. Treat feature-ID domain harmonization as a separately documented validation decision, not a silent behavior change |
| same, _result_bodies at 1921–1987 | Already a pure body-list/effect check, mixed with class-specific checks in executor; document-level bodies can include other component groups | Move this logic unchanged first. Explicit command effect owns additional requirements; never assert global body-set equality |
| backend/core/execution.py, 85 lines | Generic BodyExecution.record and record_feature mutate separate maps; existing shared class owns ordered live handles | Reuse existing ledger with one prevalidated atomic recording path for a solid operation; do not add SolidCraft fields to core |
| backend/core/assembly.py, 66 lines | Already folds logical poses and schedules fresh/inherited occurrences independently from native copies | Out of scope for extraction. Keep the S99/S100 ordering, owner evidence and exact copy/instance semantics |

Counts above are approximate source lengths, not a productivity target. M2 is not a class-per-operation rewrite or directory renaming exercise.

## 3. Revised implementation sequence

B1: move existing immutable plan DTOs (PlannedCommand, AttachmentPlan, JoinEdgePlan) into a cohesive plan module with exact identity aliases. Preserve public ShapeTranslator methods, return shape, command indices, target/tool ordering and every metadata field. A per-plan context may expose only the existing realization/emission/source-span dependencies. Keep _CopyPlan and one command list in their current coordinator. Retain symbolic ScalarXYZ semantics; no float conversion.

B2: extract pattern lowering first, including its exact source span and unshifted-owner rules, then the native modifier family. Shared pattern_sources.py remains the eligibility owner for both translator and shell lineage. No native calls from planning. Use one explicit adapter-local dispatch, with functions or family objects only where they own behavior; do not add a framework merely for a smaller file.

B3/B4: extract Boolean and transform lowering, preserving direct joins, composed cuts, mirror/remove adjacency, liveness, names, applied feature span and symbolic coordinates. Replace the direct-primitive exclusion list only after proving its currently qualified decision table including AttachmentIR, AlignmentIR, tracked copy dependencies, unsupported geometry and sketch-derived tools. Keep existing extrude/revolve/loft and primitives3d owners. Do not combine with package-wide relocations or add separate dispatch layers.

C1: extract _result_bodies into pure adapter validation; keep the previous internal alias if required by existing tests. Record exact response shape exceptions, including rename's body/name response. Use table-driven adversarial tests of existing rules before moving command-family checks.

C2: migrate explicit new/update/combine/copy/pattern/rename/remove result effects. Require prior exact target/tool and live handles; do not guess native names or synthesize missing evidence. Carry completed-group collision, observed owner query condition and mirror-removal exception from S97/S99 unchanged. For component expected-name mismatch use the existing independent owner query; do not introduce new queries on matching-name paths. Preserve single- and multi-result scope, exact pattern cardinality and sketch join identity.

C3: prevalidate body and demanded feature transitions before committing local ledger state. Timeline.inspect and demanded join/owner checks must succeed first. Make failure of record leave both body and feature bookkeeping unchanged. Configuration names, suppressed-feature tracking and evidence lists are not independent successful operation commits. Preserve feature evidence order and multiplicity, raw trace, and error codes; no native rollback or retry promise. Native may have already mutated the document on an invalid reply. Keep existing recovery/lifecycle. Do not move unrelated sketch compilation or assembly scheduling in this package.

Proposed contract ownership:

    ShapeIR -> ShapeTranslator (one plan / one dependency state)
            -> family lowering (typed PlannedCommand / exact indices)
            -> SolidCraft ordered executor (prepare, execute once, observe)
            -> adapter result validation (pure proposed transition)
            -> BodyExecution (atomic generic ledger)
            -> existing post-operation topology/presentation/configuration

Use existing BodyExecution, Command, ShapeTranslator and shared history owners. No new public API or neutral IR fields, no changed native command sequence for existing cases. No SolidCraft handles in frontend/IR.

## 4. Verification plan

- B1–B4: independent expected typed plans including all metadata (not just to_dict), aliases, prior indices, exact feature span, liveness and copy order; retain current public IR fixtures. Compare existing direct/named/whole-body patterns, cut and additive patterns, mirror/remove and detached cut plans. Do not generate expected outcomes using candidate code.
- C1–C3: pure response matrix and scripted connector checks: missing/duplicate lists, collision, unrelated changed/removed body, invalid pattern count, expected-name mismatch with/without owner, rename collision, invalid dependent mirror removal, demanded feature observation fails, failed transition leaves both ledgers unchanged. Preserve existing error codes. Query count and request order unchanged on valid paths, especially observed owner checks. Negative tests must not imply native rollback.
- Keep S100 compact native instances and shell-pattern regressions, S99 nested mirror/copy regressions, existing saved-edit/configuration and presentation coverage; #494 telemetry is recorded, not altered. Select relevant existing collections for one intermediate native checkpoint only if useful. If inferred dependencies approach primary inventory, proceed directly to full primary after cheap checks.
- Current source layers and existing qualification.yml/model-collections.yml are authoritative. Use current test owner paths, no new framework. Existing test identities and assertions retained. Cheap gates before native; full exact-head/current-base and permanent qualification/archive at acceptance.
- Compare public contracts and selected native sequence against pinned production Forge v0.27.0 1d9881646f95a57124f08dee5126a8f66c441a10 (historical comparison); S100 is the actual preservation oracle. No production modification or assertion of parity beyond qualified behavior.

## 5. Acceptance and scope decision

M2 is assigned to S101 following maintainer approval; proposed sheet-metal and stabilization slots shift to S102–S105. M3 (frame/scalar ownership) and M4 (residual family cleanup) stay separate and conditional. No unrelated consumer migration, #494 reporting fix, new modeling syntax, or test/Pages track work.

Completion requires evidence of eliminated duplicated responsibility, stable public API/IR, exact native plan and observed identity/geometry parity, verified atomic local ledger failure behavior, one governed squash, permanent qualification, snapshot and retrospective. Mere relocation of branches is not acceptance. Record actual changed owners, removed code and comparable trace counts, not invented speed gains.

Next action: B1 source-only implementation, then ordered M2 checkpoints. Refresh accepted baseline and live overlapping PRs before any source edit.

## B1 checkpoint

Move the three immutable plan DTOs verbatim into translators/plan.py, preserve exact shape-module class aliases. Existing plans, metadata, native lowering and command binding unchanged. Add identity test and explicit layer allowlist. No new mutable plan context until extraction proves its narrow required interface. Source-only gate.

## B2a checkpoint

Extract native pattern lowering, including source ancestry, exact immediate additive seed constraints, parameter mapping and feature/body cardinality. A narrow PlanContext exposes only realize/emit/step/feature_indices over existing coordinator state. No second memoization store. Preserve the existing diagnostic and shared shell eligibility owner. Plan output is still one existing integer operation index; avoid introducing a redundant PlannedResult until a family actually needs it. Source-only gate covers existing independent pattern contracts and old DTO import identity.

## B2b checkpoint

Move native plastic, hole, shell and edge-modifier lowering together with their exact named/join edge provenance and hole option helpers. The family uses the same PlanContext, plus the existing injected extrusion translator for contour provenance; no raw mutable command list or copy state crosses the boundary. Preserve all exact metadata, diagnostics and original order. B1/B2a first gate 47559056193 stopped at three Ruff formatting differences (lint passed); apply those exact corrections before source qualification. No native run for these moves alone.

## B3a checkpoint

Move rigid transform and rename/mirror/remove lowering to its own owner. Extend PlanContext only for deterministic historical mirror source name reservation, reusing the existing copy plan. Preserve numeric matrix versus symbolic axis-angle behavior, adjacent exact mirror/remove and post-mirror move, and all metadata. No new geometry behavior. Source-only checkpoint with B2b.

Exact B1/B2a source checkpoint 618fa9b4 / 47559142650 GREEN: 1367 unit, 69 integration, 281 tooling (9 skipped), 5 architecture and API/docs checks, 68.5 s. Proceed with already prepared B2b/B3a; add independent exact named mirror typed plan (physical temporary source, indices and metadata). No native run yet.

## C1 checkpoint (independent preparation)

Extract the existing pure body response validator verbatim into results.py; backend retains the exact private alias and valid/invalid behavior. Add explicit response matrix for new, combine, mirror-dependent removal and move, preserving document-level body list scope; corrupted lists, missing/foreign effects, collisions and dependent mirror mismatch reject. No schema expansion, stricter feature-ID rule or query change. This is independent of remaining Boolean lowering; integrate after the current source checkpoint.

B2b/B3a run 47559402855 stopped at two formatting differences after lint passed, no CAD. Correct exact formatter feedback. Combine independent C1 pure extraction and response matrix in the next source checkpoint, then proceed to Boolean lowering and atomic transition work.

## B3b checkpoint

Move the complete Boolean lowering family (applied extrude/revolve/loft, detached multi-region cut, composed primitive cut span, observed-support attachment, ordered join/combination) and its private history helpers. Replace both identical exclusion lists with positive PrimitiveIR/AttachmentIR/AlignmentIR eligibility, equivalent over ShapeIR's validated exhaustive geometry union. Registered primitive translator still owns capability rejection. Keep exact copied-tool independence, parent position and explicit composed-cut centers. Context exposes only real required dependencies; one shared copy/span store remains. Source-only test gate before native.

Review the extracted Boolean file against the original before pushing: all six historical-cap receiver operation types imported explicitly; remove the old helper completely. No duplicate history owner.

Exact combined B2b/B3a/C1 source checkpoint e09da362 / 47559629598 GREEN: 1381 unit, 69 integration, 281 tooling (9 skipped), 5 architecture and API/docs checks, 63.7 s. Three cheap format-only failures occurred across initial grouped edits; corrected without CAD. C1 independent positive/negative result matrix and exact named mirror plan passed.

## B4 checkpoint

Complete extraction of standalone extrusion/revolve/loft planning while retaining their existing family translators and exact Profile naming. Share one post-feature move instead of three duplicated branches. ShapeTranslator retains primitive dispatch, one direct family selection, copy traversal, exact dependencies and metadata. Use direct family dispatch rather than adding a second wrapper/registry hierarchy; all required native argument construction is family-owned. No speculative PlannedResult wrapper around the existing exact integer result; multi-feature spans remain in the single established copy/dependency state. Source gate for B3b/B4, then C2/C3 and combined native verification.

## C2 checkpoint (prepared independently)

Extract command-specific new/update/combine/copy/pattern/rename/remove result effects into pure validate_transition with a typed ValidatedTransition (identities, consumed handles, optional feature, optional observed-owner requirement). Do not duplicate the typed native command family with an artificial second enum. Retain the C1 list validator and historical pattern feature-ID domain; no silent validation widening/tightening. Only the executor can satisfy owner evidence and demanded join topology. Valid native query sequence unchanged; an invalid pure effect can now reject before unnecessary owner/join queries. Stage atomic ledger recording in C3. B3b/B4 lint caught CylinderIR still needed for observed-support attachment; restore its import. No native run yet.

## C3 checkpoint

Extend existing neutral BodyExecution.record with optional feature binding and validate both before any ledger mutation. Legacy staged record_feature API remains for Mitcad; SolidCraft now stages feature/configuration/suppression, generated face and shell observations until the validated body+feature commit. Preserve original feature result list order and multiplicity. Extract pure fallback owner membership check; executor retains component.list request and exact valid-path query ordering. No rollback of native CAD mutations promised. Add independent ledger collision and staged-feature conflict tests. Correct exact B3b formatter feedback from 47560013621 before source checkpoint.

C2/C3 independent pure tests cover component copy fallback vs standalone rejection, exact observed sole owner, rename response schema, body-vs-feature pattern cardinality, feature domain and atomic body/feature bookkeeping. Preserve legacy pattern exact-int-only domain deliberately; harmonization is outside behavior-preserving M2. No new native requests or changes to command serialization. Group B3b/B4/C2/C3 in cheap source gate after correction of previous lint/format failures.

C2 normalization refinement: standard body effect lists are now captured once in immutable BodyResponse tuples, reused for typed effect checks. Rename keeps its distinct schema and demanded features retain operation-specific ID rules. Preserve the legacy result_bodies alias via the same normalized pure path. Add independent mutation-isolation proof. No added native requests.

Combined source gate 47560323842 passed lint/format and stopped at two mypy assignments: inferred one-element rename tuple used by variable-length effects. Explicitly type identities as tuple[str, ...] and integrate the immutable normalized response refinement. Add canonical architecture/design-impact and existing-family VER/TEST links. No test gate weakened; source gate before native.

## Final S101 preparation

Allocate S101 to approved M2 and shift proposed sheet-metal/stabilization slots to S102–S105. Record S100 permanent/archive closeout on live dev only. Keep the existing 41 exact-wire solid examples and assembly fixtures unchanged. No collection restriction in the final primary gate, because broad planner and executor changes affect nearly all primary families; skip a redundant focused native run after complete source acceptance. Candidate remains unaccepted until full exact-head/current-base and governed permanent/archive gates.

Exact combined source checkpoint ccdcbeddb / 47560598286 GREEN: 1398 unit, 69 integration, 281 tooling (9 skipped), 5 architecture and API/docs checks, 80.7 s. All existing exact-wire fixtures and new independent typed plan/result/atomic ledger cases passed. No CAD run on intermediate changes. The final candidate changes only milestone configuration and documentation after this source checkpoint, and requests full native primary without collection restriction. Permanent qualification/archive still required.
