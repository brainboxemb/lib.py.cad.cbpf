# Change 0109 — T01 opt-in test collection inventory

Status: implementation slice under maintainer-approved incremental program #374 (2026-12-04). Baseline dev `8784f0732bd67bbdb45194e10aba75b0543337ee` (S85 modeling accepted; documentation-only follow-up). No modeling step, public API, IR, runtime, qualification selection or existing test changes.

## Design impact

REQ-004/023/024: reuse pytest's actual collection mechanism rather than infer executable nodes from AST. Existing test_layout review inventory remains the source of owner/scope and source function contracts. Existing model-selection and JUnit reports remain the sources of native qualification and results. The diagnostic inventory is not qualification or semantic test coverage. T02 architecture/metadata decisions remain separate.

## Ordered implementation

1. Add an explicitly loaded pytest plugin in forge_dev_tools, with one optional --inventory-output argument that requires --collect-only. Record final selected node IDs and pytest fixture closure (including autouse and parameter pseudo-fixtures), parameter names, module source paths and static imports. Mark cross-test import candidates, not verified dependencies. Include Git revision and dirty state if available. No output after unsuccessful collection; do not overwrite existing evidence.
2. Test the plugin with a tiny real pytest subprocess fixture: exact parametrized node IDs, no test execution or fixture startup, filtered collection, misuse, stale report refusal, failure and Git provenance. Run cheap lint/format/types/tooling checks on draft PR. No new dependency and no change to default CI path.
3. Use the plugin for actual source/native collection when a full installed checkout is available, one scope per invocation. Compare selected native IDs to existing model-selection.json and review differences; compare observed source JUnit counts only for exact same source/selection. Record fixture/import findings in #374. Do not equate imported names with behavior verification or absence with no test.
4. Independently qualify the candidate; incorporate the code/docs into a compatible new modeling step before its final acceptance, not into frozen S85. Do not merge this software-changing PR directly onto dev while an accepted tag has the same step number. Coordinate change number 0109 with modeling; branch-local build request must not be copied over the modeling branch's build request.

## Example diagnostic invocation

From the repository root with Forge and its tooling installed, run a fresh output path per layer:

~~~bash
python -m pip install . ./tools
mkdir -p build/inventory
export FORGE_STEP="$PWD"
export FORGE_EVIDENCE="$PWD/build/inventory"
python -m pytest -p forge_dev_tools.test_collection --collect-only \
  --rootdir=. --inventory-output=build/inventory/unit.json tests/unit
python -m pytest -p forge_dev_tools.test_collection --collect-only \
  --rootdir=. --inventory-output=build/inventory/native.json \
  tests/native_legacy tests/integration/backend/solidcraft \
  tests/integration/forge tests/integration/extended tests/integration/retired
~~~

These commands do not execute fixtures; pytest collection still imports modules. Use the existing runner environment where tests require additional variables. Do not combine source and native suites or tooling in one invocation when their environments or node names differ. Do not set exploratory selection variables unless a selected collection is intended. Report kind is selected_collection, not all tests; pytest args show the requested selection. A dirty checkout is not exact-commit evidence. For static module imports, dynamically imported modules and indirect helper calls are not resolved. A fixture closure name does not assert the fixture setup ran. Parametrization names can also occur in closure.

## Acceptance

- Exact node IDs and parameter IDs retained; no test/fixture setup executes.
- No silent success for failed collection or stale output. No automatic selection or execution changes.
- Existing tests, source review, qualification and runtime contracts unchanged.
- Actual repository collection and comparisons still require a suitable installed checkout; synthetic pilot alone does not establish full repository fixture baseline.
