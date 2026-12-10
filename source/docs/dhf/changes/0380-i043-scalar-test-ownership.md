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

## Accepted result

[PR #854](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/854) merged at `5140baa4`. Ready [48498059073](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48498059073) passed all five layers. Permanent 48498598664 adopted original evidence, published build `1f445c84` and recorded 26.757 s validation with zero test executions. Compared all twelve source function blocks and parametrizations after removing only docstrings: executable statements identical. Compared all eight JUnit reports against I042 build e0ff210b, normalizing the 13 frontend paths and the 10 source-integration path/layer moves only: 2,934 identical identities and outcomes. Unit 1,669; source integration 199; backend 544; other counts unchanged. Review inventory 1,070 functions, 634 documented and 436 legacy-pending (previously 622 / 448). Four former flat modules consolidated into two. Manifest 145.595 s, backend 92.465 s, summary 146.4 s. The large variation in unrelated checks is not a controlled performance result.
