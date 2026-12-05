# Change 0202 — Assembly execution planning and native ownership (#487)

Maintainer requested completion of M1 followed by assembly correction on 2026-12-05. Baseline: S98 squash merge #490 at 3ae10e9d2c098ee1ea34cee33d9f3141cd362a55; permanent run 47548010284 in progress at branch creation. This is a draft exploration only, not a new accepted step. No change to #489 public API yet. Do not merge until S98 permanent evidence/archive is accepted and this work has its own allocated step and full qualification.

## Problem and comparison

Native occurrence.copy can reparent a mirrored body to the assembly after an earlier unrelated captured occurrence.move. Existing backend interleaves native creation, copies and captured moves with authored Python order. A coupler-only postponement passed the minimal probe but failed four full HUB75 variants (catalog run 47545314171). Production Forge v0.27.0 1d9881646, assembly.py:784–846 and 1138–1174, realizes definitions/copies before captured placements; numeric copies may receive a direct translation. Direct native replay in #487 supports a placement barrier, not a geometry rewrite.

## Design and first implementation

REQ-001/006/008/009/010/011/014/016: preserve authored geometry, component identity, local owner, copy-time pose, order of relative/absolute actions and editable placement expressions. Do not introduce new public classes or change IR serialization. Plan logical poses before native construction in backend/core, without backend imports or native identities. Keep all existing qualified symbolic restrictions: copying after editable placement remains rejected, as do multiple editable placements. Use the same immutable Pose evaluation and authored PlacementIR expressions. Preserve owner-local references and existing geometry execution groups.

1. Fold the authored tree in chronological order per owner, retaining immutable pose at each copy point and each authored action. Collect the placement intents across the entire document hierarchy, not just the current subassembly.
2. Realize all definitions and linked occurrence IDs in the existing valid owner/dependency order, without captured occurrence.move. Keep native ID binding separate from logical pose planning. No synthetic owner, body or geometry.
3. Replay planned absolute placements in authored traversal order. When a copy has no later explicit placement and its inherited pose is nonidentity, materialize that pose once; when a copy has an authored placement, its first computed absolute pose already includes inherited position/orientation. Preserve observable authored PlacementResult order/count; synthetic inherited placement is not a new authored action. Existing symbolic first placement uses original expressions.
4. Observe native definition membership and linked identities before and after placement; reject invalid ownership rather than return a successful but wrong model. Measure the extra observation cost. Preserve existing geometry ownership and unrelated-body checks.

## Verification plan

- Isolated planner: interleaved nested owners; copy-time source pose distinct from later source pose; copy-of-copy, inherited rotation and relative/absolute moves; identity/untouched copy, first editable translation; original action retained.
- Source/typed plan: all creation and linked copies before any captured placement, correct owner binding and observed result count. Preserve existing tests, exact wire semantics where unaffected. No weakened checks or tolerance relaxation.
- Native: minimal nested mirrored component reproduction with preceding unrelated sibling move; parent has no bodies, exact definitions and three placements, volume/bounds, saved reopen and edit. Include nested shared definitions, parameterized poses and unmirrored controls. Full existing primary gate and consumer-owned HUB75 33 placements / 11 definitions for all four variants; no claim that minimal success proves full consumer acceptance.
- Add canonical SPEC/BKS/VER/TEST traceability and separate step report after the design and native gate are established. #489 fresh instance and immutable presentation variants build on this contract but stay separate.

Decision: first qualify source-only to minimize CAD runtime. No changes to permanent branch, current step marker, merge policy, snapshots, Hugo or consumer pin. This provisional change number follows open Hugo Change 0201; reconcile with live dev before final allocation.

## Source checkpoint

Initial source candidate 6f371f22 / run 47548415601 stopped before checks because build.yml included a risk_reason without a native collection selection. Remove the invalid draft configuration field, not a gate. S98 permanent run 47548010284 succeeded (193.3 s, 460 native passes), publish 7ac1be7a and archive snapshot/step0098 at b0564bcb verified. Implement independently observed native membership before/after captured placement for assemblies containing linked copies, with pure rejection tests. Add exact nested #487 native reproduction and reopen/parameter edit assertions; no consumer pin change. These tests are not yet qualified. Retain the cheap source gate before native execution.

Source gate 47548768355 passed lint, format, architecture (5), tooling (265, 9 skipped), API and all 1350 unit tests. Integration stopped at the old exact-wire linked-copy fixture because it had no component.list observation. Update the three active independent connector fixtures to expect the intended barrier order and explicit membership snapshots; preserve all old placement matrices and copy source identities. Invalid-placement test locates the first actual move rather than a hard-coded request index. Add corrupted-observation integration rejection. Reconcile accepted Markdown-only S98 closeout #492 / 771c0023e26423032f7c6578a231f471f67e2126; no product overlap and no archived fixture edits. Source gate rerun before native.

Add canonical occurrence placement/ownership SPEC, SolidCraft BKS and VER/TEST links. Add native copy-of-copy regression for an untouched inherited rotated pose, retaining authored PlacementResult count while realizing one necessary derived move. Strengthen observed ownership against duplicate native IDs and unexpected child occurrences of newly created parents (root may already contain unrelated design content). Request focused assembly, presentation, parameter, configuration and placement collections with mandatory core/smoke; final full gate and consumer qualification still separate. No #489 API or new step number.

Exact source checkpoint 1365b2cf / 47549060775 green: 1350 unit, 69 integration, 265 tooling (9 skipped), 5 architecture; API preflight/inventory and docs generation passed; 66.9 s, no CAD. Proceed to focused native gate.
