# S167 — Ordered scalar Scale and rigid transformation composition

Date: 2026-12-14 UTC. Change 0436, PR #1054, issue #1053.

## Functional result and compatibility

Existing Shape signatures now support one stable box-rooted ordered
Scale/Move/Rotate history, including repeated scale and scale after
an oblique rotation. Uniform and independent XYZ factors, positive
dimensionless expressions and the fixed literal owner-local scale
point retain their S166 contracts. Each scale applies
p' = o + S(p - o) to the authored origin; moves translate that origin
and rotations about it preserve it. Derived length-by-factor operand
roles are explicit in the existing neutral BinaryIR. The existing
resolver and backend renderer preserve independently inferred or
explicit parameter units without changing ordinary expressions.

An anisotropic scale of oblique geometry is not treated as an
orthonormal frame. Keep the exact operation order, material receiver,
feature and owner; linked definition geometry precedes occurrence
placement. No new registry, production changes, consumer migration,
dependency upgrade or signature changes. Other geometry consumers,
external datums, associative pivots, non-box source histories,
configuration and dynamic material sets remain unsupported.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused candidate | 49366354338, 2182 unit and 7 architecture cases |
| Full Ready | 49366584450, exact head a68e439b7e89a173c57f92afbcd3f84d645fc610 |
| Accepted DEV | 3df9af3124684bd891601a6eec5164e444162bea |
| Permanent primary | 49367910431, fresh execution, 401.9 s, backend 312.0 s |
| Permanent counts | 2182 unit, 493 source integration, 539 tooling, 7 architecture, 815 measured SolidCraft |
| Published evidence | e9fdbc71b728f5f602c9291d334980630d775948 |
| Immutable archive | snapshot/step0167, 9f9ccef82f89b8fbd49ef396d23ffebfd400e37f |
| Extended | 49369631265 requested independently; status not asserted |

All 4036 counted tests passed in both Ready and permanent execution.
The archive job verified the accepted source/evidence and published
the immutable tag. Tests cover uniform/XYZ Scale, Move, repeated Scale
and Rotate in both orders, inferred/explicit units, exact source
identity and rejection boundaries, independent affine corner bounds,
determinant volumes, saved parameter edits, linked rotated definitions
and the public example.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S166](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0166/manifest.json) | [S167](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0167/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 350.8 | 400.9 |
| CAD phase (s) | 269.4 | 312.0 |
| CAD cases | 807 | 815 |
| CAD workers | 4 | 4 |
| CLI launches | 1051 | 1052 |
| Tooling (s) | 36.2 | 42.9 |
| Unit (s) | 11.2 | 12.9 |
| Source integration (s) | 3.8 | 4.3 |

Qualification was 50.1 s longer; CAD was 42.6 s longer. The CAD inventory changes by 8 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (24.4 s) and `test_native_composed_seat_on_orthogonal_arms` (19.8 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 807 common cases: 988.5 → 1085.2 summed case-seconds; 8 added identities (11.6 s), 0 removed (0.0 s). Median matched-case time ratio 1.11 across 806 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_scale_composition` (7 cases, 11.1 s); `test_public_scale` (1 cases, 0.5 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0166/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0167/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Early checks found import/format issues, a public helper after private
helpers and two test modules with the same basename. Fixed source
format, helper ordering and exact test rename; no gates or assertions
relaxed. Focused static/unit passed, then full Ready (272.2 s, backend
206.4 s). Controlled DEV integration used the owner-policy /merge
command within approved scope. Permanent reuse was declined by the
existing inventory gate; a fresh complete run passed. No unattended
work or unmeasured duration claim.

Independent research during this step:
- #1056 49366531817: closed pocket and open groove, existing generated
  cut-face/axial edge selection with exact adjacent cut-face pairs;
  2/2 positive replay cases. A direction filter alone included two
  unintended groove mouth edges. Not a general concavity classifier.
- #1057 49367230259: two positive associative centre/vertex cases
  on rotated stock and two explicit unsupported expression-origin
  cases with unchanged geometry. SolidCraft fixed origin is numeric XYZ.
- #1060 49368798218: two positive associative centre/vertex cases after
  affine history and before derived-origin rotation. Exact vertex
  owner binding for coincident corners remains a separate probe.
- #1059 49369001357: 16 positive curved-primitive cases, uniform/XYZ
  Scale before/after oblique rotation, independent analytic support
  functions and determinant volume. Next same-signature bounded source
  extension may use this evidence; no curved product support yet.

Keep dynamic Split side selection, arbitrary source histories,
associative Scale API and general CNC relief as separately verified
contracts. The complete productive duration is not measured.
