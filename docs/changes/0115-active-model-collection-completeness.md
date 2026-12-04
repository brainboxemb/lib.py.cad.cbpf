# Change 0115 — active model collection completeness

Tracking #201, #374; existing approved fail-closed collection policy.
Baseline S85 dev 84b660a9d8fe6f9395efd8960895653f5ddeac47. No modeling
milestone or runtime/source change.

## Observed regression

Focused draft #382 run 47345377498 passed static checks but aborted native
collection: `Unmapped model test modules: {'test_imported_constants_native.py'}`.
S85 registered the new native test in qualification.yml but not the focused
collection config. Full qualification can pass without checking this
invariant, leaving focused development unusable. Do not waive it.

## Work and acceptance

1. Map the S85 public imported-constants native regression to existing
   dimensioned-constants, parameters and patterns collections. Its actual
   model builds a Box linear pattern using imported ordinary fixed numbers;
   saved edits check parameter table, count, bounds, volume and placement.
   Record the exact test path in the existing dependencies map.
2. Add a cheap tooling test for the active root layout: load/validate the
   actual native module inventory and compare the union of collection
   members. No CAD runtime, no historical checkout, no new selection
   algorithm or historical gate. Existing focused pytest collection check
   remains the exact-node authority.
3. Prove the static gate passes and rerun a focused collection on the actual
   source. Do not claim a partial run is full acceptance.
4. Stage for a compatible modeling milestone; exclude build.yml, rerun full
   exact-head qualification and archive normally. Never merge code onto
   frozen S85 or modify its tag.

REQ-004/023: earlier detection of an existing configuration invariant.
No changes to native proof scopes, tests, runtime, or CAD semantics.
The root-layout risk comparison still assumes a previous step directory;
address that separately under #201, not by weakening conservative fallback.
