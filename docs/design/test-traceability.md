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

## Recommended T03 pilot contract

Use the smallest additive authoring surface. Existing API IDs are canonical,
not renamed to satisfy an external documentation tool. Extend operation YAML
with optional requirement/behavior metadata; introduce an internal-only
contract owner only where an observable behavior has no public operation.
Reuse Griffe alias resolution from validate_bindings for public implementation
paths. Do not copy resolved paths or node IDs into API YAML manually.

Illustrative operation metadata, pending approval:

~~~yaml
id: primitives3d.hole-compose
requirements: [REQ-014]
behaviors:
  - id: order
    statement: Composed hole operations preserve authored order.
    required_evidence: [unit.frontend, integration.forge]
  - id: rotation
    statement: Rotating a composed hole transforms each entry and direction.
    required_evidence: [unit.frontend, integration.forge]
~~~

The canonical behavior keys are primitives3d.hole-compose#order and
primitives3d.hole-compose#rotation. Required evidence layers are deliberately
per-behavior rather than a blanket rule for all APIs. Negative cases and
explicit unsupported dispositions have their own behavior or gap records.

One function-level marker is the semantic declaration:

~~~python
@pytest.mark.verifies(
    "primitives3d.hole-compose#order",
    "primitives3d.hole-compose#rotation",
    id="TEST-HOLE-COMPOSITION-POSE",
)
def test_composed_seat_order_rotation_and_copy():
    ...
~~~

That is illustrative, not a claim that the existing function already has
the marker or that its assertions have been fully reviewed. Use a single
stable logical test ID per function; parameters automatically retain pytest
node IDs and their logical parent. A move or rename should preserve the
logical ID, not rely on filename as identity. Test owners derive from the
existing layout. Do not require manual requirements/API/implementation links
on every test when they can be inferred from its behavior references.

| Proposed pilot | Existing evidence to inspect | Gap to establish |
| --- | --- | --- |
| Box: positive dimensions, centered geometry, invalid dimensions | test_box.py::test_box_intent / test_invalid_dimensions; test_adapter_box.py::test_adapter_box_geometry | Separate frontend vs IR validation ownership; map native geometry without duplicating every assertion |
| Hole composition: order, copy/rotation, receiver identity | test_hole_composition.py::test_composed_seat_order_rotation_and_copy; test_hole_composition_native.py::test_native_composed_seat_on_orthogonal_arms | Existing API binding and example, but no composition case for hole-compose; review assertions before declaring links |
| Shell: symbolic thickness, openings, impossible thickness, saved edits | test_shell.py::test_shell_preserves_source_and_symbolic_thickness; test_adapter_shell.py::test_adapter_shell_saved_edits; test_public_shell.py::test_documented_shell_box | Preserve direct adapter vs public Forge ownership; do not infer inner/outer face coverage from shell volume |

The machine-readable index is generated, not an additional handwritten
registry. Each edge has a relationship and basis: declared verification,
resolved public implementation, inferred dependency/import, observed coverage
or existing composition proof. A query returns distinct categories, including
unknown/unmapped. For internal implementation changes, explicit ownership
where necessary plus conservative import/dependency closure and observed
coverage are candidates; no claim of complete static Python call analysis.
Use the existing model-collection selector for conservative escalation,
not a new competing runner.

## Reporting / Sphinx-Needs decision evidence

Sphinx-Needs supports typed links/backlinks and declarative schema rules;
Sphinx-Test-Reports can import JUnit results. Its source-location-derived
case ID path requires JUnit file/line fields; pytest's default xunit2 output
does not include them. Forge already validates native JUnit identities
against actual collected nodes in native_parallel.verify_junit. Preserve
that wire contract and join collection + JUnit in the exporter, rather than
change every test runner or install another pytest plugin. Logical test
identity must survive file moves; source-location-based IDs alone do not.

For optional Needs export, derive safe unique Needs IDs from canonical
typed Forge keys and store the original canonical key as a field. In
particular, dots have special meaning for need parts; do not assume public
API IDs can be copied into every Needs ID position. Test collision/reverse
lookup and typed links on the pilot; no second manually maintained ID
namespace. Use Needs tables/flows/schema validation rather than implement
another reporting framework. Pin any later documentation-only dependency
and keep it out of the default Forge runtime and qualification until measured.
The exporter and dependency are not implemented or qualified yet.

Additional references:
- https://sphinx-needs.readthedocs.io/en/stable/schema/
- https://sphinx-needs.readthedocs.io/en/stable/configuration.html
- https://sphinx-test-reports.readthedocs.io/en/stable/pytest.html

Observed coverage via pytest-cov --cov-context=test is an optional,
source-revision-bound diagnostic input. Keep line/branch execution and
setup/teardown separate from declared behavior verification. Measure overhead
on a focused suite before deciding whether to retain it in routine CI.
No coverage context may turn an unmapped test into a verified contract.

## T03 acceptance proposal

- New metadata optional at first; invalid explicit references, duplicate
  logical IDs, unknown behavior and ambiguous node/result matches are errors.
- Existing operation/binding/example and snapshot validation remains intact.
  Historical contracts without metadata remain valid and frozen.
- Produce bidirectional queries for the three pilot families and explicit
  unknowns. One declared verification link without a matching current result
  is not a pass. Distinguish declaration, review, collected, passed, failed,
  skipped, omitted, unsupported and not-run states.
- Require source SHA, collection scope and runtime pin where applicable
  before combining execution evidence. A dirty checkout is diagnostic only.
- Qualify negative cases for stale results, renamed tests with unchanged
  logical IDs, parameterized identity collisions, shared implementation
  impact, and an unmapped legacy behavior. No weakening of full gates.
- After the pilot is accepted, ratchet against specific legacy exceptions
  and require metadata only for new/migrated tests. Full legacy migration is
  independent of new feature delivery.
