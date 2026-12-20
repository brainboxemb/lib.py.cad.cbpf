# Change Request 0457 — One build and test request, separate publication

**Status:** Proposed technical design; no implementation accepted  
**Issue:** [#1140](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1140)  
**Previous change:** [CR 0456](0456-draft-qualification-performance.md) — unchanged  
**DEV:** [44d1f909](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/44d1f9093d6591bb5ed4a2baac517a849f0960ec)  
**MAIN:** [91521015](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/91521015e9bccafbb2114b1b0bb426abe8841f00)  
**Category:** Development infrastructure; no CBPF API, CAD behavior, runtime or functional milestone change.

## 0. Basic workflow — from request to result

This is the normal workflow before considering GitHub job names, artifacts or publication details.

~~~mermaid
flowchart TD
    B["Draft / focused request<br/>build.yml"] --> S
    C["Ready / permanent acceptance<br/>ci.yml"] --> S
    S["Resolve one build and test plan"] --> Q{"CBPF checks selected?"}

    subgraph PRODUCT["1. CBPF build and verification — ci.yml"]
        direction TB
        P["Prepare and build as needed"] --> T["Run selected software checks<br/>static / unit / docs / integration"]
        T --> V["Run selected CAD model tests<br/>backend, only when requested"]
        V --> R["Upload product result and finish test job"]
    end

    Q -->|Yes| P
    R -->|Failed| F["Stop — failed result"]
    R -. Successful test job .-> M
    Q -->|No| M{"Python package tests selected?"}

    subgraph PACKAGES["2. Python package tests — module-tests.yml"]
        direction TB
        X["Use selected owners from the same plan"] --> Y["Prepare / install and test each owner in parallel"]
        Y --> Z["Upload package results and finish test jobs"]
    end

    M -->|Yes| X
    M -->|No| G["All requested software checks passed"]
    Z -->|Failed| F
    Z -->|Passed| G
    G -. "PR, if requested" .-> W["Pages preview"]
    G -. "Permanent integration" .-> D["Publish verified results"]
    D -.-> A["Archive if required"]
    D -.-> O["Agent / Pages / applicable history and Extended"]
    A -. "When archive is required" .-> O
~~~

The two outlined software execution blocks are independent Actions runs, not jobs within one run. Within the first block, only the selected layers run, in their configured order; environment preparation and report collection are performed as required. Selecting the backend layer alone does not silently select the other layers. An ordinary automatic Draft without an explicit request uses the defaults in ci.yml.

The package block is also software testing, not a publication activity. For a combined request, it starts after the product test job succeeds and its evidence is uploaded. An ordinary PR also finishes its software workflow before dispatch. A dispatched software run may still be closing its short dispatch job; all test work is already finished. For a package-only request, skip product execution; a normal PR still records the plan in its required check, whereas a direct package dispatch needs no product run. A failed product run starts no package or delivery work. A failed package result prevents complete acceptance.

"All requested software checks passed" is a condition evaluated from exact results, not an additional runner or a waiting job. Draft success is feedback, not permission to merge. Ready success requires all mandatory checks. Permanent success starts the separate publication work. The product and package runs never wait for publication. The last delivery box is expanded in §7; an archive-required DEV agent publication waits for the archive outcome, not the software runner.

## 1. Problem

build.yml is the developer's request to build and test selected software. Today it selects product checks but does not select tests of the eight Python infrastructure packages. A second selector uses the changed paths to decide which packages to test. Changing build.yml itself can select the Build package and its dependents and forces installed-package mode, even when the developer only asked for one product test.

The software workflow can also run the same package test directories as the independent package matrix. It combines product testing, package tests, evidence publication, archive and agent work in one YAML file. Separating runs in CR 0456 did not separate the jobs defined by that file.

### 1.1 Observed execution and exact cause

| Evidence | Actual work |
| --- | --- |
| [50494875083](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50494875083), software PR | One successful qualify-read-only job; six skipped jobs. |
| [50495288551](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50495288551), package follow-up | One selection job, eight successful package jobs, five irrelevant skipped jobs. |
| [50474387794](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50474387794), permanent S185 | qualify-and-publish, archive-accepted, publish-agent and request-dev-pages all ran. The software job's tooling_tests ran 539 cases in 39.3 s (job 155742402556). |

The source-level overlap is concrete:

| Package suite | Aggregate tooling_tests in product static checks | Independent package job |
| --- | --- | --- |
| modules/common/tests | Yes | common |
| modules/verification/tests | Yes | verification |
| modules/documentation/tests | Yes, except test_api_contracts.py | documentation |
| modules/build/tests | Yes | build |
| modules/archive/tests | No | archive |
| modules/pages/tests | No | pages |
| modules/ci/tests | No | ci |
| modules/merge-policy/tests | Separate unconditional unittest step on PRs | merge-policy |

The four aggregate paths are returned by source_setup.qualification_packages(), read by qualification_plan._tool_packages(), and passed to pytest by qualification_plan.build_checks(). runner.run_step() sets aggregate_tooling for full Ready/permanent and certain Draft requests. CI module_selection.execution_matrix() selects the same owner directories, then workflow.run_module_tests() runs each directory in a separate environment. Thus the duplication is in the invocation, not merely in test names. Exact matching testcase IDs and environment-specific differences have not yet been measured on the same revision; the implementation tests must establish equivalence before removing the aggregate invocation. The 539 count is a baseline, not a claim that precisely 539 cases run twice in every PR.

## 2. Required behavior

1. Explicit build.yml requests control all developer software test work. A request for only a SolidCraft adapter test must not start unrelated package tests.
2. The root ci.yml supplies automatic Draft defaults and mandatory Ready/permanent scope. A temporary request cannot waive acceptance.
3. Product and package tests use one resolved request. Package test execution remains independent and parallel; package dependencies are installed as dependencies, not automatically tested for an explicit owner request.
4. Product tests and evidence upload finish before independent package work. All required software results must pass before permanent evidence publication or merge. A final dispatch job may submit the next run but never waits for it. No software runner waits for publication, archive, agent or Pages delivery.
5. Keep existing product and API checks, package isolation, runtime pins, exact source checks and frozen archives. Do not remove assertions to meet the elapsed-time objective.
6. GitHub YAML only wires existing Python commands, permissions, inputs, outputs and jobs. No new service, scheduler, branch family, separate request file or second test selector.

## 3. Configuration changes

### 3.1 Root build.yml (temporary development request)

The existing schema and branch ownership remain. Extend schema 1 with the optional keys modules and pages_preview. Product selection remains steps, layers and, for the current backend layer, library_tests. A module-only request omits both steps and layers. Reject exactly one of those keys, empty product selections, unknown keys, duplicate owners, invalid names and a request that selects neither product nor packages. pages_preview is a separate optional boolean for a PR preview, not a package suite.

Example A — only a CAD test (no automatic package or website work):

~~~yaml
schema: 1
branch: issue/1140-ci-workflow-separation
steps: [step0185]
layers: [backend]
library_tests:
  - integration/backend/solidcraft/test_adapter_box.py
modules: []
~~~

Example B — only the CI and Build package suites:

~~~yaml
schema: 1
branch: issue/1140-ci-workflow-separation
modules: [ci, build]
~~~

Example C — selected product and package checks:

~~~yaml
schema: 1
branch: issue/1140-ci-workflow-separation
steps: [step0185]
layers: [static, unit]
modules: [documentation, verification]
pages_preview: true
~~~

| modules value in an explicit request | Result |
| --- | --- |
| Omitted or [] | No package suites. Existing branch-owned product requests therefore become truly product-only. |
| Nonempty list | Exactly these owners, in deterministic order. |
| all | All registered owners, each once. |
| auto | Affected owners plus reverse dependency owners, using the existing ownership helper. |

Explicit requests use source-mode package tests. Ready and permanent use installed-package tests. A build.yml edit alone does not force installed mode. The automatic mode ignores build.yml as a reason to run the Build suite: the request controls selection, not the fact that its file changed. A change to the actual Build implementation or root ci.yml still selects the applicable owner. Explicit pages_preview defaults to false. Automatic Draft and Ready retain the existing Pages path-selection rule; a successful product/module result is not a Pages result. A standalone module-only manual request cannot request a PR Pages preview.

### 3.2 Root ci.yml (permanent policy)

Preserve runtime pins, active_step, steps and run_strategy. Add the following exact policy at the root:

~~~yaml
modules:
  draft: auto
  static: [common, verification, documentation, build, archive, pages]
  ready:
    required: [common, verification, documentation, build, merge-policy]
    affected: true
  permanent:
    required: [common, verification, documentation, build]
    affected: false
~~~

The static list explicitly preserves the existing lint, format and typing coverage of six infrastructure owners without selecting extra package test suites. A focused or automatic Draft runs static checks only for the selected owners in this list. Ready/permanent runs all six static checks; an owner not selected for its suite has a static-only matrix entry. No extra suite is implied by a static-only entry.

This retains the current mandatory four aggregate owners in Ready/permanent, the unconditional Ready merge-governance suite and the Ready affected-owner checks. The union is deduplicated. Mandatory acceptance uses this policy, never build.yml. Automatic Draft retains cheap product feedback and selects affected packages, but does not automatically run the governance unit suite for unrelated focused work. The lightweight branch-role and live governance validation remain where necessary. Permanent does not repeat unrelated additional Ready suites.

A repository without the new modules policy is a legacy revision: retain its existing qualification and report contract. The active root obtains the new policy in the same commit that removes the aggregate check. No historical snapshot is edited.

## 4. Python design

### 4.1 Selection and dependencies

~~~mermaid
classDiagram
    class RunSelection {
        steps
        strategy
        strategy_source
        mode
        scope
        library_tests
        module_names
        module_mode
        pages_preview
    }
    class Module {
        id
        impact
        watch
        dependencies
        pytest
    }
    class selection {
        select()
        resolve_library_tests()
    }
    class module_selection {
        load_modules()
        select_modules()
        manual_selection()
        dependency_closure()
        execution_matrix()
        resolve_module_request()
    }
    class build_request {
        read_build_request()
        read_module_policy()
    }
    selection --> RunSelection
    selection --> build_request
    selection --> module_selection
    module_selection --> Module
~~~

The diagram names actual existing classes/functions or the explicitly proposed additions below. It does not introduce another orchestration object.

| File / symbol | Exact modification |
| --- | --- |
| modules/build/src/forge_dev_tools/selection.py: RunSelection | Append module_names: tuple[str, ...] = (), module_mode: str = "source", pages_preview: bool = False. Append fields to preserve existing positional callers such as maintenance_workflow.py. |
| selection.py: select() | Use a shared read_build_request() for the existing branch-local validation. For an explicit request resolve its modules value; for automatic Draft resolve the draft policy; for Ready/permanent resolve the appropriate mandatory policy. Permit steps={} only for a valid module-only focused request. Preserve _library_paths(), resolve_library_tests(), layer order, strategy and legacy selection. Full product Draft may be eligible for product evidence reuse; module source results never satisfy installed Ready checks. |
| modules/common/src/forge_dev_tools/build_request.py (new) | Move the existing YAML read, schema/branch validation and inherited-override check from selection.py here. Expose read_build_request(root, branch, *, ignore_inherited=False) -> dict or None and read_module_policy(root, mode) -> dict. Validate module syntax once; product layer/path validation remains in selection.select(). This is a shared parser extracted from existing code, not another request parser. |
| modules/common/src/forge_dev_tools/module_selection.py (move) | Move Module, load_modules(), select_modules(), manual_selection(), dependency_closure() and execution_matrix() from modules/ci/src/forge_dev_ci/module_selection.py. Add resolve_module_request(modules, request, paths) -> tuple[str, ...]: exact list/all, auto from changed paths, or required plus affected union. Exclude build.yml from automatic impact paths, not from explicit config validation. |
| modules/ci/src/forge_dev_ci/module_selection.py | Remove the duplicated owner registry/selection implementation and existing event-specific selection in main(). Keep the CLI as a thin adapter: resolve the shared manual request or read the validated parent plan and emit the existing matrix output. Never recompute another affected-owner set for a parent request. |
| modules/ci/src/forge_dev_ci/classify.py | Extract existing changed_paths(), _diff_paths(), _valid_sha() to modules/common/src/forge_dev_tools/change_paths.py; needs_build() and CLI remain in CI. Both product and package selection use the same verified comparison. Ready uses full PR diff; ordinary Draft software-change detection retains its incremental Markdown-only behavior. |
| modules/ci/pyproject.toml and modules/merge-policy/pyproject.toml | Declare existing common package dependency for shared request/owner selection and trusted verification; CI no longer needs its own separate direct PyYAML declaration unless a remaining import requires it. Common already owns pinned PyYAML. Build already depends on Common. No Build dependency on CI or merge-policy. |
| .github/actions/software-changes/action.yml | Add common/src to the existing direct source PYTHONPATH. change_paths remains standard-library-only; no package installation for classification. |
| modules/*/ci.yml | Move workflow watch entries to their actual owners: ci watches module-tests/pr-follow-up; build watches publish-results and qualify; archive watches archive; verification watches publish-agent; merge-policy watches its workflow and the software acceptance path. Keep existing API/specification watches and conservative unknown-path behavior. Remove build.yml from the Build watch list. |

Trusted listeners and merge policy import these helpers from trusted MAIN code, not from the candidate. Prepare common source dependencies using the existing source_setup.py and pinned PyYAML. The candidate tree is read as data for config, package metadata and verified diffs, never executed by a privileged listener.

### 4.2 Product checks and package checks

| Existing code | New behavior |
| --- | --- |
| runner.main() | Resolve selection once. Write build/test-plan.json before executing checks. Log selected steps/layers, packages, mode and preview. If selection.steps is empty, do not call run(); validate request and finish successfully. |
| runner.run_step() | Remove the modern-root aggregate_tooling heuristic. Pass the selected product layers to build_checks(). Retain the old aggregate path only for legacy revisions/maintenance evidence. |
| qualification_plan.build_checks() | For the new policy, remove the general tooling_tests invocation from static. Do not remove lint, format, typing, architecture, _api_checks(), composition, source integration, product or CAD tests. Product static lint/type checks cover product sources; infrastructure static checks remain available for the selected package owners. |
| qualification_plan._tool_packages(), _tool_tests(), _api_test_path(), _api_checks() | Preserve the legacy owner helpers for historical checks. For the new policy, do not run the four owner pytest suites through the product planner. Keep the active API-contract node as a product prerequisite; the independently selected Documentation suite still checks its package contract. Its active-mode product assertions are distinct; compare the exact case and mode before eliminating any overlapping invocation. |
| qualification_plan runtime_health dependencies | Remove tooling_tests from the new product plan's prerequisites. Keep all existing product source/API/setup prerequisites before CAD. Package suite failure now prevents complete software acceptance/publication, but does not prevent CAD already started by a successful product-source plan. This is the explicit ordering trade-off of software-first feedback with separate package runs. |
| .github/workflows/ci.yml: Verify repository merge governance | Move the general unconditional unittest suite to the merge-policy package matrix; keep Validate PR branch roles and Verify live merge-policy metadata for governance changes. The software-changes action still classifies the exact source, but its test_classify.py unittest invocation belongs to the CI package suite, not every product request. Ready includes merge-policy in the mandatory set. |
| modules/ci/src/forge_dev_ci/workflow.py: run_module_tests() | Keep isolated venv, installed/source setup, pip check, pytest/unittest and Pages import isolation. Receive exact module name, closure and mode from the common plan. Run that owner's tests once. Apply selected-owner lint/format (using the existing Ruff pin) and package-owned static checks, so moving product static paths does not silently drop coverage. Do not run CAD. |
| qualification_report.py | Replace modern aggregate_tooling message with separate product/package result description. Historical manifest rendering remains supported. |

Installed package tests must pass the same test inventory as the replaced source aggregate tests; if an installed test does not provide equivalent assertions or genuinely checks a different environment, retain the distinct requirement and record the reason. Do not retain a second invocation of an entire suite merely to run a different import setup. Compare node IDs and outcomes on the same checkout; keep package import and dependency isolation explicitly.

## 5. Workflow design

### 5.1 Software workflow — .github/workflows/ci.yml

Keep workflow name **Step qualification** and required job ID/name **qualify-read-only**. Use that single software test job for PR, manual software requests and MAIN/DEV integration. Add only the short dispatch job specified in §5.3 for non-PR runs with follow-up work. Remove qualify-and-publish, archive-accepted, publish-agent, request-dev-pages, module-select and module-tests from this workflow. The former permanent job becomes read-only software steps in the same job. No job in this workflow writes a Git branch. Only the separate dispatch job has actions:write; the test job stays read-only.

Retain pull_request opened/synchronize/reopened/ready_for_review/converted_to_draft, push main/dev and workflow_dispatch. Keep mode (focused/qualification), step, layer, run_strategy and adoption_artifact_id inputs. Add optional integration_source (exact accepted permanent SHA), passed only by the automatic merge-policy qualification request. With this input compare the checked-out revision with its first parent; reject a moved source. A documentation-only integration records an empty test plan without running product or package checks. A manual qualification request omits this input and still runs the requested checks, even at a documentation-only revision. A focused manual request cannot supply integration_source, and its source-mode result never triggers permanent publication, even on MAIN or DEV. Remove module, parent_run, archive mode, source_sha and evidence_sha inputs. The job has contents: read, actions: read, pull-requests: read; no contents/actions write. Checkout exact tested revision with persist-credentials:false. Preserve existing required branch and software-change checks, Draft auto-focus, Ready active-step and permanent adoption paths. Conditional test work is within the one software job. The dispatch job is skipped for PRs and for requests with no follow-up work.

~~~mermaid
flowchart TD
    E["PR / manual / permanent"] --> C
    subgraph SW["ci.yml — Step qualification"]
        C["qualify-read-only: validate request and source"] --> S["Resolve request and retain test plan"]
        S --> P["Execute selected product checks, if any"]
        P --> R["Upload evidence; test job succeeds"]
        R -->|"Non-PR, follow-up required"| N["dispatch-next"]
    end
    R -. "PR: workflow_run after completion" .-> L["Trusted MAIN dispatcher"]
    N -. "Explicit workflow_dispatch" .-> L
    L -. "Selected package owners" .-> M
    subgraph MOD["module-tests.yml — Module Tests"]
        M["module-select: validate parent plan"] --> T["module-tests: parallel owner matrix"]
        T -->|"All selected jobs passed; follow-up required"| H["dispatch-next"]
    end
    H -. "Explicit workflow_dispatch" .-> L
    L -. "Verified permanent results" .-> D["publish-results.yml"]
    L -. "Applicable PR preview" .-> W["pages.yml"]
~~~

For an automatic PR with only a module request, the required PR job validates and records the request, but runs no CBPF build, product suite or CAD checks; this short PR job is necessary to retain the protected check identity. A manually requested module-only run starts module-tests.yml directly and does not start ci.yml at all. No empty software build is created just to start a manual package test.

### 5.2 Package workflow — .github/workflows/module-tests.yml (new)

Workflow name **Module Tests**. Trigger workflow_dispatch only, optional parent_run string in id:attempt format. Without parent_run read the branch-owned module-only build.yml from the exact dispatch SHA (manual module tests); reject a mixed/product request and use ci.yml instead. No independent module/all input; the developer changes build.yml. Automatic dispatch passes only parent_run.

Move existing module-select and module-tests jobs from ci.yml into this file. Keep names Select affected modules and matrix.module, separate runners, fail-fast:false, existing packages/runner/mode matrix and artifact uploads. The selector checks the branch and exact source; for parent requests downloads and validates the parent plan and checks out its exact tested merge or permanent source SHA. The matrix consumes that source and emits per-owner reports. Both test jobs have read-only permissions. Add the short dispatch-next job in §5.3, which runs only for a successful parent-backed matrix with applicable follow-up. No product, archive or publication job is added.

Manual example:

~~~sh
gh workflow run module-tests.yml --ref issue/1140-ci-workflow-separation
~~~

A combined or product-only request uses the normal PR event or the existing focused ci.yml dispatch. A manual module-only result does not satisfy Ready/permanent acceptance.

### 5.3 Trusted completion and explicit dispatch — .github/workflows/pr-follow-up.yml

**Problem to solve:** a successful dispatched Module Tests run does not reliably start the next completion listener. The missing listener run is observed; its cause has not been established. GitHub documents that workflow_dispatch and repository_dispatch are exceptions to GITHUB_TOKEN event suppression, and that workflow_run chains have a depth limit. Neither fact proves why this particular completion is missing. Do not make the implementation depend on an assumed root cause.

References: [Triggering a workflow](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow) and [workflow_run](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_run).

**Required change:** retain the existing trusted MAIN dispatcher and make handoff explicit after the software or package test jobs. The dispatcher has two entry points:

| Entry point | Source and behavior |
| --- | --- |
| workflow_run, completed, Step qualification | First hop for a successful PR. No actions:write in the PR software job. Preserve the existing legacy PR route until promotion. Do not rely on this event for permanent integration or Module Tests. |
| workflow_dispatch | Explicit notification with required string inputs producer_run (run ID:attempt) and source_sha (exact tested commit). Run the dispatcher on MAIN; independently resolve producer type, verify identity and choose the next allowed operation. No caller-supplied workflow name, branch, command or publication authority. |

Add dispatch-next to the following workflows. These jobs submit a request, not execute tests, publish files or wait for another runner.

| File / job | Condition and needs | Permissions and operation |
| --- | --- | --- |
| ci.yml / dispatch-next | needs: qualify-read-only; successful non-PR test job with applicable follow-up. A PR never uses this job. | actions:write only; no checkout, no candidate scripts, no secrets. Pass the successful test job's exact source_sha and this run ID:attempt. |
| module-tests.yml / dispatch-next | needs: [module-select, module-tests]; parent-backed run, all selected matrix jobs and uploads successful, applicable follow-up. No always() or continue-on-error. Manual module-only tests and PRs without preview need no notification. | actions:write only; no checkout, no candidate scripts, no secrets. Pass module-select's verified source output and this run ID:attempt. |

Both jobs use a fixed destination:

~~~sh
gh workflow run pr-follow-up.yml --ref main \
  -f producer_run="$PRODUCER_RUN" -f source_sha="$SOURCE_SHA"
~~~

Set GH_TOKEN and GH_REPO using the GitHub job context. PRODUCER_RUN comes from github.run_id and github.run_attempt. SOURCE_SHA comes from the successful test job or module-select output, not the current tip of the dispatch target. The test job exposes the exact plan source and whether follow-up is needed; module-select derives these outputs from the verified parent plan. Keep workflow registration/input names identical on MAIN and DEV.

A dispatch job without checkout does not make an unreviewed workflow definition trusted. The PR first hop runs exclusively on MAIN. For PRs requiring a package handoff, the dispatch-capable package workflow definition must come from the reviewed receiver ref (accepted DEV after activation; the exact owner-reviewed implementation ref during C05). If a PR changes its own workflow definition, do not give that definition dispatch authority; execute the PR's test source in read-only jobs from the reviewed receiver. The owner-reviewed activation ref is a bounded migration exception, not a new permanent branch. Direct manual non-PR requests with dispatch authority must likewise be owner-controlled; external fork code never runs in such a job.

| Verified source | Next operation |
| --- | --- |
| Failed or cancelled required test job, incomplete or stale evidence | None. |
| Successful current PR software, selected modules | Dispatch module-tests.yml with parent_run and exact source validation. |
| Successful current PR, no modules | Dispatch preview if requested; otherwise none. |
| Successful current PR module tests | Preview if requested; no permanent publication. |
| Successful permanent software with selected modules | Dispatch module-tests.yml on the accepted producer ref with parent_run. |
| Successful permanent software with no selected modules | Dispatch publish-results.yml with exact software parent, if product evidence exists. |
| Successful permanent module tests | Dispatch publish-results.yml with exact software parent and module run. |
| Markdown-only PR | No automatic module or preview work. |
| Markdown-only permanent integration | Existing MAIN Pages or DEV agent/Pages documentation delivery route; no fake test evidence. |

**Verification at the handoff:** the explicit notification can arrive before dispatch-next finishes. Do not require the producer's entire workflow to be completed at this point. Require the exact service run ID, attempt, workflow path, repository, tested source/tree and expected successful test jobs, including evidence uploads. The only permitted unfinished job is the identified dispatch-next job. Reject failed/cancelled tests, unknown jobs, stale or mismatched identities and missing artifacts. For PR workflow_run, require the completed successful software run. For merge and reuse, keep the full existing completed-run acceptance rules.

In pr_followup.py, separate handoff verification from completed-run acceptance while reusing the existing service and artifact validation. Update software_route(), parent_context(), load_parent_plan(), verify_module_results() and complete_modules() so the expected graph includes the one conditional dispatch-next job. The publication and preview receivers use the same validated handoff contract when a dispatch job is still finishing; they do not wait or accept a notification as proof of tests. Merge policy continues to require exact completed mandatory test evidence. In delivery.py, retain all existing accepted-source and immutable evidence checks; do not infer the product source from the receiver's github.sha.

The dispatcher uses the existing allowlist, exact source/ref validation and duplicate guard for a producer ID:attempt. Use the same concurrency key for an explicit notification and a legacy event referring to the same producer. A request to a stub or moved source is rejected. Subsequent publication, archive and agent steps already explicitly dispatch their successors as specified in §7. A failed downstream run does not change the earlier test result; a failed submission is visible in the dispatch job and can be retried with the same exact identities. No polling, additional credential, service or scheduler.

Same-repository PRs targeting MAIN or DEV use the same resolved plan. The new Pages workflow must not also render a direct preview for these PRs. During migration, the old MAIN Pages workflow retains its existing direct route until the new product contract is promoted there. The external-fork direct Pages checks remain read-only during migration; external-fork package dispatch and merge evidence must be resolved before full DEV policy adoption.

### 5.4 External fork PR compatibility

A fork's head branch cannot be used as a workflow_dispatch ref in this repository. Do not copy the fork branch into the repository, grant write permission to candidate jobs or run candidate source in the completion listener. Preserve the existing owner-reviewed temporary-branch merge roles.

A successful fork software PR requests module-tests.yml on the reviewed DEV branch with the exact parent_run. This route is available only after DEV contains the implementation; before that, refuse dispatch rather than run a stub. The workflow definition comes from DEV; its selector reads the verified plan before checking out the exact PR merge SHA. Selection and matrix jobs remain read-only, with checkout credentials disabled and no repository secrets passed to the candidate commands. No new workflow or selector is required. The dispatch ref is DEV, not a claim that the product was tested on DEV.

Bind the plan to the source repository as well as head SHA and ref. Read the current PR and the parent run through the repository API. A fork run may omit its PR association; in that case require a unique open PR for the authenticated head repository, branch and SHA, a current supported base, the exact ordered merge parents and matching plan/tree. Refuse ambiguous, closed or moved PRs, stale run attempts and conflicting service PR associations. The parent-plan artifact may have a different head repository ID only for this verified PR route; its base repository and origin metadata must still match. The permanent artifact, adoption and publication paths retain their same-repository requirement.

The trusted merge gate searches for the package run on the receiver ref and verifies its exact parent, selected owners, report identities and tested merge SHA; it never substitutes a MAIN product result. A fork result never starts permanent publication. Preserve the existing direct read-only Pages preview for external forks during migration; do not dispatch another preview on a nonexistent fork ref. Moving that preview behind software completion requires a separately reviewed MAIN Pages receiver. Before full DEV policy adoption, prove the package route with a live external-fork PR or retain the old accepted workflow and report the unverified route. Required negative tests: ambiguous PR identity, mismatched source repository or SHA, stale base/head, wrong receiver ref, rejected artifact origin, missing owner report and attempts to publish a fork result.

## 6. Run and evidence interfaces

### 6.1 Test plan

Add build/test-plan.json to the software run, uploaded separately as test-plan-a<run_attempt> (not inside step-evidence). runner.main() writes the resolved request before checks. For a Markdown-only run the workflow writes a no-work plan through the shared Common test_plan.write_plan() function; the Build runner uses the same function for a resolved software request. No-work planning does not install the product or create a synthetic successful test report. Example for a focused PR (illustrative run ID and SHAs):

~~~json
{
  "schema": 1,
  "repository": "brainboxemb/lib.py.cad.cbpf",
  "run_id": 123,
  "run_attempt": 1,
  "event": "pull_request",
  "source_sha": "<tested merge SHA>",
  "tree_sha": "<tested tree SHA>",
  "head_repository": "brainboxemb/lib.py.cad.cbpf",
  "head_sha": "<PR head SHA>",
  "base_sha": "<PR base SHA>",
  "ref": "issue/1140-ci-workflow-separation",
  "pr": 1141,
  "draft": true,
  "steps": {"step0185": ["static", "unit"]},
  "library_tests": [],
  "strategy": "fail-fast",
  "module_names": ["documentation", "verification"],
  "module_static_names": ["documentation", "verification"],
  "module_mode": "source",
  "pages_preview": true,
  "request_source": "build.yml"
}
~~~

For permanent runs source_sha is the exact MAIN/DEV commit, ref is the lane, head_sha is source_sha, base_sha is its first parent, pr is null and draft false. Store the request's actual resolved steps, not requested but omitted cases. The workflow service, not the file, establishes success. Canonical JSON digest is SHA-256 of sorted-key compact UTF-8 JSON. Use existing Git/API SHA validation and safe evidence extraction; reject unknown schema, unexpected paths, missing artifact, multiple matches or mismatched digest/source/attempt.

Keep the existing product step-evidence archive layout: build/summary.json and build/stepNNNN/**, with the original manifest and test report bytes. First attempt retains the existing name step-evidence for Pages and reuse compatibility; subsequent attempts use step-evidence-a<attempt>. Do not reuse a rerun artifact as an ordinary first-attempt Ready/adoption source. For publication the selected attempt's artifact must match its exact service run/job identity. Existing qualification-reuse and permanent-qualification-binding contracts retain their names.

### 6.2 Package results

Selector uploads module-plan-a<attempt>: parent_run, parent plan digest, exact source/tree, module run/attempt, selected owners and mode. The matrix is the union of suite and static owners. Each owner runs only its indicated checks and uploads module-<owner>-a<attempt> containing JUnit or unittest output when a suite is selected, static.log when static checks are selected, and result.json:

~~~json
{
  "schema": 1,
  "parent_run": "123:1",
  "plan_digest": "sha256:<digest>",
  "source_sha": "<tested source SHA>",
  "module_run_id": 124,
  "module_run_attempt": 1,
  "owner": "build",
  "mode": "installed",
  "checks": ["static", "tests"],
  "result": "passed"
}
~~~

The result field reflects actual command exit status; upload failure fails the job. The trusted verifier checks service path .github/workflows/module-tests.yml, run/attempt, successful selection and every exact expected owner job and report. For explicit handoff, apply §5.3 to the additional dispatch-next job; for merge acceptance require the completed run. It checks matching parent and plan, not just a green overall conclusion. Require nonempty JUnit inventories with unique case identities and declared totals matching observed cases; reject failed or entirely skipped suites. Unittest summaries must contain at least one passing case. A static-only owner retains only its static report. Unknown extra owner, missing owner, stale/failed parent, wrong mode, report mismatch or inconsistent source means incomplete acceptance. Existing installed setup checks remain in the job log. Use a single shared read-only verify_module_results(repo, parent_plan, module_run) function in CI trusted helper code, called by both merge policy and publication listener.

### 6.3 Merge and product reuse

The existing protected check proves the product result (or a validated focused module-only request); it is not sufficient by itself for Ready acceptance under the new policy.

| Existing caller | Exact change |
| --- | --- |
| modules/merge-policy/src/forge_dev_merge_policy/merge.py: qualify(), primary_evidence(), require_primary_job() | Keep path and required job identity. After current successful Ready product result and exact merge-parent verification, resolve mandatory module owners from trusted common policy against the exact PR tree/diff. Require successful matching installed module results for that parent attempt before /merge. Do not wait or poll inside a merge command: reject incomplete evidence and allow the owner to retry. |
| merge.py: adoption_binding(), capture_adoption_binding(), record_adoption_binding(), verify_adopted_execution(), prepare_permanent_reuse() | Preserve existing source/tree/parent/environment guards and first-attempt restriction. The adoption binding remains about product evidence; record validated Ready module run/attempt and plan digest separately in the trusted binding if present. Permanent module results must still satisfy the current permanent plan. No reuse of an old source-mode module run for installed checks. |
| merge.py: prepare_reuse(), qualification_artifact() | Preserve exact product reuse eligibility and artifact names for first attempt. Reject old/new product check-plan mismatches and fall back to fresh product execution. |
| modules/build/src/forge_dev_tools/runner.py: _reuse_primary(), _reuse_permanent() | Retain runtime/environment and exact source gates. Validate new product check plan with no aggregate suite. Do not copy previous module results into a new plan. |
| modules/build/src/forge_dev_tools/migration_audit.py: _REQUIRED_REPORTS, validate_primary_receipt(), validate_adoption_receipt() | Legacy reports still require tooling.xml and aggregate_tooling=true. New product plans require the actual new product report set, exact checks and plan, no synthetic tooling.xml. A new complete acceptance additionally requires the separate verified module receipts. Product reuse validates product reports only; merge/publication validate the complete result. |
| modules/pages/src/forge_dev_tools/pages/inputs/test_evidence.py: ClaimEvidenceSource.collect(); pages/workflow/preview.py: _candidate_evidence() | Preserve ci.yml product artifact source. Select exact run/attempt artifact name; no product evidence for module-only request. Display product result as product evidence, not as proof that package tests passed. Keep existing TEST claim isolation and stale evidence guards. |

Do not weaken the existing live governance check. Changes to required configuration/workflow behavior still need review under the current merge policy. During migration, compatibility is determined by trusted accepted base revision support, not by a missing artifact supplied by a candidate. Once DEV has the new contract, a missing plan cannot fall back to the old gate.

## 7. Permanent delivery workflows

Use the existing publisher and archive implementations. The new workflows are independent of software execution. Dispatch with explicit identities, never job outputs from a different run or machine-local files.

~~~mermaid
flowchart TD
    S["Exact accepted product and package results"] -.-> P
    subgraph PUB["publish-results.yml"]
        P["publish-results: validate and publish evidence"]
    end
    P -. "DEV newly accepted step" .-> A
    P -. "DEV ordinary integration" .-> G
    P -. "MAIN Pages/history and applicable Extended" .-> W["Existing independent workflows"]
    subgraph ARC["archive.yml"]
        A["archive-accepted: exact source/evidence"]
    end
    A -. "Successful automatic archive" .-> G
    subgraph AG["publish-agent.yml"]
        G["publish-agent: exact DEV source"]
    end
    G -. "Existing Pages failure rule" .-> D["pages.yml — DEV"]
~~~

| File / job | Trigger, inputs, work |
| --- | --- |
| .github/workflows/publish-results.yml / publish-results | workflow_dispatch on the accepted producer ref (MAIN or DEV); parent_run (required), module_run (empty only when no modules). One job validates current successful permanent ci.yml run, plan and installed module results; checks out exact reviewed MAIN/DEV source, downloads product evidence by artifact ID/digest, runs existing publisher, requests downstream workflows without waiting. contents:write, actions:write, read inputs only from authenticated service. |
| .github/workflows/archive.yml / archive-accepted | workflow_dispatch on accepted DEV; source_sha, evidence_sha, mode (automatic/archive), parent_run for automatic. Move the current archive-accepted steps, retain concurrency group archive-steps with cancel-in-progress:false, exact archive checks, fetch ancestry and history request. Automatic successful archive requests agent delivery. Explicit recovery retains existing history-only behavior. |
| .github/workflows/publish-agent.yml / publish-agent | workflow_dispatch on accepted DEV; source_sha, evidence_sha (empty for documented no-new-evidence route), parent_run, software (boolean from verified plan). Validate current DEV and evidence/required archive; check out exact accepted source and call existing publish_agent(). After the agent attempt, request DEV Pages if software=true or agent passed; retain existing rule that an agent failure does not block software-triggered Pages delivery. No agent or Pages work on MAIN. |

The trusted completion listener handles the permanent Markdown-only route without creating a fake successful product receipt. All write-authorized jobs independently validate the originating permanent service identity and source. Reviewed accepted permanent code may be executed only after that validation; candidate PR checkout is never executed in a write-authorized publication job.

### 7.1 Existing publisher interfaces

- modules/build/src/forge_dev_tools/publish_evidence.py: change publish_integrated(repo) to accept explicit verified lane/source and publication origin, instead of using the new delivery workflow's GITHUB_REF_NAME/GITHUB_SHA. Preserve revision_step(HEAD), revision_step(HEAD^1), synchronized DEV snapshot guard and accept_step calculation.
- publish() and _evidence_steps(): accept the verified product origin (repository, source, event, run ID and attempt) and validated module receipts. In adoption checks use the originating software run's authenticated identity, not the delivery runner's environment. Keep all existing adoption.json, manifest, tree, parent, required snapshot, setup and artifact inventory checks. Never overwrite GITHUB_* to impersonate the originating run.
- Download step-evidence into an empty build directory using existing bounded evidence_archive.extract_evidence(); validate exact manifest/source before any write. Preserve original product bytes, including adoption receipts. Retain the existing Git tree construction, source/target ref leases and immutable snapshot protections.
- Persist the new package plan, receipt and per-owner reports in the same build branch under module-evidence/current/ for ordinary integration or module-evidence/stepNNNN/ for newly accepted steps. Write that subtree in the same publication index/commit as existing evidence; never add files to or rewrite the original product manifest. Frozen package evidence is immutable like the corresponding step. No additional storage branch.
- modules/archive/src/forge_dev_tools/archive_workflow.py: keep resolve_identity(), fetch_ancestry(), archive_checkout(); map explicit workflow inputs to its existing source/evidence/mode contract. Validate automatic archive origin before using it. Recovery continues to use trusted current archive code for historical source.
- modules/verification/src/forge_dev_tools/publish_agent.py: keep publish_agent(repo, source); CLI accepts explicit validated source for delivery instead of inferring it from a MAIN workflow checkout. Preserve current DEV ref and clean checkout guards.
- modules/ci/src/forge_dev_ci/workflow.py: retain request_workflow() and existing Pages/history/Extended dispatch; supply the validated source/lane/evidence instead of the delivery workflow's own ref/SHA when requesting Extended. Add archive and agent dispatch calls to the existing helper, no second dispatch implementation. Preserve exact request logging and retry inputs.
- modules/merge-policy/src/forge_dev_merge_policy/workflow.py: qualification dispatch remains ci.yml --ref target -f mode=qualification with existing optional adoption binding; for an accepted workflow supporting integration_source, also pass -f integration_source=<exact accepted SHA>. This includes documentation-only integration; the old receiver continues to skip these requests until migration. Change parse-dispatch for /build dev archive <source> <evidence> to archive.yml --ref dev -f mode=archive with the same exact SHAs. Retain owner authorization. During migration select old/new route based on trusted accepted source support.

## 8. Implementation changes, in order

These are implementation packages, not investigation tasks. The design above defines the required behavior before code changes.

| Step | Exact implementation | Acceptance before next step |
| --- | --- | --- |
| C01 — Shared request | Extract existing request/owner/diff functions to the three Common paths in §4.1; update imports, dependency metadata, selectors, configuration and module watch files. Extend RunSelection and add plan output; do not activate the new root policy yet. | Existing selection behavior retained for legacy inputs; new focused examples and mandatory policy resolve exact plans. No duplicate parser. |
| C02 — Package execution | Add module-tests.yml with existing matrix; change ci.module_selection.main and workflow.run_module_tests to consume the plan; add exact receipt fields. Add trusted result validation and merge gate; move aggregate and governance suite into selected package owners when new root policy is enabled. Update product report/reuse validators and static-check ownership. | Same-source node-ID comparison of old and new suite paths; no loss of test assertions, installed isolation or mandatory gate. Product-only/module-only/mixed requests pass. |
| C03 — Software workflow | Replace seven-job ci.yml graph with one read-only test job and conditional dispatch-next, retain required name; remove old module inputs and legacy combined publication steps on activated revisions. Implement §5.3: PR first hop via trusted MAIN workflow_run, explicit dispatcher notifications for non-PR and package handoff, exact test job and source validation before downstream work. | Actual software and package runs show only relevant jobs; failed/stale parent produces no follow-up. No product job for direct manual module-only execution. |
| C04 — Permanent delivery | Add publish-results.yml, archive.yml, publish-agent.yml with the exact contracts in §7. Update publisher origin and module evidence tree, archive/agent CLI and merge-policy archive request. Migrate Pages artifact attempt lookup. | Real-Git publisher/lease, exact origin/adoption, frozen/archive, agent failure/Pages and manual recovery tests pass. No publication from PR/partial result. |
| C05 — Activate and integrate | C05a: register the four MAIN workflow names and verify trusted dispatch and merge validation. C05b: install the read-only DEV package receiver described in §8.1 without activating the new product policy. C05c: reconcile #1141 against staged DEV and test the external-fork route against that receiver. C05d: integrate the verified complete DEV implementation in #1141 and replace the temporary receiver with the full package workflow. Coordinate #1133 and the archive barrier. | C05b preserves the old DEV product checks, required check and delivery routes. C05c requires live fork evidence before full activation. C05d requires current Ready evidence, live permanent delivery, exact DEV evidence and unchanged historical tags. MAIN product promotion remains separate. |

Bootstrap the four new filenames on MAIN with temporary dispatch-only stub files. Each stub declares the same inputs and workflow name as its implementation, starts with `# STUB`, uses job id `stub`, has `permissions: {}`, and only prints a registration notice. The existing MAIN CI, Pages, dispatcher and implementation remain unchanged in the bootstrap PR. During development dispatch the implementation ref, never a stub. At reviewed promotion replace each stub at the same path with the implementation; remove the marker and stub job. No permanent stub variants.

Use kebab-case workflow filenames and job ids, Title Case workflow names matching the filename, snake_case dispatch inputs and UPPER_SNAKE_CASE environment variables. New dispatchers use `dispatch-`, reusable workflows use `reusable-` and only workflow_call. Maintain one explicit allowlist of dispatchable filenames in the trusted dispatcher; never derive an unrestricted filename or command from a candidate plan. Locate remaining bootstrap files with `grep -l '^# STUB' .github/workflows/*`. Keep existing protected workflow/check identities and exact parent-attempt run names and artifact names during this migration; changing these interfaces requires coordinated consumer changes. For ordinary display names use `<Name> · <ref> · <sha7>` when the short SHA is available. The stub run name is `<Name> (stub) · ${{ github.ref_name }}`. Use function-based environments and preserve separate preview and production publishing authority. Do not change Pages environment settings for a registration PR.

Registration does not activate the new dispatcher or merge gate. Before full DEV policy activation, adapt the trusted routing to select an implementation ref for each operation and independently verify permissions and exact source identity. Never dispatch a write-authorized candidate workflow from an unreviewed PR. Dispatch permanent results on the exact accepted producer ref, and archive and agent on accepted DEV. The reviewed package receiver uses accepted DEV for a fork, with read-only test jobs. For internal PR handoffs apply the same reviewed-workflow requirement in §5.3. Check the target workflow is implemented and the source is current before dispatch. The existing stable Pages publisher stays on MAIN. Preserve old accepted routing until the new route is proven, and keep MAIN product/runtime config and S186 unchanged.


### 8.1 Stage the DEV package receiver before activation

The full activation must not depend on testing a receiver that is not yet installed on DEV. Split the rollout at the receiver boundary; this changes deployment order, not the software test plan or acceptance policy.

**C05b — receiver-only DEV integration.** In a separate PR from the current DEV revision, add `.github/workflows/module-tests.yml` at the registered name. Its temporary interface requires an exact `parent_run` (run ID and attempt). It has two read-only jobs: `module-select` and the existing owner matrix `module-tests`. It cannot dispatch further work. Do not copy the candidate Python verifier into legacy DEV or introduce a second verifier. In the first checkout, use the reviewed MAIN revision `cbbf48d7cbce87d3c062305ed4a52414604459f1`, which already contains the shared Common artifact helpers and trusted CI parent verifier. Run its existing `plan-context` entry point to authenticate the parent and obtain the exact tested source and digest. Only then check out that source, prepare its Common/CI source tooling and use its resolved selector and matrix runner. The receiver uses the existing module-plan and owner artifact names and receipt schema. No candidate code executes with write permission. The required parent input and pinned verifier are temporary migration controls, not new permanent interfaces.

Keep root `ci.yml`, the existing `.github/workflows/ci.yml`, legacy selection, product/runtime pins, existing merge policy, permanent publisher, agent and archive implementation unchanged. The old software completion signal still selects the old accepted follow-up path. Add a wiring test to the existing CI workflow test file to assert the two-job read-only receiver, exact trusted source checkout, exact candidate checkout, artifact identities and unchanged legacy job graph. Qualify and integrate this narrow PR through the existing owner merge procedure. Verify its permanent legacy evidence and unchanged active milestone/snapshot before continuing.

**C05c — external-fork acceptance.** After permanent C05b verification, reconcile the unmerged #1141 candidate against staged DEV: retain the reviewed full package workflow and its full workflow tests, incorporate the accepted CR 0457 rollout design, and preserve the current accepted DEV ancestry. Use that exact reconciled candidate in an actual external account's fork, with a Ready PR targeting the staged DEV. The trusted MAIN dispatcher selects DEV for this fork. Require an authenticated successful software plan, exact fork merge parents/tree, all mandatory installed package receipts and no dependent publication. Keep the existing direct read-only fork Pages route. The owner PR #1141 remains unmerged until this live acceptance is available. If no external fork/account is available, retain the legacy software policy and report the blocked test; a same-repository PR or mocked fork metadata is not a substitute.

**C05d — full DEV activation.** Integrate the reconciled and externally verified #1141 candidate. Its accepted changes replace the temporary receiver with the full §5.2 implementation (including the dispatch job and manual request path), replace the migration-only wiring assertion with the full workflow assertions, and activate the new root policy and independent delivery workflows together. Re-run Ready against the new exact base; do not adopt the pre-bootstrap Ready result. After owner-controlled integration, verify permanent evidence, agent/Pages and the archive barrier without changing the active step. Remove temporary bootstrap routing only after the accepted receivers are available and separately review any MAIN changes.

~~~mermaid
flowchart TD
    R["Reviewed MAIN verifier and workflow registration"] --> B["C05b: read-only receiver on DEV"]
    B --> L["Legacy DEV software policy stays active"]
    B --> F["C05c: reconcile candidate; external Ready PR and exact installed receipts"]
    F -->|Pass| Q["C05d: verify exact #1141 Ready evidence"]
    F -->|Unavailable or failed| L
    Q --> A["Owner merge: activate full DEV workflow"]
    A --> P["Verify permanent delivery"]
~~~

## 9. Required tests and evidence

Extend existing tests rather than introducing a second framework.

| Existing test file | Add or change these cases |
| --- | --- |
| modules/build/tests/test_selection.py | Product-only, module-only and mixed YAML; omitted/empty/all/auto modules; unknown and duplicate owners; invalid product pair; inherited request; Ready/permanent ignore build.yml; full backend path selection unchanged. |
| modules/ci/tests/test_module_selection.py (pure selection tests move to Common) | Exact list does not test dependencies, auto reverse closure, build.yml alone does not select Build, mandatory union, deterministic matrix, source/installed policy, reject stale source and parent plan mismatch. |
| modules/ci/tests/test_pr_followup.py | Software failure, no work, empty module set, mixed selected set, module completion, old/new route, missing/duplicate/stale plan, parent attempt/digest mismatch, duplicate dispatch, invalid permanent/PR origin. Test explicit handoff before producer workflow completion with all required test jobs successful; reject unfinished tests, extra jobs, failed uploads, mismatched source, unreviewed receiver and notifications from a stub. Completed-run merge rules unchanged. |
| modules/ci/tests/test_workflow.py | Assert ci.yml job set equals {qualify-read-only,dispatch-next}; module-tests.yml job set equals {module-select,module-tests,dispatch-next}; no delivery jobs in test YAML. Check needs, successful-only guards, no checkout in dispatch jobs, actions:write only there, fixed MAIN receiver and exact inputs. Check independent matrix and source/installed test commands, package isolation and failure propagation. |
| modules/build/tests/test_checks.py, test_test_layout.py, test_workflow.py | Modern product static omits general tooling_tests, legacy retains; active product API check retained; product static/type and CAD prerequisites; exact plan emitted and module-only avoids run(); unchanged required check name. |
| modules/build/tests/test_migration_audit.py, test_publish_evidence.py | Legacy/new report contracts; exact product plan and reuse; validated separate package receipt; adoption origin differs from delivery workflow; reject wrong source/run/attempt/tree/artifact, missing module result and stale refs; no rewrite of frozen evidence; new module evidence subtree atomic with product evidence. |
| modules/merge-policy/tests/test_merge.py and existing workflow tests | Ready success only when required installed owner results match exact parent; missing, failed, stale, source-mode and mismatched module result reject; legacy merge route; explicit archive dispatch; preserve adoption and merge authorization. |
| modules/pages/tests/test_claim_workflows.py, test_test_evidence.py | Stable ci.yml completion identity, attempt-specific artifact lookup, no model evidence for module-only, preview routing and independent DEV publication after agent failure. |
| Existing archive/verification tests | Automatic and explicit archive use exact accepted source/evidence; snapshot/tag immutability, current-policy recovery, agent exact DEV source and clean checkout. |

Live acceptance cases:

| Request | Expected jobs and side effects |
| --- | --- |
| Draft product-only build.yml | One software job; exact requested layers/files; zero package jobs and no implicit preview. |
| Draft module-only build.yml | Required PR plan validation only, then selected package matrix; direct manual workflow shows only selection and matrix; no CBPF or CAD. |
| Draft mixed explicit request | Product result first; exact requested owners, no independent expansion; optional preview as requested. |
| Automatic Draft / Markdown-only update | Existing cheap product default and affected package policy once; Markdown-only starts no supplementary tests. |
| Failed product / failed package | No dispatch-next request and no dependent delivery; failed required package prevents Ready merge/permanent publication. |
| Explicit handoff | Test jobs finish, dispatch-next submits the exact producer run/attempt and tested SHA to MAIN, downstream work starts without relying on another workflow_run event. Verify actual event, exact job/receipt identities, one request per parent, and no wait. |
| Ready PR | Full product checks or valid product reuse; exact installed mandatory/affected package union; protected check identity unchanged. |
| External fork Ready PR | Exact fork software plan; trusted read-only package receiver on DEV; required package result bound to the tested PR merge; no fork publication. |
| Ordinary permanent DEV | Product test job succeeds; explicit handoff starts package matrix; explicit handoff starts separate publish-results with current evidence; agent/Pages independent. |
| New accepted DEV step | Same exact source/tree/archive/tag and frozen evidence requirements; archive finishes before dependent agent delivery; no duplicate archive. |
| MAIN integration and docs-only permanent | Correct existing stable Pages/history/Extended routes; no DEV agent; docs-only delivery creates no fake test result. |
| Manual archive and invalid origin | Exact source/evidence recovery works; stale or forged publication request rejected. |

Compare CR 0456's actual elapsed and queue times against the new product and package runs; preserve the 120-second full PR objective without deleting required tests. Report individual product response time separately from the time until all mandatory software results are available. Record measured results and actual commits in PR #1141, not in this Change Request.

## 10. Scope boundaries

CR 0456 remains unchanged. No modeling/API change, new CAD test scope, new milestone, new scheduler or service. The new explicit module selection, installed acceptance policy, merge gate for required package results, evidence layout and removal of the aggregate tooling prerequisite before CAD are deliberate design changes subject to review. Exact case-by-case equivalence, default-branch activation and live external-fork verification are acceptance tests of this design. Record execution evidence in the PR review rather than here.
