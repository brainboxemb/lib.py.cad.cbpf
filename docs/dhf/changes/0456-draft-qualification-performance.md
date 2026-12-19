# Change 0456 — Restore fast PR feedback

**Status:** Implemented; live Draft verification passed; Ready verification pending  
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

## 3. CI architecture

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

### 3.2 Design decision — software first, then independent runs

Run the software checks first. If they fail, stop. Do not start the additional checks.

If the software checks pass, start the applicable follow-up Actions runs and finish the software run. Do not wait for those runs to finish. Each follow-up has its own result, log, duration and runner allocation. The module tests may run in parallel with one another. There is no final job that waits for all follow-up runs.

~~~mermaid
flowchart LR
    E["PR event"] --> P
    subgraph SW["Actions run 1 — Software verification"]
        direction TB
        P["Software test job"] -->|Failed| F["Run ends: failed"]
        P -->|Passed| S["Run ends: passed"]
    end
    S -.-> T{{"Trigger: successful software verification"}}
    T -.->|Affected modules| M
    T -.->|Relevant website changes| W
    subgraph MOD["Separate Actions run — Module tests"]
        direction TB
        M["Select affected modules"] --> B["Selected module jobs<br/>separate runners"]
        B --> MR["Module run result"]
    end
    subgraph WEB["Separate Actions run — Pages preview"]
        direction TB
        W["Website verification jobs"] --> WR["Pages run result"]
    end
~~~

Each outlined box is a separate Actions run. The trigger is outside the software run's jobs. Dashed arrows represent events or dispatch requests, not job dependencies. A successful software result triggers the applicable follow-up runs; a failed result does not trigger them. There is no return arrow, shared final job or wait for follow-up results.

The implemented workflow_run listener on MAIN receives the successful completion event. The software job neither dispatches nor waits for a follow-up. Dispatch failure is reported in the independent trigger run.

Select affected modules in the follow-up run. Each selected module still has its own runner. Do not add a separate runner to the software run just to select modules or collect their results. Keep software and follow-up results visible separately; check the required results for the same source revision when reviewing the PR. Do not weaken existing acceptance requirements.

The existing publication and archive sequence is outside this PR feedback change.

### 3.3 Code analysis

| File and code | What it does today | Change |
| --- | --- | --- |
| `.github/workflows/ci.yml`: module-select, module-tests | Starts selection alongside the software job; starts the module matrix after selection. | Remove automatic PR module jobs from the software run. Keep the module matrix in a separate dispatched run. |
| `modules/ci/src/forge_dev_ci/classify.py`: changed_paths() | Can inspect only the latest Draft commit; Ready uses the full PR diff. | Reuse this function in the module selector. No change to this file. |
| `modules/ci/src/forge_dev_ci/module_selection.py`: main(), select_modules(), execution_matrix() | Selects from the PR diff or a manual request. | Select from the verified parent PR run in a separate module run. Keep manual selection. |
| `modules/ci/src/forge_dev_ci/workflow.py`: request_workflow(), run_module_tests() | Already starts downstream workflows without waiting; module tests install local packages. | Reuse the dispatch pattern and add source-mode module execution. |
| `modules/common/src/forge_dev_tools/source_setup.py`: main(), external_requirements(), source_path() | Installs external dependencies and returns explicit source roots without building local packages. | Reuse the existing command unchanged. |
| `modules/build/src/forge_dev_tools/selection.py`: select() | Resolves the actual requested test layers and scope from build.yml and the event. | Keep this as the only software-test selection implementation. |
| `modules/build/src/forge_dev_tools/runner.py`: main(), run() | Executes the selected tests and records their results. | Print the resolved run scope and layers at the start; keep the existing report. |
| `modules/build/src/forge_dev_tools/qualification_plan.py`: _api_checks() | Validates the active API contract. | No change; keep the current API assertions. |

| `.github/workflows/pages.yml`: PR preview jobs | Start directly on a matching PR event. | Make candidate preview a follow-up after successful software checks; retain permanent publication. |

### 3.4 Run types

The Actions run title must identify the request. The job output must identify the actual checks, since a Draft or Ready event alone does not determine the selected layers.

