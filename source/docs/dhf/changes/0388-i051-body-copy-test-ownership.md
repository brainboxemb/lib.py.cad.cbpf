# Change 0388 — Body copy collaboration and executor identity (I051)

Issue: #880. Infrastructure track #374, P1.

## Reason and design impact

The flat body-name module mixes authored copy histories, translated plans and Forge collaboration with direct SolidExecutor checks. The first group requires collaboration across source owners. The direct checks concern the allocation of physical body names and validation of observed component membership; no public authoring is required. Preserve both proofs at their existing execution cost.

## Ordered work and acceptance

1. Review the current DEV, the original and destination modules and live PRs. The I048 unit JUnit report contains exactly thirteen cases in ten functions.
2. Add the eight collaboration functions (eleven cases) to the existing `tests/integration/source/test_body_copy.py`. Retain the existing wire evidence function and its artifact writes. Adjust the two relocated fixture paths to use the destination's existing root path. Preserve the copied-body order, target and source identities, diagnostic assertions and authored model inputs.
3. Add the two direct executor functions to the existing `tests/unit/backend/test_execution_owners.py`, using the direct imports already present there. Preserve the independent observed component tree, both physical-name cases and all membership rejection cases. Add descriptions to the moved functions; do not introduce new helpers or VER claims.
4. Review the exact diff, run draft checks and compare all eight full JUnit reports after eleven unit-to-integration and two within-unit mappings. Recheck the current DEV and exact merge tree before Ready; verify permanent and Extended evidence.
5. Record observed acceptance in the existing plan. No change to product, CAD selection, runtime, qualification gates, S136 or accepted snapshots. The full primary total remains 2,934; no speedup is claimed.

This scope does not overlap I049 or I050. The embedded connector module is deliberately deferred because #645 modifies it.

## Draft checkpoints

Draft 48521157737 reported one Ruff format difference: a blank line after the added docstring before the nested scripted Session class. Applied that exact formatting correction; no executable change. Draft 48521393664 then refused a stale PR checkout because I049 integrated concurrently. The five I049 changed paths do not overlap this package. Synchronize the issue branch to `003e37e3` and repeat cheap feedback. The existing public ForgeError and backend StubConnector imports are exact reexports of the direct classes already imported by the destination unit module.
