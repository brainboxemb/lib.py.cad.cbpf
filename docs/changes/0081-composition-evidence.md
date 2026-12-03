# Change 0081 — S61 composition qualification gate

Status: bounded implementation direction following maintainer continuation and earlier composition audit request. #210. Source evidence design/composition-baseline-s56.md. This implements the existing proposed composition manifest with exact native test IDs and no extra test runner; it does not claim exhaustive operation-pair coverage.

Priority update 2026-12-03: S58 is the approved direct pattern consumer repair (#242/#244). Composition qualification moves to S61 after accepted S59 build optimization and S60 runtime qualification. Draft #243 must be rebuilt from accepted S60; update baseline case operations to match direct-source Plate, retain separate legacy named-feature proof.

## Contract

A step-local composition.yml (schema 1) lists ordered canonical public operation IDs, selector mode, owner scope, result cardinality, dimensions, and per-backend assertions. Each supported/rejected case declares exact pytest JUnit identities and checks; unverified cases carry reasons, never a green flag. Validate canonical operation IDs against both API bindings and contract paths and check test functions exist in the step. Bind evidence to exact run source SHA and observed CLI version/image digest. Missing, skipped, duplicate, failed or mismatched runtime evidence must not become observed success. Expected rejection is a distinct disposition, not positive geometry support.

Reuse current runner and its cleared output directory, existing JUnit XML and runtime.json. Add a static manifest validation check and backend evidence collection after native tests; emit composition.json. In complete backend runs require every declared proof node, including rejection cases. In focused collection runs report absent nodes as not run, never qualified; do not make a focused run an acceptance gate. Backend failure remains a separate required gate, even if some listed composition tests passed. No historical snapshot changes or duplicate native execution. Existing full active-step gate remains mandatory.

Initial manifest carries the 20 baseline cases and the same authored two-backend model after accepted S57. Explicit gaps remain: general composite/local datum, arbitrary attachment, downstream multi-body, real WIT host, full production sample plate chain, broad Mitcad parity. Add independent production sample plate sequence as a further native regression before claiming its proof. Keep risk-based selection existing owner model-collections.yml; no expansion of every pair. Future operations must review reachable compositions. No public API change.

## Test criteria

Test unknown operation, absent test file/function, duplicate ID, missing/failed/skipped/duplicate JUnit records, runtime mismatch, unverified status, exact source and runtime recording, and focused partial result. Qualify actual S61 full native gate after reconciling accepted S60. Generated evidence must be inspectable and must not rely on manually written status flags.
Accepted S61 #243: exact-head full run 47077600011 passed 1349 tests (75 static/tooling, 916 unit, 51 integration, 306 native, 1 docs), all 25 composition cases. Runner 206.2s, native 146.71s. Merged dev a59f99f01434ff64b75fb6df09dbab1cb492231a. Permanent run 47079988287 pending. #249 remains an explicit composite reference gap, not covered by this acceptance.

Permanent dev 47079988287 green and published: source a59f99f01434ff64b75fb6df09dbab1cb492231a, 225.23s manifest; 19 SolidCraft positive proofs, 6 verified rejections, one Mitcad positive proof and 24 explicitly unverified Mitcad dispositions. All five named gaps remain. No duplicate native run for composition evidence.