| Run type | Software job | Independent module jobs | CAD |
| --- | --- | --- | --- |
| Draft — source feedback | Static, unit and docs checks as selected today | Affected owners, from source | No by default |
| Draft — explicit request | Layers selected by branch-owned build.yml | Affected owners, installed route | If requested |
| Ready PR | Existing full checks or valid exact reuse | Affected owners, installed route | As required by the existing complete checks |
| Manual module test | None | Requested owner(s), installed route | No |
| Manual software test | Existing requested layers | None unless separately requested | If requested |
| DEV integration | Existing permanent checks and publication | Existing behavior | As required |
| Pages | No product test job | Existing website checks | No |
| Extended | Existing additional model tests | None | Yes |
| Archive / agent / history | Existing publication or archive work | None | No new CAD execution by this Change |

The software run and each follow-up run have different Actions run IDs. The actual scope comes from the existing test selection and report. Do not infer completion from a workflow title.

## 4. Implementation

There are three implementation steps. The implementation and software changes target DEV. The maintainer approved a separate, trigger-only MAIN PR on 2026-12-19. Keep the existing required workflow/check identity (`Step qualification / qualify-read-only`) until its separate naming change is approved. No modeling promotion, merge-policy or branch-protection change is included.

### C01 — Names and visible run type

Use the agreed names for the work:

| Name | Meaning |
| --- | --- |
| tool_build | Build and static checks of the tool |
| tool_test | Software tests |
| tool_verify | Verify the tool and generated commands |
| model_verify | Verify CAD models |
| collect_results | Collect results |

Do not introduce a new job just to rename a check. Use these terms in the new step labels and reports where the work matches the name.

| File | Code to change | Modification |
| --- | --- | --- |
| `.github/workflows/ci.yml` | Workflow header | Add a run-name that shows Draft, Ready, manual module/software request or integration. Keep the existing required check identity. |
| `.github/workflows/ci.yml` | module-tests step label | Replace the generic installation/test label with a label that includes the actual source or installed mode. |
| `.github/actions/qualify/action.yml` | Run selected checks | Show that this step runs the requested checks; do not call source-only feedback model verification. |
| `modules/build/src/forge_dev_tools/runner.py` | main(), after select() | Print mode, scope, selected steps and layers, and failure strategy before running checks. |
| `modules/ci/tests/test_workflow.py` | Workflow tests | Check the run-name, visible mode and unchanged required check name. |
| `modules/build/tests/test_workflow.py` | Workflow tests | Verify the existing input modes and run labels. |

