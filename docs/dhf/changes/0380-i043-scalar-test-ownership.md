# Change 0380 — Scalar test ownership (I043)

Issue: #853. Infrastructure track #374.

## Reason

The four flat scalar test modules mix frontend authoring and cross-layer translation. In particular, the CAD math module imports a SolidCraft translator although five of its six functions are frontend-only. The other three modules translate public model intent into SolidCraft commands without launching CAD.

## Change

- Place the five frontend-only functions (13 collected cases) in `tests/unit/frontend/test_cadmath.py`.
- Consolidate the seven cross-layer functions (10 collected cases) in `tests/integration/source/test_parameter_translation.py`.
- Retire the four superseded flat modules. Add responsibility and Given/When/Then descriptions; retain all function names, parametrizations and executable test statements.

No product code, fixture, runtime command, verification marker, scope, workflow or test framework changes. Unit count is expected to decrease by ten, source integration to increase by ten, and all 23 cases to remain covered.

## Acceptance

Check ownership, formatting and exact case mapping, then qualify all five layers on current DEV before integration. Compare published JUnit identity and outcome inventories with the previous build using only these path mappings. No performance gain is expected or claimed.
