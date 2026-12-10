# Change 0381 — Parameter source test ownership (I044)

Issue: #856. Infrastructure track #374, P1.

## Reason and design impact

Three flat unit modules mix public scalar exports, parser and preprocessor collaboration, and public model loading. These are distinct source boundaries. The public model loading tests require no CAD runtime and belong to source integration. The scalar facade check belongs with the existing scalar export tests. No new owner category, product behavior, runtime, workflow or verification framework is required.

## Ordered work

1. Check current DEV and concurrent PRs; retain all test functions and parameter cases.
2. Move the two preprocessing functions and four publication functions to `tests/integration/source/test_parameter_publication.py`. Adjust the authoring guide path for the new directory depth only.
3. Move the public alias check to `tests/unit/frontend/test_cadmath.py`. Move the nine root binding functions and their helper to `tests/integration/source/test_root_parameter_binding.py`.
4. Add concrete Given/When/Then descriptions. Compare executable statements, allowing only the authoring guide path correction. Run existing cheap source checks before full Ready qualification.
5. Compare complete JUnit identities and outcomes with I043, allowing only the documented path and layer changes. Expected: 19 cases move from unit to source integration, one case moves within unit, 2,934 total remain. Obtain owner-authorized integration and verify permanent evidence before closing.

No change to S136, accepted snapshots, CAD selection or expected values. No speed improvement is claimed.
