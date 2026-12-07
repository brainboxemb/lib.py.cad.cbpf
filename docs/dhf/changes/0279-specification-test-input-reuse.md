# Change 0279 — Reuse immutable specification-rendering test inputs

Refs #374 (T10), DEV 7d4ecf50. S116 candidate #612 full primary artifact
16054282557: tooling check 55.89 s, specification test module 8.86 s
summed JUnit case time. No production, renderer, qualification scope,
publication policy or native test change.

Three real-source rendering tests regenerate the same canonical modeling
and specification documents before testing distinct rendered contracts:
configuration reader, Shell/Hole pages and verification matrix. Generate
these two documents once in a module-scoped temporary directory; retain
immutable JSON text as the shared fixture and parse fresh dictionaries
for each independent test. Each test keeps its own output directory and
all original rendering calls, mutations, inputs, assertions and names.
No persistent cache or test result reuse. Keep the separately generated
Box API/specification cross-check and candidate preview exact/stale
evidence test intact; they independently exercise generation/provenance.

## Acceptance

- Verify that only the three equivalent input setup blocks and fixture
  signature changes are made, plus the two small fixtures. Retain all
  original assertions, case identities and render invocations.
- Run focused source checks and independent Pages module suite; compare
  exact tooling and root unit outcomes against the maintenance baseline.
- Measure total tooling and module case durations including fixture setup.
  Do not claim a wall-time improvement from the reduced call count alone;
  runner differences and setup attribution must be reported.
- If qualified and worthwhile, integrate only in a compatible new modeling
  milestone; never alter frozen S116 or race S117 final acceptance.
