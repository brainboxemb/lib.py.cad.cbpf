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
