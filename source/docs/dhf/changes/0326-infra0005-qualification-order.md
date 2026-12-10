# Change 0326 — I005: qualification execution order (#696)

Status: proposed design for maintainer review, 2026-12-08. Refs #374 (T09/T10), #622, #623, I002 and I004. Infrastructure integration on DEV; no modeling step advancement.

## Problem and actual baseline

S128 qualification run [48118749750](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48118749750) executed 540 native tests successfully (117.2 s native wall time) before the final documentation test failed on a missing ConstructionPlane in the expected API geometry-type inventory. This is a source contract assertion; it does not require native results.

Current ci.yml configures the default step and layers. A valid branch-owned build.yml selects draft/focused layers; an inherited request on another branch is inactive. Ready acceptance and permanent qualification select ci.yml. selection.py currently validates layer membership, but runner.py _checks constructs the actual ordered list using fixed Python blocks. checks.py CheckRunner executes that list, validates prerequisite order, and can overlap one independent background check. runtime_health depends on the selected cheap checks. Final api_generate/api_validate follow native execution, with api_preflight earlier. The runner already supports an optional tests/integration/test_docs_contract.py, but that file is absent on DEV. tests/integration/test_docs.py currently mixes source-only expectations and evidence-dependent assertions.

## Proposed configuration contract

Use the existing layer lists as the declared priority of independent work. Do not introduce a second order key, new YAML file, layer, scheduler, or workflow. Suggested default for the current root (step name illustrative; do not advance active_step):

```yaml
schema: 1
run_strategy: continue-on-error
active_step: step0128
steps:
  step0128: [static, unit, docs, integration, backend]
```

A branch-specific exploratory request can select and prioritize its own subset:

```yaml
schema: 1
branch: issue/696-infra0005-qualification-order
steps: [step0128]
layers: [unit, static, docs]
run_strategy: fail-fast
```

The list controls priority, not an unrestricted serial command script. Setup runs as required by its consumers; selected mandatory source prerequisites must finish successfully before native runtime preparation. The docs layer has a source part at its configured position and an observed-evidence part after the selected evidence producers. Independent checks may overlap under the existing policy; the order does not promise a wall-clock completion order.

For example, static/unit can exchange priority without changing qualification scope. A list placing backend before selected source prerequisites is invalid for the active-root execution plan: reject it with a clear configuration error rather than silently weaken the gate or silently rearrange the requested order. A backend-only focused request remains valid under existing selection rules; it is not complete qualification. Existing lists [static, unit, integration, docs, backend] remain valid. No change to branch ownership, default draft subset, Ready/permanent acceptance scope, or failure-strategy semantics. No broad claim of compatibility for untested historical readers; preserve old snapshots and check legacy execution paths before changing their behavior.

## Check ownership and dependencies

| Phase | Existing owner and checks | Dependency |
| --- | --- | --- |
| Setup | Existing dev/clean environments and installs | Before their consumers; independent preparation can overlap |
| static | lint, format, types, architecture, tooling, active API contract, composition/test contracts | As currently required by the check |
| unit | Existing unit tests | Installed package (or existing fast source path) |
| docs: source | api_preflight, api_contract | Generated source contract; no native output |
| integration | Existing source integration and API examples | Required installed environments |
| backend | runtime_health, backend and composition evidence | All selected required cheap prerequisites passed; runtime available |
| docs: final evidence | api_generate and api_validate | After selected producers finish; actual observed evidence only |

The first five selected source/work priorities are controlled by configuration as applicable. Final documentation is a fixed post-producer phase, not a second configurable layer. Preserve existing diagnostic output behavior on failure: a failed prerequisite prevents native startup; a diagnostic final report may describe failed or incomplete evidence, never turn a failed qualification green. Preserve both continue-on-error and fail-fast behavior including already dispatched work.

## Source and observed assertions

