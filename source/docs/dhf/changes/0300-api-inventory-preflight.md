# Change 0300 — Check the maintained API inventory before native qualification

Refs #374 (T10), #622, #604 / Change 0297. Bounded follow-up to the modeling owner's documented handoff. S123 run 47923618503 executed all 525 native cases successfully and then failed the literal ordered operation-ID assertion in tests/integration/test_docs.py (three new IDs absent). Active source contract validation already loads the sorted operations before CAD. The same independent expected list should guard both phases.

## Work plan
1. Move the literal ordered IDs, unchanged, to a simple line-oriented fixture under tests/integration/fixtures. Retain the generated modeling.json assertion using that fixture. Do not derive the expected values from the generator being tested.
2. Within the existing active-root source API contract test, compare load_contract output with the same fixture before Griffe/binding validation. Keep historical scopes unchanged. No extra job, check, report format, helper framework or CAD execution.
3. Prove a wrong expected inventory fails at the existing active_api_contract gate and prevents native geometry; restore the correct fixture and verify the source-only candidate. Keep every generated-document, native evidence, and support assertion unchanged. Full exact-head qualification of the combined next modeling milestone remains required.
4. This modifies product test files. Do not merge directly onto frozen S123, change step.txt, or alter accepted evidence. Coordinate integration with the next compatible modeling step. The 120-second normal fresh qualification budget remains #622; this prevents avoidable late failures rather than claiming a faster passing native suite.

## Evidence
S123 accepted permanent 47926198546, snapshot 2d4c1da4. CI-only #641 integrated f87b889c after qualification of identical product test inventory in 48005299512. Change 0300 is an independent candidate, not an accepted S123 test modification.

## Negative witness

Initial draft 48006368461 rejected two formatting differences before other checks (0.9 s runner). Apply the exact Ruff output. Deliberately replay the original three missing S123 IDs in draft 48006587626: format, API generation, types and architecture passed; existing active_api_contract failed with the actual operation mismatch at index 97 in 0.7 s (19.4 s total, no native workers). Restore the unchanged 165-ID expectation before any acceptance. The ordinary runtime_health dependency still requires successful active_api_contract, so a failed preflight also blocks native on full qualification. No new gate or test invocation.

## Positive witness and coordination

Restored fixture at 6c9550fa: existing active_api_contract passed in 1.1 s, source-only qualification 48006884583 passed in 30.7 s, all four affected isolated owner suites green and independent Pages preview 48006884105 green. The 165 IDs exactly match the original S123 assertion. S124 #648 independently allocated Change 0298; this record is renumbered to 0300 before integration, with no executable change. Coordinate with #648; no merge onto frozen S123.
