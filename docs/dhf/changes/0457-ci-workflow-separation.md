# Change Request 0457 — One build and test plan, independent workflow responsibilities

**Status:** Proposed design  
**Issue:** [#1140](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1140)  
**Previous change:** [CR 0456](0456-draft-qualification-performance.md) (unchanged)  
**DEV design baseline:** `44d1f9093d6591bb5ed4a2baac517a849f0960ec`  
**Category:** Development infrastructure. No product API, CAD behavior or milestone change.

## 1. Objective

A developer must be able to specify exactly what to build and test in the branch-owned build.yml. The root ci.yml defines mandatory acceptance. Both use the same build and test selection. GitHub Actions executes that selection; it must not independently invent additional work.

Separate software testing from publication, archiving and website delivery. A software run must not wait for publication. A module-only test run must not contain unrelated product, archive or publication jobs. Keep the existing independent environments and parallel module matrix where useful, without running the same test suite twice merely because it has two entry points.

## 2. Current implementation and defects

| Owner / code | Current behavior | Defect |
| --- | --- | --- |
| Root build.yml and ci.yml | Select milestone, product test layers and supported focused backend test paths. | Cannot explicitly select infrastructure module suites. |
| modules/build/src/forge_dev_tools/selection.py: select() | Resolves branch-local, automatic Draft, Ready and permanent product requests. | Does not resolve module test scope. |
| modules/ci/src/forge_dev_ci/module_selection.py: main(), select_modules(), execution_matrix() | Independently selects module owners from PR diff and dependency metadata or a manual dispatch input. | An explicit build request does not control this additional test work. A build.yml change also forces installed mode. |
| modules/build/src/forge_dev_tools/runner.py: aggregate_tooling; qualification_plan.py: tooling_tests | The static layer can run the aggregate suites of common, verification, documentation and build, excluding the separately handled API-contract file. | These same owner test directories can subsequently be selected by the independent matrix. |
| modules/ci/src/forge_dev_ci/pr_followup.py: dispatch() | After successful eligible DEV PR software execution, dispatches ci.yml with module=all and parent_run. | The follow-up independently selects tests and displays skipped unrelated jobs. |
| .github/workflows/ci.yml | Combines product checks, module matrix, permanent evidence publication, archive, agent and Pages requests. | Multiple responsibilities and unnecessary wait dependencies. |

The overlap is confirmed at test-directory level. The exact collected test identities, source and installed environments, API checks and merge-governance checks must be compared before deleting redundant execution. A genuine installed-package isolation check is not automatically equivalent to a source test.

The eight independently owned Python packages are common, build, verification, documentation, archive, pages, ci and merge-policy. They are software, just like the CBPF package; they are not CAD model tests or publication operations.

## 3. Target design

~~~mermaid
flowchart TD
    B["build.yml — explicit development request"] --> S
    C["ci.yml — mandatory acceptance policy"] --> S
    D["Exact source, event, diff and package dependencies"] --> S
    S["Existing build selector — one resolved test plan"] --> P["Selected product checks"]
    S --> M["Selected Python package checks"]
    M --> T["Independent parallel module runners"]
    P --> R["Software result"]
    T --> R
    R -. "Successful applicable permanent acceptance" .-> E["Independent evidence publication"]
    R -. "Successful applicable PR" .-> W["Independent Pages preview"]
    E -.-> A["Archive if required"]
    E -.-> G["Agent and Pages delivery"]
    A -. "If required, archive complete" .-> G
~~~

The software result represents all required software checks in the resolved plan, not just the first successful runner. Individual runners report their own outcomes immediately. The product run does not wait for separate module execution or publication. Acceptance uses the exact outcomes of the required software work; it must not interpret a green product check as completion of a plan with outstanding required module checks.

For a combined request, retain software-first feedback: run the selected product checks first, then the selected module matrix if the product checks succeed. A module-only request starts the matrix directly; do not create an empty product run just to trigger it. A product-only request does not start module tests. Ready and permanent acceptance retain all mandatory software and package checks, regardless of a temporary branch's narrower request.

### 3.1 Configuration contract

Extend the existing root configuration, not a second request file or new test scheduler. Proposed development requests (the branch value must match the issue branch):

~~~yaml
schema: 1
branch: issue/1140-ci-workflow-separation
steps: [step0185]
layers: [unit, integration]
modules: []
~~~

~~~yaml
schema: 1
branch: issue/1140-ci-workflow-separation
modules: [ci, build]
~~~

~~~yaml
schema: 1
branch: issue/1140-ci-workflow-separation
steps: [step0185]
layers: [static, unit]
modules: [documentation, verification]
~~~

| Input | Meaning |
| --- | --- |
| steps + layers | Existing product scope, ordering and supported library_tests selection. Both are required when product work is requested; both can be omitted for a module-only request. |
| modules: [] | No infrastructure module suites requested. |
| modules: [name, ...] | Test exactly the listed owners in their isolated environments; install dependencies without automatically testing their suites. |
| modules: all | Test all registered infrastructure owners. |
| modules: auto | Resolve affected owners and reverse dependencies from the exact diff, using the existing ownership helper. |

For a valid explicit build.yml request with product work and no modules key, do not add unrequested module suites. For ordinary Draft feedback without an explicit request, apply the existing automatic product scope and affected-owner policy. Root ci.yml declares the mandatory product layers and module policy for Ready and permanent acceptance; preserve at least the current mandatory coverage. Explicit development selection cannot waive these gates. Reject unknown names, invalid combinations and empty requests rather than silently broadening scope.

Package execution mode is an independent policy: ordinary focused development can use source mode; installed-package verification remains required where the acceptance contract calls for it. Changing build.yml alone is not a reason to run unrelated suites or force a different mode.

### 3.2 One selection and one owner per test

Extend the existing build selector and its RunSelection contract. Reuse module_selection.py ownership, dependency closure and matrix construction as helpers; do not maintain a second top-level selection policy. The resolved plan records exact source/tree, requested product scope, selected module owners, execution mode, and mandatory checks. Every execution consumes that plan or an independently validated binding to it, not a fresh unrelated interpretation of the diff. The trusted route validates mandatory scope and exact revision before accepting results.

Move general infrastructure owner suite execution out of the product static layer after the exact inventory and acceptance audit. Keep CBPF lint, typing, architecture and genuine product API/composition contract checks where their dependencies require them. Retain the distinct installed-package isolation checks. Where source and installed executions prove different requirements, identify the purpose and keep only the necessary checks; otherwise remove the duplicate route. No test assertion or required acceptance coverage is removed to improve timing.

### 3.3 Workflow responsibilities

| Workflow | Responsibility |
| --- | --- |
| .github/workflows/ci.yml | Product software execution and existing required PR check identity. No archive, agent, website or permanent publication work. |
| .github/workflows/module-tests.yml | Execute only the module work selected by the common plan, using the existing independent matrix. A direct module-only request and a combined request use the same execution code. |
| Existing trusted completion listener | Start selected follow-up work without polling; verify exact parent and plan, enforce required outcomes before publication. No separate selection or second scheduler. |
| publish-results.yml | Publish verified permanent evidence using the existing publisher. |
| archive.yml | Create the required immutable accepted snapshot; same validated implementation for manual recovery. |
| publish-agent.yml | Generate and publish the existing agent reading surface after the required evidence/archive boundary. |
| Existing pages.yml, extended-models.yml, history.yml | Keep their own independent work and existing input contracts. |

These are proposed filenames, not additional implementations of the underlying operations. Reuse existing dedicated equivalents if present. Preserve the required PR check identity Step qualification / qualify-read-only and its protected acceptance semantics. Review and migrate all merge-policy and reuse consumers before changing their contract. No global collection job waits for publication or other delivery runs.

A product-only or module-only request must show only its applicable software jobs. A mixed request can have separate execution runs but has one authoritative test plan. The exact interface for routing a module-only request from the normal developer entry point must be demonstrated in C01; do not introduce a second developer configuration to make routing easier.

### 3.4 Publication and trust

~~~mermaid
flowchart TD
    S["Exact accepted software results"] -.-> P["publish-results.yml"]
    P -. "DEV archive required" .-> A["archive.yml"]
    P -. "DEV no archive required" .-> G["publish-agent.yml"]
    A -.-> G
    G -. "Completion; existing failure policy" .-> W["pages.yml — DEV"]
    P -.-> X["Applicable Extended / MAIN Pages / history"]
~~~

Arrows between workflows represent events or dispatch requests, not a waiting job. The software execution retains the evidence needed by the existing publisher in a run-scoped artifact. Validate exact source/tree, run ID and attempt, plan and scope, and evidence identity before publication. Do not rely on machine-local files or a moving branch in downstream jobs. A failed, stale, incomplete or untrusted result cannot publish or grant write authority. Preserve the existing durable evidence format, exact reuse checks, archive concurrency and immutable snapshot barrier, Pages lane isolation and agent/Pages failure policy. Publication failure remains independently visible and blocks dependent acceptance where required.

## 4. Ordered work and affected files

| Step | Work and intended owners |
| --- | --- |
| C01 — Establish current contract | Inventory exact test identities and overlaps (including API checks and merge governance), required checks, artifact contents, caller references and manual routes. Verify current DEV/MAIN trust and package dependencies. Establish the migration and module-only routing contract before changing code. |
| C02 — Unify test selection | Extend root build.yml/ci.yml schema and modules/build/src/forge_dev_tools/selection.py; reuse modules/ci/src/forge_dev_ci/module_selection.py helpers. Update runner.py and qualification_plan.py to consume the plan and retire redundant suite execution after equivalent coverage is established. Preserve legacy historical configuration and mandatory acceptance. |
| C03 — Separate execution | Extract module matrix to module-tests.yml; update .github/workflows/ci.yml, pr-follow-up.yml and modules/ci/src/forge_dev_ci/{pr_followup,workflow}.py. Route only the resolved work. Verify source/installed modes, fail-fast behavior and exact acceptance. |
| C04 — Separate permanent delivery | Extract existing evidence publication, archive and agent work to dedicated workflows. Adapt existing build and archive helpers only for validated cross-run transport. Preserve existing Pages, Extended, history and recovery contracts. |
| C05 — Trusted migration and verification | Inventory/migrate all merge-policy, Pages and required-check consumers. Default-branch activation requires a bounded MAIN PR with explicit maintainer approval; keep old routes functional until new routes are available. Prevent duplicate dispatch and preserve in-flight compatibility. Coordinate with S186 #1133; no product promotion or active-step change. |

Update existing selection, runner, CI workflow, module selection, follow-up, evidence and Pages contract tests for the changed ownership. Update development.md and development-policy.md with the accepted design. Record implementation evidence, run timings and failures in the PR rather than in this request. No new service, scheduler, duplicate selector, product code or external repository change.

## 5. Acceptance

| Case | Expected behavior |
| --- | --- |
| Explicit product-only request | Exactly the requested product scope; no independent module suite or unrelated workflow. |
| Explicit module-only request | Only the named owner suites; dependencies available but not automatically tested; no product or CAD work. |
| Combined request | One plan, selected product checks followed by selected parallel owner suites; no additional suites independently inferred. |
| Automatic Draft | Existing affected-owner and product policy applies once; unrelated product or module tests are not added. |
| Unknown/empty request | Clear validation failure, no broad fallback. |
| Failed selected product tests | Product result fails; no later module dispatch or delivery for that plan. |
| Failed required module tests | Software acceptance remains incomplete/failed; no permanent publication based on partial success. |
| Ready and permanent | Existing mandatory coverage, installed-package requirements, exact reuse and protected check identity preserved; temporary configuration cannot bypass them. |
| Duplicate execution | Inventory comparison proves redundant source-suite execution removed; genuinely distinct checks remain documented and tested. |
| Manual module/software/archive | Same selection and execution contracts as automated routes; no competing test selector. |
| Workflow graph | Only relevant work visible for a focused request; no software job contains publication or archive work; module graph contains selection/execution only. |
| Evidence and trust | Reject stale/failed/mismatched/unauthorized input; exact artifacts and mandatory results bound to source and attempt; safe retry and deduplication. |
| Permanent delivery | Software result finishes independently of publication; required archive and downstream ordering retained. Exact snapshot and durable output verified. |
| Performance | Compare elapsed, queue, runner time and exact collected test inventory with CR 0456; retain the 120-second full PR objective without deleting required tests. |

Complete only after live focused, automatic Draft, Ready, manual and permanent cases demonstrate the contracts. CR 0456 and all frozen snapshots remain unchanged.