Proposed workflow title expression (the workflow's existing name remains unchanged):

```yaml
run-name: >-
  ${{ github.event_name == 'pull_request' &&
      format('{0} PR #{1}',
        github.event.pull_request.draft && 'Draft' || 'Ready',
        github.event.pull_request.number) ||
      github.event_name == 'workflow_dispatch' &&
      format('Manual {0} ({1})', inputs.module || 'none', inputs.mode) ||
      format('{0} integration', github.ref_name) }}
```

A Draft with an explicit request remains visibly a Draft; the software job prints the actual selected layers, and the module selector prints source or installed mode. This avoids claiming that a model was tested just because the run is named Ready.

### C02 — Start separate runs after software checks

Change 0286 moved the independent module workflow into ci.yml. This caused the software run to remain open until all module jobs finished. Reverse that execution dependency without restoring a second copy of the test code.

Current:

```yaml
module-select:
  if: <PR event or manual module request>
module-tests:
  needs: module-select
```

Proposed: keep the existing ci.yml workflow_dispatch entry point for independent module tests. Remove the PR-event condition from module-select. Add a dispatched PR-follow-up request that carries the successful parent run ID and attempt. Manual module requests remain supported. The module jobs are never part of the automatic software PR run. Keep the matrix in the independent run, with its current per-owner runners.

Use the existing request_workflow() pattern (gh workflow run, no watch or polling). Resolve the source from the successful parent run: same repository, PR number, exact head and base, tested merge SHA, attempt and successful primary check. Check out the tested source, not a moving branch tip. A stale or failed parent run does not start tests for a newer revision. Record the parent run ID in the follow-up run title and result.

The Pages preview follows the same architecture. Its existing PR-event preview jobs currently start before the software result. Route the preview as a separate follow-up; retain its existing path selection and preview checks. Do not change DEV publication or TEST claim handling.

| File | Code to change | Modification |
| --- | --- | --- |
| `.github/workflows/ci.yml` | module-select, module-tests, workflow_dispatch | Remove module jobs from automatic PR runs; keep them for dispatched module requests. Add the parent-run input for PR follow-up. |
| `.github/workflows/pages.yml` | PR trigger and candidate preview jobs | Replace direct PR preview start with the successful-software follow-up route. Keep publication unchanged. |
| `modules/ci/src/forge_dev_ci/workflow.py` | request_workflow() | Reuse the existing non-waiting dispatch command for follow-up requests. |
| `modules/ci/src/forge_dev_ci/module_selection.py` | main() | Read the verified parent PR context for a dispatched request. |
| `modules/ci/tests/test_workflow.py` | workflow tests | Prove that the software run has no module-test jobs and that dispatch does not wait for test results. |
| `modules/ci/tests/test_module_selection.py` | selection tests | Verify source identity and reject a stale, failed or mismatched parent. |
| `docs/dhf/architecture/development.md` | CI section | Document the separate run types and their start conditions. |

**Implementation of the external trigger (approved 2026-12-19).** Add `.github/workflows/pr-follow-up.yml` to MAIN in a separate PR. Its workflow_run completion event listens to the existing software workflow. The job checks out only its own trusted MAIN revision and uses `modules/ci/src/forge_dev_ci/pr_followup.py` (standard library and gh). It verifies the successful primary job, exact current PR head/base, same repository, DEV target, run attempt and current merge commit. The successful software job includes a read-only step named "Follow-up enabled" when the software checks ran. This step is an opt-in signal for the new route, not a dispatch or wait. Older PR workflows and Markdown-only runs do not have a successful signal.

The trusted trigger requests `ci.yml` with `module=all` and `parent_run=<id>:<attempt>`, and `pages.yml` with `lane=preview` and the same parent input when the full verified PR diff includes existing Pages watch paths. Both requests target the current same-repository issue branch. The receiving workflows resolve the exact parent again and check out the tested merge SHA with read-only permissions. They do not execute the moving branch tip as the test source. A newer PR run, closed PR, changed source, invalid input or failed parent rejects the request. The module selector uses the full PR diff and source/installed mode; Pages retains its current preview tests. No publication is enabled by these requests.

The trusted trigger has Actions write plus repository/PR read access; it does not check out or execute PR code. The receiver has read-only access. The original software run ends before the completion event, with no follow-up jobs. The existing required check stays unchanged. Keep existing MAIN-target PR behavior and permanent publication. The MAIN PR contains only the listener, its helper and tests; no product promotion.

Add to the planned files: `.github/workflows/pr-follow-up.yml` (new), `modules/ci/src/forge_dev_ci/pr_followup.py` (new), `modules/ci/tests/test_pr_followup.py` (new), `modules/pages/tests/test_claim_workflows.py` (update preview routing assertions). The listener/helper/tests are the only new MAIN files. Synchronize those same files to DEV through this PR.

### C03 — Remove the work that caused the delay

#### C03.1 Select modules only when needed

In `modules/ci/src/forge_dev_ci/module_selection.py`, use the verified parent PR event and checkout to reuse the existing comparisons in classify.py. The independent dispatched run does not have a pull_request event of its own:

```python
# After validating and restoring the parent PR context; manual selection is unchanged.
paths = changed_paths(root, event)
pr = event["pull_request"]
if pr["draft"] and event.get("action") == "synchronize":
    latest = changed_paths(root, event, incremental=True)
    if all(path.endswith(".md") for path in latest):
        selected = ()
    else:
        selected = select_modules(modules, paths)
else:
    selected = select_modules(modules, paths)
```

Retain the complete PR comparison for selecting owners when a software change is present. If the previous Draft revision cannot be fetched, changed_paths() already falls back to the full verified comparison. A stale checkout still fails.

Select the module installation mode separately from the software-test layers:

| Condition | Mode |
| --- | --- |
| Ordinary Draft, no build.yml change in full PR diff | source |
| Draft with build.yml changed in full PR diff | installed |
| Ready or manual module request | installed |

The build.yml condition is deliberately conservative: any change to the request file uses installed module tests. It does not interpret the requested layers or replace select(). Log the reason and the selected owners. A Markdown-only follow-up with no software change does not repeat owner suites; Ready rechecks the full PR.

Extend execution_matrix() with a mode argument (default installed for existing callers). Add `mode` to each matrix row and pass `MODULE_MODE: ${{ matrix.mode }}` to workflow.py from ci.yml.

Do not remove the four owners from the mixed baseline PR just because the primary job validates the API. The actual change includes Pages and Verification code. The Pages test `test_current_reader_distinguishes_creators_and_receivers` in `modules/pages/tests/test_modeling_api.py` reads the current API contract and bindings. It checks generated documentation, unlike `test_real_contracts_and_bindings` in Documentation. These are distinct checks. A narrower API-only matrix is not justified by this analysis; retain the current conservative selection and report it as a remaining cost if necessary.

#### C03.2 Test the selected owner from source

In `modules/ci/src/forge_dev_ci/workflow.py`, change run_module_tests(). Keep the existing venv creation and test commands. Add an explicit mode, reject unknown modes, and choose one setup route:

```python
mode = os.environ.get("MODULE_MODE", "installed")
if mode == "installed":
    # Existing pip install of local distributions.
    ...
elif mode == "source":
    # Remove the [test] suffix from the owner path.
    # Run source_setup.py with the same explicit closure.
    ...
else:
    raise ValueError("Unknown module test mode")
```

The source branch calls the existing setup command using the new venv interpreter:

```sh
python -I modules/common/src/forge_dev_tools/source_setup.py \
    --test --github-env "$RUNNER_TEMP/module-source.env" <package paths>
```

Read the PYTHONPATH value produced by this command and use it in the test subprocess environment, replacing any inherited PYTHONPATH. Validate that the paths are exactly the selected packages' source roots. The current module test extras all use the same pytest pin; the existing --test option can be reused without a new dependency resolver. Run pip check for installed external dependencies. Retain the Pages assertion that the build runner cannot be imported. Run the existing pytest or unittest suite with the same report paths. Failed setup or tests still fail the job.

| File | Code to change | Modification |
| --- | --- | --- |
| `modules/ci/src/forge_dev_ci/module_selection.py` | main(), execution_matrix() | Skip Markdown-only Draft updates, select source/installed mode, add mode to matrix output. |
| `.github/workflows/ci.yml` | module-tests | Pass MODULE_MODE to the existing command. |
| `modules/ci/src/forge_dev_ci/workflow.py` | run_module_tests() | Add source setup branch; retain installed branch and test execution. |
| `modules/ci/tests/test_module_selection.py` | Existing selection tests | Verify Markdown-only update, full diff fallback, explicit request, Ready, manual and matrix mode. |
| `modules/ci/tests/test_workflow.py` | Existing module execution tests | Verify source and installed commands, exact source paths, Pages isolation and failure propagation. |

Reuse `source_setup.py` without changes. No change to module package metadata, CAD tests or the existing API checks is planned.

#### C03.3 Verify the correction

Use the existing 108-second run as the baseline. Compare the actual equivalent failing and successful Draft cases after implementation. Record the selected test counts, setup time, job duration and workflow duration in this Change. Also run a fresh Ready check and retain the existing required evidence.

| Case | Expected result |
| --- | --- |
| Failed Draft with mixed API/tooling changes | Software run fails and finishes. No follow-up tests are started. Compare with 108 s. |
| Successful Draft with mixed API/tooling changes | Software run finishes after requesting independent checks. Module and Pages results arrive separately. Compare the software duration and each follow-up duration with the baseline. |
| Markdown-only follow-up | No repeated module suites; no product tests unless the verified comparison falls back to a software change. |
| Product-only Draft | No unrelated module tests. |
| Ready | Installed module checks and the existing full software checks. |
| Manual module request | Existing installed test route. |
| Invalid/stale selection or test failure | Report failure; do not publish or reuse incomplete results. |

The earlier proposed Draft targets of 60 s for simple/failed feedback and 90 s for mixed tooling feedback are comparison targets, not a reason to serialize or skip required tests. The existing 120-second full PR objective from Change 0296 remains unchanged. Actual improvement must be measured, not inferred from the design. No new timing software.

## 5. Exact file list

These are the files planned for editing. All are existing files. The list excludes unchanged files that are read or tested.

| Step | File |
| --- | --- |
| C01–C03 | `.github/workflows/ci.yml` |
| C02 | `.github/workflows/pages.yml` |
| C02 | `.github/workflows/pr-follow-up.yml` (new) |
| C02 | `modules/ci/src/forge_dev_ci/pr_followup.py` (new) |
| C02 | `modules/ci/tests/test_pr_followup.py` (new) |
| C02 | `modules/pages/tests/test_claim_workflows.py` |
| C01 | `.github/actions/qualify/action.yml` |
| C01 | `modules/build/src/forge_dev_tools/runner.py` |
| C01 | `modules/build/tests/test_workflow.py` |
| C03 | `modules/ci/src/forge_dev_ci/module_selection.py` |
| C03 | `modules/ci/src/forge_dev_ci/workflow.py` |
| C03 | `modules/ci/tests/test_module_selection.py` |
| C01–C03 | `modules/ci/tests/test_workflow.py` |
| C02 | `docs/dhf/architecture/development.md` |
| C02 | `docs/dhf/architecture/development-policy.md` |
| C01–C03 | `docs/dhf/changes/0456-draft-qualification-performance.md` |

Reuse the existing workflow files and commands. The approved new listener, helper and tests are listed in C02. No CBPF product, IR, backend, merge-policy, snapshot or active-step change. MAIN is limited to the approved listener, helper and tests. If a necessary implementation change falls outside this list, explain the reason in this Change before editing it.

## 6. Step review evidence

Every future Step review must contain a table of all Actions runs associated with that Step, not only the final successful run. The review records the purpose, run ID and link, exact source, result, elapsed time, relevant jobs and their measured durations, and an explanation of failures, repetitions and waiting time. Include Draft, Ready, permanent DEV, merge, archive, Pages, Extended, and any other associated work, even if it failed or was cancelled. Mark unrelated runs separately rather than presenting them as Step work.

The review must retain the facts needed for later comparison, without relying on temporary Actions logs. This requirement belongs in the existing development policy; it does not require a new report generator.

## 7. Integration

Implement the receiver on PR #1135 and review the separate MAIN listener PR. Activate the listener through the existing merge policy, then prove the independent runs on PR #1135. Integrate into DEV through the existing merge policy. Verify the accepted DEV revision. Bring that revision into Change 0455 / PR #1133 and resume A01. No MAIN promotion.

C01 implementation: the existing CI workflow now identifies PR and manual run types, the composite action describes the requested work and result collection, and the runner prints the resolved mode and layers. Required workflow and job identities are unchanged. Tests added for the run labels and resolved request. The first candidate run [50492490218](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50492490218) failed formatting in the new build workflow test. The formatter's one-line correction is applied. The run title `Draft PR #1135` is visible; the required job name remains unchanged. The run API also reports the new title in its name field; existing Pages completion routing uses the old workflow name, so verify that routing before acceptance. C02 automatic trigger is not implemented. C03 implementation: the selector now avoids repeating module tests on a verified Markdown-only Draft update; the matrix carries an explicit mode, and the module runner supports a source route using the existing source setup. The source route is now selected for ordinary Drafts; a changed build.yml, Ready and manual module requests retain installed mode. The current matrix remains in the same workflow until C02 is resolved. This is an intermediate test candidate, not the approved final architecture. Tests cover the new selection and source route. No automatic follow-up has been detached yet.

### Implementation results — 2026-12-19

Run [50492729947](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50492729947), head `079118f7d48daa65b702f5ab2eee94ecce9ae00a`, passed. The entire workflow took 114 s. Software checks finished at 81 s (57 s job); Pages finished at 113 s (72 s job). All eight independent module jobs passed, including 45 CI tests. The software run used static, unit and docs checks, with no CAD checks. This confirms C01 and the source-mode unit tests, not the source-mode workflow or asynchronous design. The two superseded runs 50492490218 and 50492641885 were cancelled after their primary format check failed. The new candidate activates source-mode module tests to measure the actual setup and verify isolation.

At this intermediate candidate, the automatic completion listener was blocked under the DEV-only constraint: [GitHub's workflow_run documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run) specifies the default-branch workflow. The existing MAIN listener in pages.yml only reconciles TEST claims; it does not dispatch module tests. The existing owner dispatch commands cannot request PR module tests. The PR job has read-only Actions permissions. No trust boundary or MAIN change is made. Do not remove the existing automatic checks until a working replacement is available.

#### Source-mode result

Run [50493402449](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50493402449), head `5a11b5259cc5e6b1da9d50b26765d7d234ea0e26`, passed. All eight module jobs ran from source. Pages installed only external dependencies; the log contains no local distribution build. The test inventory was retained. CI now has 47 passing tests.

| Job | Installed candidate 50492729947 (s) | Source candidate 50493402449 (s) |
| --- | ---: | ---: |
| Software verification | 57 | 49 |
| Module selection | 10 | 9 |
| Build | 35 | 24 |
| Documentation | 14 | 19 |
| Verification | 40 | 30 |
| Pages | 72 | 67 |
| Archive | 17 | 17 |
| Common | 14 | 16 |
| CI | 12 | 13 |
| Merge policy | 13 | 10 |
| Total workflow elapsed | 114 | 90 |
| Software result available at elapsed | 81 | 56 |

The 24-second elapsed reduction is an observation, not an isolated source-setup benchmark: the first software runner started at elapsed 24 s in the installed run and 7 s in the source run. Pages retained 340 passing and 16 skipped tests; its test execution actually increased from 49.60 to 55.33 s. Build retained 408 passing tests (14.00 to 11.55 s), Verification 93 (17.39 to 17.60 s). The source route removes local builds, not the test workload. The remaining 34 seconds after the software result are caused by the combined workflow architecture.

Completion notifications from the existing default-branch Pages workflow still appeared after these runs ([50492915490](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50492915490), [50493554034](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50493554034)); both were skipped. This shows event delivery, not a successful TEST claim update. The API reports the new display title in the run name field; compatibility with the current exact-name guard must be verified before integration.

C02 was blocked by the default-branch requirement. The maintainer subsequently approved the narrow MAIN listener PR; see C02. The source-mode candidate remains evidence of the intermediate combined workflow, not evidence of the final architecture.

### C02 implementation candidate

The listener, standard-library resolver and tests are on the issue branch and in the separate MAIN activation PR [#1136](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1136). For same-repository issue PRs into DEV, module jobs are removed from the software run. Other PRs retain the existing direct route. The separate module request resolves the parent run and tests the exact merge revision. Pages preview now uses a dispatched preview request and read-only source resolution. Stable-target PRs retain the old direct route. The software run contains only a successful opt-in marker, not a dispatch or wait. Verify both PRs and the live completion event before acceptance. No MAIN product promotion is included.

### Live asynchronous result and two reader defects

MAIN activation PR [#1136](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1136) passed Draft 50494280994 and Ready 50494658989. Owner merge run 50495122470 integrated only the three listener files at MAIN commit `c0ade5fa958645c04c09d4cde97883c6e26691b3`. No CBPF product promotion.

| Run | Start UTC | End UTC | Duration | Result |
| --- | --- | --- | ---: | --- |
| [Software 50494875083, attempt 2](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50494875083/attempts/2) | 13:49:56 | 13:50:47 | 51 s | Passed; only software runner executed |
| [External trigger 50495254399](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495254399) | 13:50:49 | 13:51:15 | 26 s | Passed; both requests sent |
| [Module tests 50495288551](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495288551) | 13:51:11 | 13:52:41 | 90 s | All eight owners passed; 53 CI tests |
| [Pages preview 50495290736](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495290736) | 13:51:12 | 13:52:36 | 84 s | Existing duplicate chapter record failure |

The trigger checked out trusted MAIN. The two follow-ups checked out the tested merge SHA `75935215de82ed6eebc1d90571277d2ca45e0e41` for head `d049f60864497bd5f036d41c210486f56d32829c` and DEV base `30a6a1adaadf0ffcb2e3631d14471dc7f5be15f4`. No publication jobs ran in the follow-ups. The 51-second software result does not include either follow-up. The software run therefore meets the intended execution boundary; the total resource cost of the independent checks remains visible separately.

The changed run display title caused the existing trusted Pages completion job to skip its name guard (notification 50495254354, versus successful job 50492332473 before the title change). Preserve the existing listener using the stable ci.yml path. MAIN-only compatibility PR [#1137](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1137) changes only the guard and its test; make the same correction in this PR.

#### C03.4 — Correct the existing shared chapter record failure

The dispatched Pages run reproduced the earlier failure on the CI-only candidate. The existing verification `VER-PAT-LINEAR-EXTENT-PROFILE` legitimately verifies both `SPEC-PROFSEL-GRID` and `BKS-SC-SKPAT-LINEAR-EXTENT`. The two related families occur in the same Sketch Modeling chapter. The chapter renderer currently treats a shared relation as a duplicate declaration; the independent audit has the same assumption. Do not remove any verification relationship or weaken duplicate HTML-anchor checks.

Render each canonical backend or verification record once in chapter order. In later families, show a link to that record within the same chapter. Keep separate family pages unchanged. In the audit, distinguish a duplicate source declaration (still an error) from two family relations to the same canonical record (valid set union). Retain exactly one HTML anchor for each required record and all existing provenance, example and navigation checks.

Additional DEV files: `site/current/layouts/shortcodes/forge-specification-chapter.html` (shared-record rendering), `site/current/layouts/partials/forge/specification-family.html` (shared record links), `modules/pages/src/forge_dev_tools/pages/chapter_audit.py` (expected record union and unique source IDs), `modules/pages/tests/test_chapter_audit.py` (shared and duplicate-source cases). No specification, verification declaration or CAD code changes. Verify the actual Pages preview, not just Python unit tests.

#### Verified repair and Draft result

The shared-record correction and completion-identity guard are implemented on DEV candidate `a4405d928897f3a9bc38baf393cc89266d2e55c1`. Its complete live sequence passed:

| Run | Start UTC | End UTC | Duration | Result |
| --- | --- | --- | ---: | --- |
| [Software 50495779283](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495779283) | 13:56:28 | 13:57:28 | 60 s | Passed; no module jobs |
| [Trigger 50495871491](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495871491) | 13:57:29 | Before follow-up completion | See run | Passed |
| [Module tests 50495889872](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495889872) | 13:57:42 | 13:59:05 | 83 s | All eight owners passed; Pages 341 passed, 16 skipped |
| [Pages preview 50495891562](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495891562) | 13:57:43 | 14:00:34 | 171 s | Templates, publisher, target/candidate rendering and browser passed |

The Pages audit verified 718 distinct controlled record anchors in five chapters, independently for DEV and candidate (260, 98, 211, 66, 83). The shared verification is represented by one chapter anchor and a link from the other family. No controlled record or test was deleted. The module and Pages run costs are separate; the software result is available after 60 seconds, not after all work ends. The 108-second failing baseline and successful new runs are different test workloads, not a controlled speed benchmark.

The Markdown-only software run 50495630759 completed; external trigger 50495653452 logged no follow-up signal and sent no requests. The earlier failed software candidate 50494627345 stopped at formatting with every module job skipped. Live failed-result filtering is also covered by the listener job guard and resolver tests; no intentional failing product commit was added.

The MAIN listener's permanent verification 50495168831 passed. Compatibility PR #1137 Draft software 50495448523 and Pages 50495448490 passed, and its Ready Pages run 50495805559 passed. Its required Ready software result is still pending at this checkpoint. The current DEV candidate is eligible for Ready verification; merge and permanent DEV checks are not yet claimed.
