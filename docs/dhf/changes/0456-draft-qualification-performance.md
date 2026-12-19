# Change 0456 — Restore fast PR feedback

**Status:** Proposed  
**Issue:** [#1134](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1134)  
**Related:** [#622](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/622), [#374](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/374), [#1133](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1133)  
**DEV baseline:** `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`, S185

## 1. Problem

A developer needs a quick answer when a Draft change cannot pass the source checks. Run [50487520675](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50487520675) continued independent tooling tests for another 63 seconds after the primary job had failed. No product unit tests, backend integration tests or CAD execution were reached.

| Job | Started (s) | Finished (s) | Duration (s) | Result |
| --- | ---: | ---: | ---: | --- |
| Primary read-only verification | 22 | 45 | 23 | Failed |
| Select affected modules | 23 | 30 | 7 | Passed |
| Documentation | 36 | 53 | 17 | Passed |
| Build | 36 | 72 | 36 | Passed |
| Verification | 44 | 85 | 41 | Passed |
| Pages | 51 | 107 | 56 | Passed |

Elapsed time is measured from the recorded workflow start at 12:29:53 UTC to completion at 12:31:41 UTC: **108 seconds**. The first runner started after 22 seconds. The primary runner reported 10.4 seconds of checks, including 7.2 seconds of type checking and 1.5 seconds of architecture tests. The failure was a remaining import of the retired frontend module in a product test.

The Pages job installed five local distributions and their external dependencies, then ran 340 passing and 16 skipped tests in 31.06 seconds. Its installation and test step took 47 seconds; the other 9 seconds were runner setup, checkout, artifact upload and cleanup. The 340 tests did not repair or change the failed primary result.

A separate [Pages run 50487520624](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50487520624) took 85 seconds. Its current-template and target-lane builds both failed with `Duplicate chapter record VER-PAT-LINEAR-EXTENT-PROFILE`. This is a separate document-generation defect, not evidence that CAD verification is slow. Determine whether it exists on DEV before assigning a correction. Do not remove the validation or suppress the error.

### 1.1 Retained baseline evidence

Recorded on 2026-12-19.

| Item | Recorded value |
| --- | --- |
| Candidate PR | #1133, Change 0455, Draft |
| Candidate head | `5bd4b1e0d03924ba79738f74815e6b87f5c96dfb` |
| Event | pull_request |
| Workflow run | 50487520675 |
| Start / completion (UTC) | 2026-12-19 12:29:53 / 12:31:41 |
| Result | Failed |
| Primary failure | Retired frontend module import in a product test |
| Selected module suites | build, documentation, pages, verification |
| Pages owner test outcome | 340 passed, 16 skipped |
| Separate website workflow | Run 50487520624; failed; 85 s |
| Website build failure | Duplicate chapter record VER-PAT-LINEAR-EXTENT-PROFILE |

| Primary check | Duration (s) | Result |
| --- | ---: | --- |
| Lint | 0.1 | Passed |
| Format | 0.1 | Passed |
| Versions | 0.2 | Passed |
| Types | 7.2 | Passed |
| Architecture | 1.5 | Failed |
| Total reported internal execution | 10.4 | Failed |

Source references pinned to the candidate revision:

- [CI workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5bd4b1e0d03924ba79738f74815e6b87f5c96dfb/.github/workflows/ci.yml)
- [Module selection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5bd4b1e0d03924ba79738f74815e6b87f5c96dfb/modules/ci/src/forge_dev_ci/module_selection.py)
- [Module test execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5bd4b1e0d03924ba79738f74815e6b87f5c96dfb/modules/ci/src/forge_dev_ci/workflow.py)
- [Source dependency setup](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5bd4b1e0d03924ba79738f74815e6b87f5c96dfb/modules/common/src/forge_dev_tools/source_setup.py)
- [Test selection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5bd4b1e0d03924ba79738f74815e6b87f5c96dfb/modules/build/src/forge_dev_tools/selection.py)

The baseline timing table, job diagram, runner allocations, outcomes and causal explanation are recorded in this versioned Change, not left only in temporary Actions logs. The full logs and artifacts are not copied into Git. Run links are supporting references, not the sole record. Record the implemented job graph, actual before/after timings and any remaining delays in this same Change before acceptance.

## 2. Earlier decisions and their present consequences

| Record | Decision | Current finding |
| --- | --- | --- |
| [0286](0286-supplemental-module-selection.md) | Select module owners and their reverse dependencies; keep independently installed module checks. | API records select Documentation. Build and Pages depend on it. Change 0455 also edits Verification and Pages tests. The observed selection of four modules follows this rule. |
| [0295](0295-canonical-full-draft-selection.md) | Distinguish ordinary focused Draft feedback from complete verification. Preserve exact accepted evidence and readiness. | The primary runner uses focused checks and stops at the first failure. Supplemental jobs still run their full selected suites. |
| [0296](0296-pr-qualification-budget.md) | Ordinary fresh PR verification within 120 seconds; measure actual workflow elapsed, not only runner time. Separate website rendering from product verification. | Pages rendering is separate, but the independent Pages module suite still determines completion of the software workflow. The observed 108 seconds is only a failed focused Draft, not proof that the full verification budget is met. |
| [0351](0351-i022-direct-source-tooling.md) | Run verification tooling from source. Retain independently installed module checks. | The primary runner uses the source route. The supplemental jobs intentionally still build and install local distributions. Extending the source route to Draft module feedback is a new decision, not a missing implementation of 0351. |

These records explain the current behavior. No single one of them established a separate measured budget for failing Draft feedback or prevented the supplemental jobs from becoming the longest part of that workflow.

## 3. Source analysis

### 3.1 Current workflow and runner allocation

This diagram reproduces the GitHub Actions overview of run 50487520675. Each box represents a job, not a step on a shared machine.

```mermaid
flowchart LR
    subgraph CI["ci.yml — pull_request"]
        direction TB
        subgraph PERM["Publication jobs — skipped"]
            direction LR
            P["qualify-and-publish<br/>0 s"] --> A["archive-accepted<br/>0 s"]
            A --> G["publish-agent<br/>0 s"]
            G --> D["request-dev-pages<br/>0 s"]
        end
        subgraph MODULES["Independent module jobs"]
            direction LR
            S["Select affected modules<br/>7 s · passed"] --> B["build<br/>36 s · passed"]
            S --> DOC["documentation<br/>17 s · passed"]
            S --> PG["pages<br/>56 s · passed"]
            S --> V["verification<br/>41 s · passed"]
        end
        Q["qualify-read-only<br/>23 s · failed"]
    end
    classDef skipped fill:#eeeeee,stroke:#888,color:#333
    classDef passed fill:#e6f4ea,stroke:#268344,color:#174e2b
    classDef failed fill:#fce8e6,stroke:#c5221f,color:#8b1714
    class P,A,G,D skipped
    class S,B,DOC,PG,V passed
    class Q failed
```

As in the Actions overview, the publication chain is simplified. In the actual YAML, publish-agent also depends on qualify-and-publish, and request-dev-pages depends on both qualify-and-publish and publish-agent. The primary job is disconnected from the module jobs.

| Executed job | Job ID | GitHub runner ID |
| --- | ---: | ---: |
| qualify-read-only | 155782807432 | 1000113146 |
| Select affected modules | 155782807738 | 1000113147 |
| build | 155782882486 | 1000113150 |
| documentation | 155782882447 | 1000113152 |
| verification | 155782882461 | 1000113151 |
| pages | 155782882459 | 1000113149 |

All six executed jobs had distinct runner instances with the ubuntu-latest label. The skipped publication jobs had no runner. The IDs come from the GitHub Actions jobs API for this exact run. Separate runner instances do not share a checkout, Python environment or machine-local files. The IDs do not identify the underlying physical hosts.

**Requirement:** Keep primary software verification and independent module tests on separate runners. Do not combine their tests onto one runner to reduce elapsed time. Each job retains its own checkout and environment. Exchange required results through explicit workflow outputs and artifacts.

The delay has two causes: module jobs wait for selection and their own runner allocation, and they perform installation and tests even after primary verification fails. The skipped publication jobs perform no work in this PR run.

| Source | Current behavior | Defect or consequence |
| --- | --- | --- |
| [.github/workflows/ci.yml](../../../.github/workflows/ci.yml), module-tests | Depends only on module-select, not qualify-read-only. The matrix has fail-fast: false. | A failed primary check does not stop or prevent module tests. Matrix failure strategy only governs the matrix itself. |
| [classify.py](../../../modules/ci/src/forge_dev_ci/classify.py), needs_build() and changed_paths() | On Draft synchronize, primary classification may compare the previous head with the new head. The comparison validates the checkout parents. | A Markdown-only follow-up can skip software verification while module selection still examines the whole PR. This explains why the same tooling jobs may repeat after a documentation edit. |
| [module_selection.py](../../../modules/ci/src/forge_dev_ci/module_selection.py), select_modules() | Select direct owners by path and watch patterns, then every reverse dependency. API records are watched by Documentation. | It does not distinguish an API data change from a change to the Python Documentation implementation. Both select the same dependent owners. |
| module_selection.py, execution_matrix() | Emits one row per selected module, including its transitive installation closure. | Dependencies are installed repeatedly in separate runners; selection does not inspect the purpose of the tests. |
| [workflow.py](../../../modules/ci/src/forge_dev_ci/workflow.py), run_module_tests() | Creates a virtual environment, installs local distributions with pip, checks dependencies, then runs the full owner test suite. | There is no source feedback mode. The Pages job builds five local distributions on each iteration. |
| [source_setup.py](../../../modules/common/src/forge_dev_tools/source_setup.py), external_requirements() and source_path() | Resolves declared external requirements and validates the explicit local dependency closure. | Already provides the dependency and import-path functions needed for source feedback. Do not write another resolver. |
| [selection.py](../../../modules/build/src/forge_dev_tools/selection.py), select() | Ordinary automatic Draft selects static, unit and docs with fail-fast. A valid branch-owned build.yml can request other layers or complete verification. | The PR Draft flag alone cannot distinguish a focused source run from a complete Draft verification. Reuse this selection logic. |
| [runner.py](../../../modules/build/src/forge_dev_tools/runner.py), run_step() | Disables aggregate tooling on ordinary automatic source Drafts; retains it for complete verification. | Source feedback relies on the separate module selection for additional tooling coverage. Removing the matrix without replacement would lose that feedback. |
| [qualification_plan.py](../../../modules/build/src/forge_dev_tools/qualification_plan.py), build_checks() and _api_checks() | Runs the active API contract test during static checking. Complete verification also runs the aggregate tooling suites of the verification owners, excluding the separately selected API contract file. | API validity is already checked by the primary route. A complete owner suite may still have distinct assertions; it must not be discarded by assuming that one API test covers it. |
| ci.yml, module-select | Runs on opened, synchronize and reopened, or explicit module dispatch. It does not run on ready_for_review. | Changing Draft module tests to source mode requires an explicit Ready installed route. Existing Ready transition does not provide it. |
| [pages.yml](../../../.github/workflows/pages.yml) | Independently triggered by changes to Pages, Documentation, Verification, Common, Archive and website sources. | Website rendering is a separate concern. API-only metadata changes do not directly match these path filters, but the mixed A01 PR changes Pages and Verification sources. |

The primary check and independent module checks currently have different purposes and different selection rules. Fix the execution decisions, not the test assertions.

### 3.2 Use cases

The table defines the proposed behavior. "Primary" means the existing verification runner. "Owner tests" means the existing independent module suites. Full verification and installed-distribution checks remain distinct from ordinary source feedback.

| ID | Input | Expected execution |
| --- | --- | --- |
| UC01 | New ordinary Draft containing product source/tests only | Run primary source checks. No independent module suite unless a changed path matches an explicit owner watch. No CAD or website rendering unless explicitly requested or independently triggered. |
| UC02 | Ordinary Draft fails a primary source check | Report failure and retain diagnostic evidence. Do not start supplemental owner tests. A new source revision is required for another attempt. |
| UC03 | Ordinary Draft changes API metadata only | Run primary source and API contract checks. Select affected owner tests from the existing dependency rules; execute them from source after the primary succeeds. Do not rebuild local distributions. Narrow the selection only after proving which tests consume the changed records. |
| UC04 | Ordinary Draft changes Pages Python code | Run primary source checks and selected Pages owner tests from source. The separate Pages workflow validates its templates and publication behavior. No CAD by default. |
| UC05 | Ordinary Draft changes a shared tooling dependency or unknown infrastructure | Retain conservative full affected-owner selection; run the selected owner tests from source if primary succeeds. Do not infer safety from the absence of a known watch. |
| UC06 | Markdown-only commit on an existing software Draft | Verify the new revision. If the primary classifier finds no software changes, do not repeat owner suites merely because the previous software changes remain in the full PR diff. Do not treat this skipped feedback as full verification of the new head. |
| UC07 | Draft has an explicit focused backend request | Respect the existing branch-owned build.yml selection and failure strategy. Run requested checks; retain independent owner coverage in accordance with the selected scope. Never report the subset as full evidence. |
| UC08 | Draft explicitly requests complete active verification | Run the existing full primary and installed owner checks. Keep canonical full Draft evidence eligible for exact reuse only under existing rules; the Draft remains unmergeable. |
| UC09 | PR becomes Ready or a Ready PR receives a commit | Assess the complete PR diff. Run complete primary verification (or existing validated exact reuse) and installed affected-owner checks. No Draft-only skips. |
| UC10 | Manual dispatch selects one module or all modules | Execute exactly the requested independent installed module checks, without requiring the primary job. Preserve the current manual route and test results. |
| UC11 | Accepted DEV or MAIN source | Preserve existing permanent verification, evidence publication and archive behavior; no Draft scheduling or source-only evidence substitution. |
| UC12 | Stale checkout, missing dependency, invalid selection or failed test | Fail closed. Never mark omitted or failed checks as passed. Preserve exact diagnostic output and current acceptance rules. |
| UC13 | A newer commit supersedes an earlier PR run | Retain existing PR concurrency cancellation and exact head/base checks. No reuse of failed, cancelled or stale evidence. |

### 3.3 Proposed execution flow

```mermaid
flowchart TD
    EVENT["PR or manual request"] --> MODE["Resolve existing request and changed paths"]
    MODE -->|Ordinary Draft, software| SOURCE["Primary focused checks"]
    MODE -->|Markdown-only Draft update| SKIP["No new software checks"]
    SOURCE -->|Failure| FAIL["Failed feedback"]
    SOURCE -->|Success| OWNERS["Affected owners"]
    OWNERS -->|None| DONE["Focused feedback complete"]
    OWNERS -->|Selected| SRC["Owner tests from source"]
    SRC --> DONE
    MODE -->|Complete Draft or Ready| FULL["Full primary verification"]
    MODE -->|Complete Draft or Ready| INST["Installed affected-owner tests"]
    MODE -->|Manual module request| MAN["Requested installed owner tests"]
    FULL --> RESULT["Complete results"]
    INST --> RESULT
```

Permanent verification remains on its existing route. The diagram describes execution requirements, not a new workflow engine. Preserve the existing job identities until the coordinated naming migration in C00. Reuse the existing selector and runner. Preserve separate runner instances for the primary checks and each independent module suite. A source-only run never produces full acceptance.

## 4. Implementation changes

### C00 — Use the agreed CI names

The maintainer requires the existing Forge terminology for active workflows, jobs and new documentation. Do not introduce the old term again.

| Name | Work performed |
| --- | --- |
| tool_build | Build and static checks of the Python tool. |
| tool_test | Unit and source tests of the tool. |
| tool_verify | Verify representative examples, generated commands and tool behavior. |
| model_verify | Execute and verify CAD models against the applicable backend. |
| collect_results | Collect the results of the requested checks; not an additional test suite. |

Use the applicable names for the work actually performed. A source-only Draft must not be called a model verification run. These names describe responsibilities; they do not require a separate runner for every check within a single existing test suite. Independent module jobs remain on their own runners.

Replace the visible workflow title with **CBPF verification** and use clear job labels: **Verify PR**, **Verify and publish DEV/MAIN**, **Select affected modules**, and **Test module: <module>**. Keep the existing publication responsibilities separate. These labels are proposed for this repository; the five check names above follow the earlier Forge terminology.

The historical diagram and pinned references in Section 3.1 retain the exact names observed on 2026-12-19. Do not rewrite evidence to make it appear that the new names were already in use.

**Migration dependency:** The existing required PR check is identified by its old workflow/job name. The trusted merge policy on MAIN explicitly looks up that name, and GitHub branch protection also uses required check identities. Review the current rules and the policy in `.github/merge-policy/README.md`, `modules/merge-policy/src/forge_dev_merge_policy/merge.py` and its tests before renaming any required check. Update the policy and required-check configuration through their existing approved transition, preserving exact head/base validation and failure rejection. Do not rename the live required check on DEV alone. The planned DEV-only integration does not itself authorize a MAIN policy activation. Record the necessary coordinated change rather than bypass protection or maintain two check systems indefinitely.

### C01 — Correct Draft routing

Change ci.yml and the existing module-selection entry point so ordinary focused Draft module tests depend on successful primary feedback. Reuse the primary classifier's verified software decision for Markdown-only Draft updates. Retain the full PR owner diff for software Drafts; this avoids missing an affected owner from an earlier commit. Distinguish explicit complete Draft selection using the existing RunSelection logic, not a second parser of build.yml. A manual module request must still work when the primary job is skipped.

Add installed-owner execution on ready_for_review because a preceding source-only Draft no longer supplies installed verification. Preserve complete Draft and Ready coverage and current failure handling. Check the existing merge policy and full workflow result before deciding how installed-owner failures participate in acceptance; do not silently introduce or remove a required gate.

Tests: existing modules/ci/tests/test_module_selection.py, modules/ci/tests/test_workflow.py, and the existing build selection tests. Cover UC01, UC02, UC06–UC13 with explicit event and result cases, including skipped and failed dependencies. Verify both failed and successful ordinary Draft runs; the dependency change must not simply make successful feedback unnecessarily sequential.

### C02 — Reuse source setup for Draft owner tests

Extend run_module_tests() with an explicit source/installed mode. The existing execution_matrix() supplies the same ordered closure. In source mode, create the isolated interpreter, validate local versions using external_requirements(), install only external requirements and set source_path() for that closure. Use the existing pytest/unittest commands and artifacts. Check that imports resolve only to the intended tooling roots; preserve Pages isolation from the build runner.

Keep the installed mode and pip check for complete Draft, Ready and manual module requests. Retain the current default for manual calls. No new dependency manifest or installer.

Tests: test_module_test_preserves_installation_and_failure and test_unittest_failure_is_not_hidden_by_log_capture in modules/ci/tests/test_workflow.py; add source-mode tests for package closure, import isolation, invalid mode and propagated installation/test failures. UC03–UC05, UC08–UC10 and UC12.

### C03 — Check owner selection and repeated tests

Inspect API-record consumers and their tests before changing the owner selection. Compare the active API contract, Documentation, Verification, Build and Pages suites. Separate changes to API input data from changes to module source only if existing assertions demonstrate that a narrower feedback route is sufficient. Keep the full existing owner selection until that evidence is available. Preserve installed and complete verification coverage.

Use the actual selection and test identities, not counts alone. Extend the current selector and its tests only; no second test-selection system. UC03–UC05, UC09 and UC12.

### C04 — Verify the corrected flow and performance

Use run 50487520675 as the existing baseline. Compare the affected use cases with actual before/after runs and existing workflow logs. Record elapsed time, internal execution time, test inventory and remaining delays in this Change. Do not require a separate measurement campaign, new timing service or reporting implementation. Repeat a comparison only where runner variability or incomplete evidence prevents a conclusion.

| Case | Expected performance |
| --- | --- |
| Failed ordinary Draft | Proposed target: at most 60 s under normal runner conditions. No unnecessary owner suites. |
| Successful product-only Draft | Proposed target: at most 60 s. |
| Successful API/tooling Draft | Proposed target: at most 90 s, retaining the selected source tests. |
| Fresh Ready verification | Existing Change 0296 objective: at most 120 s. Full acceptance remains mandatory even if the target is exceeded. |

The new Draft targets are proposed, not accepted limits. Record actual observed results and explain any exceeded target. Automated timing enforcement is not part of this implementation. Routing and coverage regression tests are required.

## 5. Integration

1. Review the use cases, implementation changes and naming migration. Keep this PR independent of Change 0455. Use the agreed terminology immediately in new documentation; coordinate any required-check identity changes separately from the DEV-only integration if necessary.
2. Implement C01 and C02; verify the routing and the source/installed test routes. Perform C03 where assertion-level evidence permits a reduction.
3. Verify C04 using existing CI evidence. Run independent CI tests and exact-head Ready verification. Record any unmet target and coverage limitation.
4. Integrate into DEV through the existing owner-authorized merge policy after acceptance. Verify permanent DEV evidence.
5. Update the Change 0455 branch from the accepted DEV revision. Resolve overlap, retain A01 and rerun its checks.
6. Resume A01 acceptance. No A02 implementation, modeling milestone change, snapshot modification or MAIN promotion is included.

No CI implementation changes have been made yet.
