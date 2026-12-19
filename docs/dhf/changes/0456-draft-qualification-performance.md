# Change 0456 — Restore fast PR feedback

**Status:** Proposed  
**Issue:** [#1134](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1134)  
**Related:** [#622](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/622), [#374](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/374), [#1133](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1133)  
**DEV baseline:** `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`, S185

## 1. Problem

A developer needs a quick answer when a Draft change cannot pass the source checks. Run [50487520675](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50487520675) continued independent tooling tests for another 63 seconds after the primary job had failed. No product unit tests, backend integration tests or CAD execution were reached.

| Job | Started (s) | Finished (s) | Duration (s) | Result |
| --- | ---: | ---: | ---: | --- |
| Primary read-only qualification | 22 | 45 | 23 | Failed |
| Select affected modules | 23 | 30 | 7 | Passed |
| Documentation | 36 | 53 | 17 | Passed |
| Build | 36 | 72 | 36 | Passed |
| Verification | 44 | 85 | 41 | Passed |
| Pages | 51 | 107 | 56 | Passed |

Elapsed time is measured from the recorded workflow start at 12:29:53 UTC to completion at 12:31:41 UTC: **108 seconds**. The first runner started after 22 seconds. The primary runner reported 10.4 seconds of checks, including 7.2 seconds of type checking and 1.5 seconds of architecture tests. The failure was a remaining import of the retired frontend module in a product test.

The Pages job installed five local distributions and their external dependencies, then ran 340 passing and 16 skipped tests in 31.06 seconds. Its installation and test step took 47 seconds; the other 9 seconds were runner setup, checkout, artifact upload and cleanup. The 340 tests did not repair or change the failed primary result.

A separate [Pages run 50487520624](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50487520624) took 85 seconds. Its current-template and target-lane builds both failed with `Duplicate chapter record VER-PAT-LINEAR-EXTENT-PROFILE`. This is a separate document-generation defect, not evidence that CAD qualification is slow. Determine whether it exists on DEV before assigning a correction. Do not remove the validation or suppress the error.

## 2. Earlier decisions and their present consequences

| Record | Decision | Current finding |
| --- | --- | --- |
| [0286](0286-supplemental-module-selection.md) | Select module owners and their reverse dependencies; keep independently installed module checks. | API records select Documentation. Build and Pages depend on it. Change 0455 also edits Verification and Pages tests. The observed selection of four modules follows this rule. |
| [0295](0295-canonical-full-draft-selection.md) | Distinguish ordinary focused Draft feedback from complete qualification. Preserve exact accepted evidence and readiness. | The primary runner uses focused checks and stops at the first failure. Supplemental jobs still run their full selected suites. |
| [0296](0296-pr-qualification-budget.md) | Ordinary fresh PR qualification within 120 seconds; measure actual workflow elapsed, not only runner time. Separate website rendering from product qualification. | Pages rendering is separate, but the independent Pages module suite still determines completion of the software workflow. The observed 108 seconds is only a failed focused Draft, not proof that the full qualification budget is met. |
| [0351](0351-i022-direct-source-tooling.md) | Run qualification tooling from source. Retain independently installed module checks. | The primary runner uses the source route. The supplemental jobs intentionally still build and install local distributions. Extending the source route to Draft module feedback is a new decision, not a missing implementation of 0351. |

These records explain the current behavior. No single one of them established a separate measured budget for failing Draft feedback or prevented the supplemental jobs from becoming the longest part of that workflow.

## 3. Proposed changes

### C01 — Measure the complete path

Use existing workflow summaries, job and step timestamps, test reports and exact source identities. Record time spent waiting for runners, selection, installation, test execution, artifact upload and total elapsed. Record failed, cancelled and successful results separately. Add a compact timing report to the existing CI reporting owner; do not add another service or store a second copy of the qualification evidence.

Compare the following cases on the same hosted-runner type: product-only Draft, API-record Draft, tooling-source Draft, an intentional primary source-check failure, and a fresh Ready candidate. Use at least three observed runs per ordinary case when establishing the baseline and measuring a change. Retain exact run links, report median and range, and distinguish runner availability from work performed inside the repository.

### C02 — Stop unnecessary work after a failed Draft

Change the dependency between the existing primary and supplemental jobs in [ci.yml](../../../.github/workflows/ci.yml) for automatic focused Draft feedback. Continue selecting the affected modules while primary source checks run, but do not start their test jobs if those checks fail. A Draft with an explicit complete qualification request, Ready qualification and explicit independent module requests retain their current required work. Do not cancel or skip accepted checks by turning an incomplete run into successful full evidence.

Measure the successful Draft case as well as the failing one. If the additional dependency makes successful Draft feedback slower than the agreed budget, reassess this scheduling change before accepting it. Moving work to another workflow without accounting for it does not meet the budget.

### C03 — Run Draft module tests directly from source

The current [module test runner](../../../modules/ci/src/forge_dev_ci/workflow.py) creates a virtual environment and installs every local package in the matrix closure. The existing [source setup helper](../../../modules/common/src/forge_dev_tools/source_setup.py) already validates local dependency versions, resolves explicit source roots and installs declared external dependencies.

Add an explicit source mode to the existing module-test command for automatic focused Draft runs. Use the existing [module selection](../../../modules/ci/src/forge_dev_ci/module_selection.py) and dependency closure. Create an isolated environment, install external dependencies and test requirements from that closure, and set only its exact source roots on PYTHONPATH. Reuse the existing test command and artifact names. Validate that the imported modules come from those roots and preserve the Pages isolation assertion.

Keep installed-distribution testing, pip check and failure propagation for Ready and explicit installed-package checks. Do not change the default of existing manual invocations. Include the appropriate installed-package verification in the exact Ready acceptance; a source run cannot be presented as installed-distribution evidence.

### C04 — Remove duplicate execution only after proving coverage

Review the tests selected by API-record changes and the tests selected by actual module-code changes. Use test identities and assertions from existing JUnit and test sources, not suite names or estimated test counts. Compare primary API validation, independent module suites and the separate Pages workflow.

Retain the existing conservative selection for unknown paths, source changes to shared modules, dependency changes and explicit complete checks. Restrict a Draft selection only when the affected assertions and their test inputs are identified. Keep every distinct test and all existing Ready, DEV and MAIN acceptance requirements. The proposed first implementation retains the full selected module inventory in source mode; any narrower test selection requires separate evidence in this Change.

### C05 — Prevent another performance regression

Reuse the existing summary and qualification evidence. Add tests for workflow routing, mode selection, local import closure, failure propagation and complete Ready execution. The timing report must compare each ordinary run against its applicable budget and visibly report a regression. A slow run remains a slow run even if all tests pass. Do not use a timeout to manufacture a passing result, and do not add a queue-dependent hard merge failure without an agreed policy.

## 4. Acceptance criteria

| Case | Expected result |
| --- | --- |
| Failed ordinary Draft | Primary failure remains visible; no supplemental test suite starts after that failure. No successful complete evidence or publication. Proposed elapsed target: median at most 60 seconds under normal runner conditions. |
| Successful product-only Draft | Existing source and API checks retained; no unrelated module job. Proposed elapsed target: median at most 60 seconds under normal runner conditions. |
| Successful API/tooling Draft | Directly affected tests execute against exact source; installation and test timing reported. Proposed elapsed target: median at most 90 seconds under normal runner conditions. |
| Fresh Ready candidate | Full existing primary and installed-package checks, same assertions and exact source identity. Retain the existing 120-second ordinary fresh PR target from Change 0296; do not claim it is achieved until measured. |
| Explicit module request | Existing installed-package route, independent test suite and artifacts. No reduction of requested checks. |
| Changed shared dependency or uncertain diff | Conservative full selection. No silent loss of tests. |
| Timing regression | Report exceeded budget with the actual runner, setup and test durations; identify the responsible owner. |

The Draft numbers are proposed budgets for maintainer review, not previously accepted limits. Record both median and worst observed times. The 120-second full PR objective does not authorize removal of backend tests. Permanent qualification, publication and archiving remain distinct from these Draft targets.

## 5. Implementation files and tests

| Source | Change and verification |
| --- | --- |
| .github/workflows/ci.yml | Draft scheduling and explicit source/installed module mode; test existing job names, conditions, permissions and full Ready routing. |
| modules/ci/src/forge_dev_ci/module_selection.py | Preserve exact diff, dependency closure and conservative fallback; verify product-only, API-only, mixed, shared and unknown changes. |
| modules/ci/src/forge_dev_ci/workflow.py | Reuse existing source setup in Draft mode and retain installed mode; test invalid mode, missing dependency, import identity, pip failures and test failures. |
| modules/common/src/forge_dev_tools/source_setup.py | Reuse declared external dependencies and source roots. Extend only if the existing helper cannot support the verified module closure. |
| modules/ci/tests/test_module_selection.py | Preserve all existing selection cases; add exact Draft/Ready/manual routing cases. |
| modules/ci/tests/test_workflow.py | Preserve installed-mode and failure tests; add equivalent source-mode and scheduling assertions. |
| Existing qualification and CI reporting | Record comparable timings and budget status; add tests for missing, failed, cancelled and complete run metadata. |

No CBPF product, IR or backend changes. No change to active_step, historical snapshots or accepted evidence. No new workflow, dependency manager or parallel test runner.

## 6. Integration

1. Review the proposed changes and Draft budgets in this PR. Keep Change 0455 separate.
2. Implement C01–C03 in the existing owners; measure both failed and successful Draft feedback. Perform C04 only with proven assertion coverage, then C05.
3. Run the independent CI tests and exact-head Ready qualification. Record actual performance and any budget not met. Do not merge based on a focused result.
4. Integrate this PR into DEV through the existing owner-authorized merge policy after acceptance. Verify permanent DEV evidence.
5. Update the existing Change 0455 branch from the accepted DEV revision. Resolve any overlap, retain A01's changes, and rerun its checks on the new base. Do not merge unfinished A01 into DEV to carry the CI fix.
6. Resume A01 acceptance and later approved architecture steps. MAIN promotion is not included.

No implementation or new qualification results are claimed in this proposal.
