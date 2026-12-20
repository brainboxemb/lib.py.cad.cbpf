# Change Request 0457 — Separate CI workflow responsibilities

**Status:** Proposed for design review  
**Issue:** [#1140](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1140)  
**Previous change:** [CR 0456](0456-draft-qualification-performance.md) (unchanged)  
**DEV design baseline:** `44d1f9093d6591bb5ed4a2baac517a849f0960ec`  
**Category:** Development infrastructure; no product API, CAD behavior or milestone change.

## 1. Problem and objective

CR 0456 separated the execution of PR software tests from supplementary module tests. However, the follow-up dispatch starts ci.yml again. That file also defines software verification, permanent evidence publication, archive, agent publication and Pages requests. GitHub displays all those jobs, even when skipped. On permanent DEV runs the publication and archive chain also remains a dependency of the software run.

Separate responsibilities by workflow file as well as by Actions run. A software run must finish with its own result, without waiting for module tests or publication. A module-test run must show only selection and the selected parallel module jobs. Failure of software verification must not start its follow-up work. Existing required acceptance checks, evidence and publication guarantees must remain intact.

## 2. Current design

~~~mermaid
flowchart TD
    PR[PR event] --> CI
    DONE[Successful PR completion listener] --> CI
    PUSH[Permanent integration] --> CI
    subgraph CI["ci.yml — conditional routes"]
        Q[qualify-read-only]
        M[module-select] --> T[module-tests]
        P[qualify-and-publish] --> A[archive-accepted]
        A --> G[publish-agent]
        G --> W[request-dev-pages]
    end
~~~

The PR listener on MAIN invokes ci.yml with parent_run and module=all. The module selector resolves the exact tested source and the matrix runs existing owner tests. The permanent job runs software checks, publishes durable evidence and requests additional work. Archive and agent publication consume job outputs through needs. DEV Pages is requested after agent publication settles.

The current owners are the build runner and qualify composite action for software verification, CI module for dispatch and module selection, build publication code for evidence, archive module for snapshots, verification module for agent output and Pages module for site delivery. The defect is in workflow orchestration, not those underlying implementations.

## 3. Proposed design

~~~mermaid
flowchart TD
    E[PR / permanent integration / manual software request] --> S
    subgraph CI["ci.yml — software verification"]
        S[Select and run software checks] --> R[Record exact result and evidence artifact]
    end
    R -. Successful completion .-> L[Trusted completion trigger on MAIN]
    L -. Eligible PR .-> M
    L -. Eligible PR with website changes .-> W
    L -. Trusted permanent result .-> P
    subgraph MOD["module-tests.yml"]
        M[Select affected owners] --> T[Parallel owner tests]
    end
    subgraph PUB["publish-results.yml"]
        P[Validate permanent result and publish evidence] --> A[Request archive if required]
        P --> X[Request applicable Extended / stable publication]
    end
    subgraph ARC["archive.yml"]
        B[Validate source and evidence] --> C[Archive accepted snapshot]
    end
    A -. Dispatch .-> B
    P -. Evidence ready; no archive required .-> G
    C -. Archive complete .-> G
    subgraph AG["publish-agent.yml"]
        G[Publish agent reading surface]
    end
    G -. Completion, including permitted failure route .-> D[DEV Pages request]
    subgraph PAGE["Existing pages.yml"]
        W[Candidate preview]
        D --> Z[DEV Pages publication]
    end
~~~

Arrows between workflow boundaries represent independent events or dispatch requests, not jobs that wait for another run. Preserve existing ordering where an operation consumes another operation's output. No global collection job waits for all downstream runs. A trusted publication failure remains visible and blocks dependent acceptance where required; a successful software run alone does not mean permanent delivery or milestone acceptance is complete.

### 3.1 Workflow contracts

| Workflow | Inputs and work | Output / trigger |
| --- | --- | --- |
| ci.yml | PR, permanent integration or manual software request; existing selected checks and reuse rules | Exact tested revision, run/attempt, software result and retained evidence artifact; no publication jobs |
| pr-follow-up.yml | Trusted completion event; verify source, run and attempt, result and eligibility | Dispatch applicable separate workflows without polling; extend existing listener rather than duplicating selection |
| module-tests.yml | Verified PR parent run or explicit manual owner selection | Separate parallel matrix and individual results; Draft source mode, Ready/manual installed mode preserved |
| publish-results.yml | Successful trusted permanent software result; exact evidence artifact and source identity | Publish durable evidence using existing publisher; request archive, agent, history, Extended and Pages as applicable |
| archive.yml | Exact accepted DEV source/evidence or manual archive recovery | Immutable snapshot and tags; history request and completion signal |
| publish-agent.yml | Exact published DEV evidence/source and required archive outcome | Existing agent publication; trigger applicable DEV Pages request |
| pages.yml, extended-models.yml, history.yml | Existing lane-specific trusted inputs | Existing independent results and output contracts |

Proposed filenames identify responsibility; reuse an existing dedicated equivalent if one is found during caller inventory. Keep the required PR workflow/check identity `Step qualification / qualify-read-only`. Software verification may retain distinct read-only and permanent software jobs if needed to preserve trust and acceptance; neither may contain publication steps.

### 3.2 Source and evidence handoff

The software workflow retains its existing verification and adoption logic. Before its runner exits, retain the exact evidence needed by the existing publisher as a run-scoped artifact, with source/tree, run ID and attempt, tested scope and result identity. Do not rely on runner-local files in another workflow. The trusted publication receiver resolves and validates the originating run, artifact and branch through GitHub metadata and the existing evidence validation. It must reject missing, stale, failed, mismatched or untrusted inputs; do not check out a moving branch as a substitute for the verified source. Preserve existing durable evidence format and reuse validation; adapt transport only where required.

PR follow-ups remain read-only and must never grant publication authority. The trusted listener and write-authorized receivers must run trusted workflow code; a candidate artifact or caller-supplied input cannot grant that authority. Preserve the existing DEV archive concurrency and immutable snapshot barrier, MAIN history rules, Pages lane isolation, and agent/Pages failure semantics. Manual archive recovery must use the same validated archive implementation as automatic acceptance.

### 3.3 Migration and affected code

| Owner / path | Intended modification |
| --- | --- |
| .github/workflows/ci.yml | Remove module and publication jobs and unrelated manual inputs; retain software checks, required check and artifact handoff. |
| .github/workflows/module-tests.yml | Move the existing selection/matrix jobs and manual module dispatch; no copied test implementation. |
| .github/workflows/publish-results.yml, archive.yml, publish-agent.yml | Move existing write operations into dedicated trusted workflows; replace needs outputs with validated explicit run/source/evidence references. |
| .github/workflows/pr-follow-up.yml | Route successful eligible software completions to the appropriate receivers; prevent recursive and duplicate dispatch. |
| modules/ci/src/forge_dev_ci/pr_followup.py | Change module dispatch target; preserve exact PR context and freshness validation. |
| modules/ci/src/forge_dev_ci/workflow.py | Reuse non-waiting dispatch helper; use explicit new workflow contracts. |
| Existing build evidence and archive workflow helpers | Adapt cross-run evidence retrieval and existing identity checks, without a second publisher or archiver. |
| Existing merge-policy, Pages and workflow callers | Inventory references to ci.yml, old job names, dispatch inputs, run IDs and evidence before editing; migrate callers together. Preserve required check and exact reuse gates. |
| modules/ci/tests/test_workflow.py, test_pr_followup.py; modules/build/tests/test_workflow.py; modules/pages/tests/test_claim_workflows.py | Replace old graph assertions with responsibility, routing, trust and compatibility tests; retain existing test assertions unrelated to the graph. |
| docs/dhf/architecture/development.md and development-policy.md | Describe the accepted workflow ownership, run types and independent acceptance evidence. |

Review the exact caller inventory and artifact contract before implementation. Any additional file changes must have a concrete reason in the PR design review. No new service, scheduler, selector, duplicate test runner or external repository change.

## 4. Ordered implementation plan

1. **C01 — Inventory and contract review.** Pin DEV and MAIN; enumerate all workflow callers, required checks, artifact contents, reuse consumers, manual recovery and publication dependencies. Confirm the graph, file ownership, evidence transport and rollout plan before code changes.
2. **C02 — Module workflow.** Extract the existing matrix and manual entry point; update the trusted listener and selector consumers. Prove that the new workflow shows no software, archive or publication jobs and retains exact source and mode selection.
3. **C03 — Permanent workflow split.** Separate evidence publication from software execution. Extract archive and agent work; replace job-output dependencies with explicit validated references and non-waiting requests. Keep existing downstream ordering and failure semantics.
4. **C04 — Trusted activation and migration.** GitHub completion listeners are default-branch controlled. Prepare a bounded MAIN activation PR when necessary, with explicit maintainer approval before activation. Keep old routing operational until receivers are available; avoid duplicate dispatch and preserve compatibility for already-running old revisions. No product promotion. Remove legacy routes only after the new routes work.
5. **C05 — Verify and integrate.** Run focused workflow and evidence tests, then live Draft, Ready, manual and permanent integration cases. Coordinate with S186 #1133 so no accepted snapshot or permanent publication races. Integrate through the existing DEV merge policy and verify permanent outputs; update current architecture documentation. Record execution history, timings and links in the PR, not this Change Request.

## 5. Acceptance criteria

| Case | Required evidence |
| --- | --- |
| Failed Draft software | Software run fails and ends; no module or Pages preview dispatch. |
| Successful eligible Draft | Software result ends independently; module selection and parallel matrix in a distinct workflow, without unrelated skipped jobs; source mode preserved. |
| Ready PR | Required check identity and full acceptance/reuse behavior unchanged; applicable module suites use installed mode and exact tested revision. |
| Other supported PR routes | Same software-first ordering and required checks; any exceptional route must be explicitly tested and documented. |
| Manual module request | Only module selection and matrix jobs; existing single/all owner options. |
| Manual software request | Only software jobs, requested layers and scope preserved. |
| Permanent DEV / MAIN software failure | No publication based on failed verification. |
| Permanent DEV / MAIN success | Software run ends without waiting; exact evidence is published by a separate trusted run; applicable downstream work starts independently. |
| New accepted DEV milestone | Exact immutable snapshot/tree/tag and publication rules preserved; no duplicate archive. |
| Manual archive recovery | Exact source/evidence checks retained, same implementation as automatic route. |
| Invalid/stale/duplicate parent or artifact | Rejected or safely deduplicated; no unauthorized publication or replacement of newer output. |
| Downstream failure | Independent failure visible; dependent acceptance and permitted Pages behavior preserved; retry uses the exact original inputs. |
| Workflow graph | Automated contract tests assert that ci.yml contains only software work and module-tests.yml contains only module selection/tests. No downstream wait or unrelated skipped jobs. |
| Performance | Compare actual software run elapsed, runner time, follow-up elapsed and queue time against CR 0456 evidence; preserve the existing 120-second full PR objective without removing tests. |

The CR is complete only after live evidence demonstrates the new boundaries and unchanged acceptance semantics. No changes to CR 0456, existing CAD behavior, product API, active step, frozen history or production Forge.
