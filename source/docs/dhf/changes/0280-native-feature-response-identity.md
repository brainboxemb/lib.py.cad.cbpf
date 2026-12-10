# Change 0280 — Native feature response identity (S118, #618)

Maintainer-approved continuation of #597 after accepted S117 source
`230e01352ee5bb603ff06154f0e02edd60b2a18f`, permanent run 47827977257 and snapshot ff4778db.
Production SCPF parity pin remains 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
No public API, IR, geometry or ownership contract change.

## Design impact and checkpoints

1. Integrate exact #616 test-track payload; synchronize step.txt, build.yml,
   ci.yml and design log for S118. Preserve the accepted snapshot.
2. SolidCraft 0.57.0 structured solid.cylinder and solid.cone output
   schemas (FeatureResult) require feature and name. For root-level
   unnamed applied cut pattern sources, consume these observed fields
   directly rather than inspecting the just-created feature by ID.
   Preserve explicit named/configuration, suppressed and component-owner
   observation paths. Reject malformed identity/name; do not infer names
   or hide malformed responses with fallback calls.
3. Preserve existing native transition validation, saved-edit geometric
   oracles and exact pattern source identities. Add cheap negative response
   tests and assert the composed-cut native trace has no redundant
   timeline.inspect calls for the eight cylinder/cone sources.
4. Investigate broader response schemas and native face fillets against
   exact owner/selector/replay semantics. Do not remove unrelated guards
   or claim equivalence before evidence.
5. Run cheap gates, then current-head/base primary qualification and
   governed merge, permanent evidence and immutable archive.
   Measure actual wire calls and code changes; report any deferred slices.

Native reference: tool.cad.reference/dev, reference/solidcraft/versions/0.57.0/describe/solid.cylinder.json and solid.cone.json.
The published output schema defines name as the new feature's name.
The S117 audit and independent trace corpus (#597) provide candidate
evidence, not acceptance. Configuration's name-to-ID verification remains.

## Maintainer scope correction — 2026-12-07

Executor decomposition is a primary S118 acceptance criterion, not a later
milestone. The maintainer explicitly confirmed this after the first native
response slice qualified (head 3f24316b, run 47833550408). Net source line
reduction is **not** an acceptance criterion.

Ordered work packages:
1. Separate native execution context (session, typed command evidence and
   owner-local namespace) from the backend lifecycle. No dependency on the
   backend object or generic delegation/mixin.
2. Extract cohesive sketch, solid, assembly and parameter executors. Each
   receives explicit execution context and any actual dependent executor.
   Solid execution owns its shell lineage and per-plan body ledger; assembly
   owns traversal and native occurrence bindings. Keep the existing
   configuration, drawing and presentation command/validation owners rather
   than duplicate them merely for file symmetry.
3. Examine the remaining solid loop for separable sheet, topology and
   feature-binding responsibilities; extract cohesive handlers where they
   own real invariants. Preserve command order, exact native observations,
   parameter failure invalidation, drawing identity and embedded transport.
4. Verify one-way dependency graph and independent executor entry points;
   retain existing tests and exact #616 payload. Requalify all layers on
   current head/base. Native simplifications remain independently justified;
   face fillets require saved-edit and selector equivalence before replacement.

S118 is not complete merely because one native optimization passes.
No change to the public API, neutral IR or accepted S117. Do not mark the
PR ready or merge until executor boundaries are implemented and qualified.

## Executor checkpoints

- Four execution owners and explicit context qualified on head e2460b8,
  run 47837872916: 1542 unit, 95 integration, 512 primary native and all
  other qualification layers passed. No public API change.
- Next candidate additionally separates sheet-metal operations and demanded
  topology/provenance from the solid loop, with direct scripted executor
  tests. Retain the same observation and mutation order and requalify this
  combined candidate before promotion.
