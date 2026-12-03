# Change 0080 — bounded second adapter after native feasibility (proposed)

Status: design for review; no public adapter implementation or result type change authorized by this document. #210 / REQ-015. S56 accepted a19f64cadac20eaa687d1d0094aa9c4fb2308638. Native Mitcad 0.79.0 experiment #239 run 47054212409 passed Box→fillet→Hole, actual face and edge names, analytic bounds/volume and saved height 10→14 / bore 6→8. All 300 native tests passed; the focused run was red on formatting only. No public Forge adapter proof yet.

## Proposed bounded integration

Use existing Forge.configure_backend(Backend). Add a concrete Mitcad adapter under backend/mitcad, independent of SolidCraft. The existing frontend and IR remain byte-identical where possible. One authoring example: bottom-anchored Box 60×40, symbolic height, vertical fillet 2, centered Hole(d=..., through_all=True).on(body.top) applied with +. Compile once to the same neutral ModelIR; execute on both adapters with independent runtime pins and actual saved edits. First support is one owner, one solid root, Box with supported anchor, vertical fillet, simple centered face-relative Hole; explicitly reject other operations before native mutation. No temporary model replay, numeric parameter freezing, arbitrary through-all cutter or SolidCraft command translation. Keep native Mitcad protocol/document/session ownership separate from transport.

Use shared BodyExecution[str,str] for observed live body identities and feature history, shared select_planar_face over normalized actual observed face geometry. Mitcad face aliases map to one record; preserve each distinct record and query all pages, do not use first filtered hit as proof of uniqueness. Native edge selection uses actual line endpoints. No new generalized edge abstraction until both adapters require it. Native topological face IDs, body UIDs and feature UIDs remain adapter-scoped.

## Result contract decision

Current ExecutionResult.created_bodies is tuple[str,...], created_features/created_sketches are tuple[int,...], and assembly records also assume ints. Mitcad returns feature UIDs as strings (e.g. F-number native labels). Do not cast, fabricate or discard these IDs. Proposed narrow change: created_features and created_sketches accept int | str native identities; preserve SolidCraft integer values unchanged, and document adapter-scoped identities. BodyMeasurement.name must remain actual native display label; map opaque UID separately or use an explicit handle field only if consumers need it. Keep assembly/occurrence result structures unchanged for this first single-owner proof; unsupported component operations fail explicitly. Review this public execution-result type widening before implementing.

## Gate

Same authored script and IR, distinct native adapters, native evidence not simulated. Verify exact body identity, one closed solid, bbox, analytic volume, real native hole wall, actual feature history, save/reopen and independent dimension edits. Prove missing/ambiguous planar reference handling, unsupported IR preflight, typed native errors, bounded process cleanup, native parameter declaration and actual result IDs. Scripted connector tests verify protocol only. Keep full SolidCraft qualification independent of Mitcad and report native capabilities per version. No release to main from this design.