Move existing source-derived operation IDs, signatures, geometry type inventory (including ConstructionPlane), enum values, public symbol inventory and other demonstrably source-only assertions into the existing source-contract entry point. Keep runtime-observed support status, actual generated artifact existence/link checks and native trace/evidence assertions at the final validation. Classify each assertion in the existing mixed test before moving it; some fields in generated JSON are evidence-dependent. Do not copy the same assertion into both phases or loosen expected values. Source preflight output is not evidence that a native operation ran. Final regeneration remains necessary to include observations.

## Implementation and review sequence

1. Confirm current DEV revision and coordinate with the modeling track (#694) and the existing I004 Pages correction (#691). Inventory current check plan, dependencies, exact assertions and reuse validators. No overlapping merge during milestone acceptance.
2. Refactor the existing check construction to build the ordered plan from the selected layers and fixed prerequisite/setup/final phases. Keep CheckRunner; no generalized scheduling engine. Validate invalid order before dispatch. Preserve check names/outputs where feasible. Make resolved order and prerequisites visible in the existing check_plan and job summary, and explain ci.yml versus build.yml in development.md.
3. Split existing mixed documentation assertions into the existing preflight contract path and final evidence path. Preserve expected values and account for every moved assertion. Use source-only focused feedback first.
4. Add independent plan/selection tests for two valid layer orders, an invalid backend-before-source order, branch ownership and focused subset, full Ready scope, source failure blocking runtime under both strategies, and final evidence handling. Verify actual check dispatch order (allow permitted overlap), not merely a list printed in a report.
5. Audit exact qualification identity, Ready reuse and permanent adoption against the resolved check plan. If order or check inventory changes, stale evidence must not satisfy the new plan. Check historical compatibility and preserve all accepted snapshots.
6. Demonstrate a controlled source inventory mismatch against the real candidate: failed preflight with zero native runtime initialization/test executions. Restore the correct expectation and qualify the exact head/base normally. Measure source failure time and green full qualification; distinguish avoided native work from normal green-build speed. Merge via existing owner policy, verify permanent evidence and independent affected consumers, then write and integrate the retrospective and close the issue. No direct API merge.

## Acceptance

| ID | Criterion | Verification |
| --- | --- | --- |
| Q01 | ci.yml defines default priority; applicable build.yml selects/prioritizes exploratory scope only | Selection and execution-plan tests using both files |
| Q02 | Swapping independent layers changes actual dispatch priority; required dependencies remain intact | Recorded command start order with independent fixtures |
| Q03 | Invalid selected order rejected before commands; valid existing and backend-only focused requests retain behavior | Negative and compatibility tests |
| Q04 | Source API inventory/signature checks execute before native initialization; source mismatch blocks native under both strategies | Deliberate S128-like mismatch, zero runtime starts and zero native executions |
| Q05 | All existing source and observed expectations retained exactly once at the appropriate phase; native/final evidence still required for full acceptance | Assertion inventory, regression comparison and full qualification |
| Q06 | No new config file, layer, workflow or scheduler; existing overlap and failure semantics retained | Diff review and existing runner regressions |
| Q07 | Changed plan cannot reuse stale evidence; exact valid reuse remains supported | Reuse/adoption regression tests and qualified evidence identity audit |
| Q08 | Existing snapshots and historical evidence unchanged; no functional milestone or MAIN promotion | Git identity comparison and permanent DEV qualification |
| Q09 | Actual controlled failure and green run timings, limitations and closeout documented | DHF retrospective after acceptance, merged and issue closed |

## Design impact and limits

A configuration-order semantic change affects REQ-004/022/023/024 qualification and reproducibility and REQ-005/018/020/021/025 documentation correctness. Existing public CAD API, runtime policy, qualification inventory, merge governance, Extended and Pages ownership remain unchanged. Current source evidence is not historical evidence. Arbitrary command-level scheduling and additional configuration syntax are out of scope. The proposed priority semantics and rejection behavior require review before implementation. This document does not authorize or report code changes, qualification, or performance savings.
