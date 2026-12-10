# Change 0331 — I008: batch independent native ray observations

Status: implementation in progress, 2026-12-08. Issue #709; approved test infrastructure program #374 (T10). Base DEV 8b8e3522. No modeling step advancement.

## Objective

Reduce repeated native query transactions within a single unchanged model state. Preserve the actual rays, independent expected results, model states, test identities, qualification inventory and published model artifacts.

## Observed opportunity

The pinned S130 primary evidence at build/dev 31ba4728406c15c5d5186bd28c18792800fac93b (execution 5a428fe0) contains consumer_bolted_flange/session.json and reopen-session.json. The legacy composite-reference test requests two opposing rays per through bore, once per hole, at each unchanged state. Seven requests (14 rays) at initial construction, 73 requests (146 rays) after reopen and eight cumulative edits: 80 requests and 160 rays across ten physical states. Every request is a read of the same body at its respective state. The actual catalog's cylindrical_verification.py already sends all independent bore rays in one view.pick request with strict hit count and per-ray checks. The corresponding catalog model owns its product qualification. No external repository change.

This is a narrower and safer improvement than relocating a complete model test to Extended. The two optional flat rail variants cost only 10.682 s of aggregate per-case time on the latest S130 runner, have distinct suppression semantics, and produce current primary artifact paths. The actual catalog performs its own 28-edit folded-rail verification. The unique flat model checks and their published evidence remain untouched. Hole composition and HUB75 seam loft checks inspect distinct model states; they are not redundant merely because they repeat an assertion helper. Current S130 worker elapsed times 91.8/93.8/88.4/85.9 s indicate reasonable partition balance; no new weight table or scheduler is justified here.

## Scope and implementation

In tests/native_legacy/test_composite_reference_native.py, collect the existing two opposing ray definitions for every expected through bore in the same order. Submit one view.pick request per verified body state. Require the exact rays frame, no warnings, and one null hit for every requested ray; retain failure diagnostics. All wall, parameter, bounds, volume, operation and save/reopen assertions, all eight individual cumulative edits, all source fixtures and other functions remain unchanged. No production, verification scope, model collection, public API, runtime, workflow or test framework change. The temporary branch build.yml may select composite-reference plus required smoke/core for the targeted witness and must be restored before Ready.

## Acceptance

1. Confirm baseline source and fixture hashes and actual request vectors from both pinned session traces; preserve them.
2. Implement only the local test-side observation batching. Run focused native qualification.
3. Compare exact ordered ray vectors by physical state, response validity and all null-hit outcomes against the baseline. Expected structural result: 10 calls instead of 80, all 160 rays and all ten states preserved. Compare unchanged mutation requests, independent expected data and existing save/screenshot paths. No scope or test identity reduction.
4. Record observed per-case and native wall durations without claiming a controlled performance gain from different hosted runners. If runtime rejects the batch or proof differs, restore the original calls.
5. Restore the inherited request; complete full exact-base Ready, ordinary governed DEV integration, permanent qualification, Extended/Pages verification and historical tree preservation. Coordinate with S130 modeling owner; no archive or MAIN promotion.
6. Record the post-acceptance DHF review, measured results and remaining opportunities. Additional model sweep reductions require separate reviewed scope approval.
