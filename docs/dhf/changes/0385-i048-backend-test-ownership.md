# Change 0385 — Backend response, connector and Forge collaboration tests (I048)

Issue: #866. Infrastructure track #374, P1.

## Reason and design impact

The flat backend module mixes public Forge execution and model loading with direct scripted transport and response validation. The first requires collaborating source owners, the other two can be proved at the backend unit boundary. Keep the existing response observations and independently authored fixtures. Do not remove the direct mirror response check: it calls the adapter's existing static alias and rejects unrelated removal, creation and unknown dependencies in addition to the existing result tests.

## Ordered work and acceptance

1. Review the current DEV and open PRs, and identify all 14 exact cases in the previous JUnit report. Eleven are source collaboration, two are direct scripted connector cases, one is a direct body-response check.
2. Place the eleven collaboration cases in `tests/integration/source/test_backend_execution.py`, retaining their original local fixture reader. Place the two direct connector cases in `tests/unit/backend/test_stub_connector.py` and read the same single-box fixture directly without a shared helper. Move the direct mirror response check to the existing `tests/unit/backend/test_native_result_contracts.py`, retaining its call to the adapter's static alias, marker and assertions. Import the shared diagnostics class in both unit modules; it is the exact public reexport. Use the actual backend class reexport for the connector test.
3. Correct only the owner field of VER-BMIRROR-DEPENDENT-RESULT to unit.backend. Add concrete Given/When/Then descriptions; retain error strings, parameters and independent expected responses.
4. Compare executable source and the full JUnit inventory. Expect 11 unit-to-integration and 3 within-unit path changes: 1,561 unit, 307 integration, 2,934 total. Verify the formal mirror test ID, criteria and exact case outcome. Confirm current DEV and merge tree before Ready; verify permanent and Extended evidence.
5. Record the observed results in the existing plan. No change to product behavior, runtime, selection, qualification gates, S136 or accepted snapshots. No speed improvement is claimed.

## Draft feedback and documentation correction

Draft 48508934046 passed the primary source checks and independent verification/build module tests. The independent Pages module failed its existing relative-link check because I043 had left a stale reference to `tests/unit/test_cadmath.py` in the software architecture guide. Correct only that link to the current frontend test path. #846 already contains the identical correction; coordinate with #846 and #841 before applying it, without modifying their architecture prose. The test layout guide also listed a nonexistent support directory; reconcile it with the actual conftest, fixtures directory and retained Tube volume calculation. Neither correction changes any executable test or qualification gate. Repeat the existing draft checks.

## Acceptance evidence

PR #867 integrated at `79f5d299`. Corrected draft 48509503316 passed primary and independent module checks (including Pages). Ready 48509723438 passed the complete qualification. Permanent 48510644264 passed with 27.626 s adoption validation and zero test executions; Extended 48510956846 is pending at this observation. [Manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/adbbfe676822818b5fff1839593d760d06340120/current/step0136/manifest.json) records 226.432 s full primary, 150.765 s backend, 770 CLI launches and four workers. [Adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/adbbfe676822818b5fff1839593d760d06340120/current/step0136/adoption.json) binds the exact Ready tree to accepted DEV.

All eight JUnit sets match I047 after exactly fourteen path/layer mappings. Unit: 1,561; integration: 307; total: 2,934 passed. The mirror test retains TEST-BMIRROR-DEPENDENT-RESULT and VER-BMIRROR-DEPENDENT-RESULT at `tests/unit/backend/test_native_result_contracts.py`, passed. All 360 logical tests, 826 linked outcomes and 253 diagnostic outcomes are unchanged after mapping this source and node. Model selection is identical; all 26 composition records and runtime identities match after source SHA normalization. Inventory: 709 documented and 361 legacy-pending functions in 97 files. Unit-only line coverage: 81.51%. No case removed, no product behavior or gate change. The 120 s performance target is not met.
