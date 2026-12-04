# Traceability design options (T02)

Status: proposal for review, not implementation approval. Tracking #374. See [parallel program](test-infrastructure-program.md).

## Reuse first

Keep existing requirement IDs in docs/requirements.md; operation IDs and executable examples in api/modeling; public symbol bindings in api-bindings.yml (Griffe resolves actual definitions); composition.yml for combination proofs; qualification.yml and model-selection.json for native scopes; review-inventory.json for ownership; JUnit/manifest for observed execution. Do not copy all of these into a manually maintained second registry.

Sphinx-Needs supports typed engineering objects and bidirectional typed links, filtering and import/export of needs.json. Sphinx-Test-Reports can transform JUnit XML into needs. These are useful established reporting technologies, but Forge's existing YAML/API/Pages pipeline remains the source of truth. Prefer an optional exporter/isolated documentation pilot, not a wholesale Sphinx migration or a new dependency in ordinary qualification. Test whether the imported IDs, typed links, stable parameterized test identities and versioned results can be retained without manual duplication. The documentation pilot is not required for modeling or T01/T04.

References consulted 2026-12-04:
- https://sphinx-needs.readthedocs.io/en/latest/
- https://sphinx-needs.readthedocs.io/en/stable/directives/needimport.html
- https://sphinx-test-reports.readthedocs.io/en/stable/cli.html
- https://pytest-cov.readthedocs.io/en/stable/config.html
- https://coverage.readthedocs.io/en/stable/contexts.html

## Proposed relation semantics

| Entity | Source | Link |
| --- | --- | --- |
| Requirement | existing REQ ID | refined by behavior/API |
| Public operation or geometry concept | existing canonical API ID | binds to implementation symbol |
| Observable behavior | proposed stable ID scoped to API or internal contract | realizes requirement; verified by tests |
| Implementation | actual Python symbol and resolved source file | explicit responsibility or inferred dependency |
| Logical test | stable identity and declared behavior references in pytest metadata | collected into exact node IDs |
| Composition | existing case ID, explicit proof nodes | uses APIs and verifies combination |
| Run/result | manifest source SHA, runtime identity, JUnit outcome | observed for exact node |
| Coverage context | optional pytest-cov test context | observed execution, NOT proof of behavior |

Internal engine/IR/transport behavior must not be forced into fictitious public API entries. Shared symbols can implement multiple operations. A declared verification link is an assertion of intent until reviewed; a green run verifies only its actual observed cases. Neither AST imports nor coverage prove a contract.

Candidate authoring syntax (not yet implemented):
```python
@pytest.mark.verifies("primitives3d.hole-compose#order", id="TEST-HOLE-COMPOSE-ORDER")
def test_composed_hole_order():
    ...
```
Prefer one explicit declaration per logical test; API/requirement reverse links derived from behavior. For parameterized cases preserve collected node IDs and meaningful pytest parameter IDs. A test may verify multiple behaviors. Stable logical ID should survive moving/renaming files. Avoid guessing ID links from names; initial legacy rows remain unmapped. Determine whether API behavior metadata belongs in existing operation YAML (preferred if additive) or a bounded companion for internal-only behavior. Do not change published schemas or add required markers until T02 is approved and T06 qualified.

## Impact queries and enforcement

Initial query by API, symbol, file or Git diff should return explicit links plus labeled inferred imports/dependencies and optional observed per-test coverage. Include unknown/unmapped scope; broad/shared/compiler/runtime changes escalate to existing conservative selection (#201). Full current-head acceptance stays mandatory. Do not use partial mappings to omit qualification. Export machine-readable graph/report with source commit; do not join stale JUnit or coverage from other revisions as if current. Failed/skipped/not run/unsupported are distinct statuses.

Validation should detect duplicate IDs, dangling links and missing or contradictory dispositions. Existing debts remain visible; newly introduced obligations are enforced after pilot. A source rename with the same stable test ID must not appear as lost proof; record deliberate semantic splits and require preserved unique assertions. Report gap reasons and review triggers.

## First implementation boundary

T01: explicit collect-only inventory, no metadata/schema or runner change required. T04: shared lifecycle fixture pilot preserving existing runtime batching and evidence. T02 decision: approve the relation semantics and authoring convention before T03; choose Needs pilot after a small real graph exists. Acceptance of the pilot must show a human or agent can answer API → tests, implementation → tests, behavior → proof and reverse lookup, with unknowns visible. Measure overhead before integrating ordinary CI.
