# Change 0387 — Primitive validation and authored command translation (I050)

Issue: #878. Infrastructure track #374, P1.

## Reason and design impact

The flat planar and solid primitive modules combine public constructor rejection and sketch collection with the translation of authored geometry to SolidCraft commands. Place the constructor and collection checks with frontend tests. The command tests exercise both public authoring and the translator, including independently calculated cone bounds, parameter identity and symbolic command values. Retain the combined proof in source integration rather than removing assertions or substituting different inputs.

## Ordered work and acceptance

1. Review the current DEV baseline, both original modules, the existing round-dimension owner and overlapping pull requests. The 27 anchors and four cone top diameters yield 108 oriented cone cases. The two modules have eight test functions and 126 expected collected cases.
2. Move the two planar validation and collection functions into `tests/unit/frontend/test_planar_primitives.py`. Add the two cone and torus validation functions to the existing `tests/unit/frontend/test_round_dimensions.py`, importing Torus alongside the current constructors.
3. Move the four remaining functions to `tests/integration/source/test_primitive_translation.py`. Preserve all function names, parameter matrices, executable assertions and independent numerical expectations; add concrete Given/When/Then descriptions. No new helpers or verification claims.
4. Review the exact diff and execute cheap draft checks. Compare eight JUnit sets and existing verification links after the explicit path mappings: twelve within-unit cases and 114 unit-to-integration cases. The full primary total remains 2,934. Recheck current DEV and exact merge tree before Ready, then verify permanent and Extended evidence.
5. Record observed acceptance in the existing plan. No product, CAD selection, runtime, qualification gate, active milestone or accepted snapshot changes. No performance improvement is claimed.

I050 is an independent draft from the same accepted baseline as I049; the two changes share no modified files. Reconcile against the accepted DEV revision before readiness and do not assume the earlier candidate has integrated.

## Draft checkpoint

I048 accepted JUnit confirms 9 cases in basic_2d and 117 in basic_3d. Draft 48520254796 passed on the original baseline: 1,447 unit cases collected and passed. DEV subsequently integrated the reader update #869 and I049 #875, neither of which changes these five test paths. Synchronize the issue branch to the accepted DEV revision `003e37e3` before Ready. The intended full counts after both ownership packages are 1,430 unit and 438 source integration, with no case removed. Await I049 permanent evidence before acceptance.

## Acceptance evidence

PR #879 integrated at `9e4e116c`. I050 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e3467b9ad27a94a2a7e8352628e9a5757bfb0c78/current/step0136/manifest.json) and [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e3467b9ad27a94a2a7e8352628e9a5757bfb0c78/current/step0136/adoption.json) bind Ready 48522727314 to accepted DEV `9e4e116c`. Permanent 48523504569 passed with 29.559 s validation and zero test executions; Extended 48523778887 passed. Full primary took 192.891 s, including 122.128 s SolidCraft, with 770 CLI launches. Earlier Ready 48521829982 passed but #876 advanced DEV; reconcile the disjoint changes and repeat exact-tree qualification. All eight JUnit sets match the preceding accepted #876 build `26d63320` after twelve within-unit and 114 unit-to-integration mappings: 1,430 unit, 438 integration, 2,934 total. All 360 logical tests, 826 linked outcomes, 253 diagnostic outcomes, model selection, 26 composition records and runtime identities match after source SHA normalization. Unit-only coverage is 81.13%.

Inventory: 725 documented and 345 legacy-pending functions in 93 files. No case removed, no product, gate, archive or CAD scope changes. The 120 s target is not met.
