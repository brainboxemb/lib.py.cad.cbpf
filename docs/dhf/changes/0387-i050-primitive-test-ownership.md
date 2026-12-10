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
