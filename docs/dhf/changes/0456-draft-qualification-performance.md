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

### 3.2 Design decisions

The software checks and the independent module tests do not need each other's results. Start them in parallel on separate GitHub runners. Do not make a module test wait for the primary software checks. A failed software check is visible immediately; other relevant checks may finish independently.

The module matrix does need the list of affected modules. Keep the existing selection job and start it in parallel with the software checks. Start the selected module jobs as soon as the matrix is available. Starting every module runner before selection would also start machines for unaffected modules. Do not add a second selection job or wait for the software runner to finish.

```mermaid
flowchart LR
    E["PR event"] --> P["Runner 1<br/>Software checks"]
    E --> S["Runner 2<br/>Select affected modules"]
    S --> B["Own runner<br/>Build tests"]
    S --> D["Own runner<br/>Documentation tests"]
    S --> V["Own runner<br/>Verification tests"]
    S --> G["Own runner<br/>Pages tests"]
    P --> R["Workflow result"]
    B --> R
    D --> R
    V --> R
    G --> R
```

The four module boxes illustrate the affected owners in the baseline run. Other changes may select fewer or different owners. Each owner gets its own runner. The selection-to-matrix dependency is required to know which jobs to start. No dependency is added between the independent test jobs.

The separate Pages workflow remains separate. It is not a prerequisite for the software runner. Publication and archive jobs retain their existing dependencies and do not run on a Draft PR.

### 3.3 Code analysis

| File and code | What it does today | Change |
| --- | --- | --- |
| `.github/workflows/ci.yml`: module-select, module-tests | Starts selection alongside the software job; starts the module matrix after selection. | Keep parallel execution. Add Ready selection and explicit test mode. |
| `modules/ci/src/forge_dev_ci/classify.py`: changed_paths() | Can inspect only the latest Draft commit; Ready uses the full PR diff. | Reuse this function in the module selector. No change to this file. |
| `modules/ci/src/forge_dev_ci/module_selection.py`: main(), select_modules(), execution_matrix() | Always selects from the full PR diff; creates the installation closure for each owner. | Skip repeated module suites on a Markdown-only Draft update; retain full owner selection for software changes; add the test mode to the matrix. |
| `modules/ci/src/forge_dev_ci/workflow.py`: run_module_tests() | Builds and installs every local package before testing. | Use the existing source setup for ordinary Drafts. Keep installed tests for Ready and explicit requests. |
| `modules/common/src/forge_dev_tools/source_setup.py`: main(), external_requirements(), source_path() | Installs external dependencies and returns explicit source roots without building local packages. | Reuse the existing command unchanged. |
| `modules/build/src/forge_dev_tools/selection.py`: select() | Resolves the actual requested test layers and scope from build.yml and the event. | Keep this as the only software-test selection implementation. |
| `modules/build/src/forge_dev_tools/runner.py`: main(), run() | Executes the selected tests and records their results. | Print the resolved run scope and layers at the start; keep the existing report. |
| `modules/build/src/forge_dev_tools/qualification_plan.py`: _api_checks() | Validates the active API contract. | No change; keep the current API assertions. |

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

The actual scope of the software job comes from the existing RunSelection and report. Do not infer completion from a workflow title.

## 4. Implementation

There are three implementation steps. All work is on DEV. Keep the existing required workflow/check identity (`Step qualification / qualify-read-only`) until its separate naming change is approved. No MAIN, merge-policy or branch-protection change is included.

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

### C02 — Parallel job architecture

The current module job already has the correct data dependency:

```yaml
module-tests:
  needs: module-select
  if: needs.module-select.outputs.run == 'true'
```

Keep these lines. Do not add a dependency on the software job. Keep `runs-on: ubuntu-latest` on every matrix job and keep the existing independent failure reporting.

The current module selector does not run on the Ready transition. Extend its existing event list:

```yaml
contains(fromJSON('["opened", "synchronize", "reopened",
                    "ready_for_review"]'), github.event.action)
```

The existing manual module condition remains unchanged. This restores installed module checks on Ready after source-only Draft feedback. The existing required software check remains required; no new merge policy is proposed.

| File | Code to change | Modification |
| --- | --- | --- |
| `.github/workflows/ci.yml` | module-select | Add ready_for_review to the existing event list. |
| `modules/ci/tests/test_workflow.py` | Workflow tests | Assert that the software job and selector can start independently; assert that the matrix depends only on selection; check Ready and manual routing. |
| `docs/dhf/architecture/development.md` | Continuous integration (CI) | Document the run types and runner diagram from Section 3. |

The trade-off is explicit: a relevant independent module test can still finish after a failed software job. Do not serialize independent tests or cancel the whole workflow to make the failing run appear faster. Reduce unnecessary work in C03.

### C03 — Remove the work that caused the delay

#### C03.1 Select modules only when needed

In `modules/ci/src/forge_dev_ci/module_selection.py`, change main() to reuse the existing verified comparisons in classify.py:

```python
# Proposed structure inside main(); manual selection is unchanged.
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
| Failed Draft with mixed API/tooling changes | Failure remains visible; selected independent jobs run in parallel from source, without building local packages. Compare with 108 s. |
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

No new files or deletions are planned. No CBPF product, IR, backend, MAIN, merge-policy, snapshot or active-step change. If a necessary implementation change falls outside this list, explain the reason in this Change before editing it.

## 6. Step review evidence

Every future Step review must contain a table of all Actions runs associated with that Step, not only the final successful run. The review records the purpose, run ID and link, exact source, result, elapsed time, relevant jobs and their measured durations, and an explanation of failures, repetitions and waiting time. Include Draft, Ready, permanent DEV, merge, archive, Pages, Extended, and any other associated work, even if it failed or was cancelled. Mark unrelated runs separately rather than presenting them as Step work.

The review must retain the facts needed for later comparison, without relying on temporary Actions logs. This requirement belongs in the existing development policy; it does not require a new report generator.

## 7. Integration

Review the three implementation steps. Implement and verify on PR #1135, then integrate into DEV through the existing merge policy. Verify the accepted DEV revision. Bring that revision into Change 0455 / PR #1133 and resume A01. No MAIN promotion.

No CI implementation changes have been made yet.
