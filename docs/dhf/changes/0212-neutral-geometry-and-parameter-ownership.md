# Change 0212 — M3 neutral geometry and parameter ownership (#509)

Maintainer approved Step0102 on 2026-12-05. Baseline S101 af9402ea, permanent qualification 47562251321 and archive succeeded. Tag snapshot/step0101 at 56bb5f62207cb65bb3c36807495e4f7d261041ac has exactly the accepted source tree 6a6398728a4651ad9e762d986bf729c753fcbd4d. Detailed design: #477, 08-s101-reconciliation.md at ad884c96. No change to public API, serialized IR, native capability or production Forge.

## Ordered work and evidence

1. D1a: consolidate symbolic Pose and coordinate math. Preserve existing cardinal snapping, rotation semantics, fresh/inherited pose chronology and native editable guards. Evaluate at matrix boundary; preserve exact parameter identities. Test composition, authored move and numeric matrix. Then validate direct relative snapshots against previously validated roots, including expression structure and declaration identity.
2. D1b: establish shared authored cardinal support calculations for the already qualified primitive/extrusion histories. Preserve direct literal-only reference behavior, occurrence symbolic behavior, existing diagnostics and eligibility vs successful resolution. Retain native observed-face policy, no new topology support.
3. D2: place exact count/angle metadata on existing geometry fields. Traverse generic dataclasses and tuples by identity and role, detect cycles and invalid metadata, preserve scalar dependency order and existing conflict diagnostics. Independent synthetic and real geometry tests.
4. Qualify cheap source layers first, then current-head full primary; governed squash, permanent qualification and immutable archive. Do not waive gates or change native command fixtures. Record actual acceptance and retrospective in step report.

Dependencies: S101 accepted, #509 approved. #505/#504 documentation/test work remains independent; refresh dev before acceptance. No #494 telemetry fix, no M4 or sheet-metal work in this change.

## Design impact

REQ-001/002/003/010/011/013/017: shared neutral symbolic pose and exact field-owned units without backend imports or new serialization. Preserve reference literal/symbolic boundaries and distinct numeric policies; do not infer native topology from bounds. Direct semantic snapshots must match their authored references, not just initial numeric values. Production comparison uses pinned v0.27.0 1d9881646 and source 538faa7e as historical context, with accepted S101 as the preservation oracle. No new parity claim.

## Acceptance

One Pose owner, shared qualified datum math, no concrete geometry dependencies in parameter traversal, exact parameter identity and existing native/observed contracts. All existing tests and unique assertions retained (internal pose tests additionally assert preserved expressions and the former numerical matrix). Full source/native and permanent/archive gates required.

## Source checkpoints

D1a-1: one symbolic Pose and shared coordinate operations; preserve numeric identity-copy decision at planner boundary. Existing backend pose tests retain numeric matrix checks and now additionally assert exact declaration identities. D2 implementation prepared independently during source CI: field metadata on six geometry modules and generic identity/role traversal, six new independent tests. First draft run 47563193960 stopped before tests: root ci.yml still selected S101. Correct the milestone owner selector (no gate changes). D1a-2 validates relative snapshots against the prior owner prefix; rejects same-name/different-declaration expressions, forged coordinates and rotations. All checkpoints are candidates until qualification.

D1b-1: the existing Anchor selector owns cardinal normal mapping; Frame owns cardinal orientation; Box, Cylinder and Sphere expose qualified local supports distinct from world half extents. Direct primitive reference still checks every dimension for literal-only inspection; symbolic occurrence supports retain the qualified expression tree (including the existing sphere diameter/2 form). Other primitive families remain unsupported; backend face selection uses the same cardinal mapping but keeps independent observed topology policy. Native through-cut origin and eligibility remain adapter-owned: the signed-height expression and cut whitelist are not equivalent to general authored history. Fixed the sole Ruff format finding from 47563448600 before this checkpoint; lint had passed, other layers had not run.

D1b-2: qualified extrusion interval and exact profile-side support now belong to ExtrudeIR; LoftIR owns qualified cap extent; shared scalar maximum and neutral coordinates eliminate duplicated arithmetic. Both existing coefficient policies remain explicit (occurrence cardinal snap, rigid shape literal coefficients). Geometry history dispatch remains closed and retains eligibility vs resolution. The backend observed-face whitelist remains separate because it is not equivalent to authored datum history; no new native capabilities. Existing exact profile and signed-cap tests remain the oracle. New tests distinguish local cylinder supports from world AABB, symbolic/literal primitive reference boundaries, unsupported cone and symbolic sphere expression preservation.

Source run 47563804908 passed lint but stopped at two formatting differences in coordinates.py and shape.py. Apply exact formatter feedback; do not invoke CAD before the complete source gate passes. Earlier run 47563669709 was superseded by the completed D1b implementation. S101 permanent and archive exact tag/tree independently checked; step report and authoritative plan reconciled here without rewriting its immutable snapshot.

Source qualification 47564338147 at 6a3acc24 passed all selected layers in 67.7 s (1419 unit, 69 integration, 281 tooling with 9 skipped, 5 architecture). The two preceding runs exposed a variable typing collision and an outdated internal numeric Pose.position assertion; both corrected without reducing coverage. Full native qualification pending.
