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

## Accepted result — 2026-12-10

PR #857 integrated at `dcd862e5b2b4f22293b2ec8a0020bddbe16b9143`. Draft 48501553873, Ready 48501760000, permanent 48502337020 and Extended 48502982535 passed. Permanent reuse was correctly declined because the runner identity differed (Ubuntu image version 20261207.23.1 in Ready versus 20261129.15.1 in permanent qualification). The complete permanent run executed all five gates again.

The [published manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bd44defff7e6ef8c7dd73a74e424bf5b78a8602b/current/step0136/manifest.json) records 174.611 s total, 111.017 s for SolidCraft and 770 CLI launches. All eight JUnit sets match I043 after the twenty specified identity mappings: 1,650 unit, 218 integration, 544 SolidCraft, 512 tooling, seven static and three API/documentation cases; 2,934 passed. The source comparison preserves executable statements except the documented guide path correction and the equivalent public import alias. Review inventory: 1,070 functions, 650 documented, 420 pending in 104 files. The unit-only line coverage changed from 83.41% (11,768/14,109) to 83.28% (11,750/14,109); the complete case inventory did not lose a test. No causal performance improvement is claimed.
