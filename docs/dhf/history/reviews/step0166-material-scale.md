# S166 — Editable positive material scaling

Date: 2026-12-14 UTC. Change 0435, PR #1049, issue #1048.

## Functional result and compatibility

`Shape.scale(factor, *, origin=(0, 0, 0))` retains one current
material receiver, scaling a box and supported relative-move history
uniformly or along owner-local XYZ axes. Positive finite dimensionless
expressions and a fixed literal owner-local point are preserved.
Factor one retains the managed feature. Root or unannotated linked
definition geometry is realized before rigid occurrence placement.
Initial use is terminal; no subsequent geometry, associative pivot,
arbitrary source history, presentation, configuration, other adapter or
dynamic-set participation is claimed. No existing signature changes,
production SCPF changes, consumer migration or runtime upgrade.

Neutral ScaleIR uses the existing material ownership and same-receiver
transform lineage. The SolidCraft adapter validates exact response
effects and the independent owner inventory before recording the
retained receiver and managed feature. The neutral factor range is
positive finite; SolidCraft's supported open interval is 1e-9 to 1e6.
No engine handles enter IR and no second result registry is introduced.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused candidate | 49347667581, 2169 unit and seven architecture tests |
| Full Ready | 49347941817, exact head b4ce8d007d2b32b9b4e136f0710f1f389f262923 |
| Accepted DEV | 8210b09bdc287ef1ea7df0f4ce7e2ac02261a06c |
| Permanent primary | 49350892898, fresh execution, 352.1 s, backend 269.4 s |
| Permanent counts | 2169 unit, 492 source integration, 539 tooling, 7 architecture, 807 measured SolidCraft |
| Published evidence | 9fae918ad8eab8437a84635c03e92cc0a90252ed |
| Immutable archive | snapshot/step0166, 492a0b16677df610b97fc64e44fc8220059760a6 |
| Extended | 49352454349 requested independently; status not asserted |

All 4014 counted tests passed in both Ready and permanent execution.
The archive job checked the exact accepted source/evidence and published
the immutable tag. Tests cover uniform and XYZ scale, initially one,
offset origin, changes to dimensions and displacement, invalid saved
factor recovery, linked rotated definitions, independent witness, and
the documented public example and file/memory source equivalence.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S165](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0165/manifest.json) | [S166](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0166/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 271.6 | 350.8 |
| CAD phase (s) | 207.5 | 269.4 |
| CAD cases | 801 | 807 |
| CAD workers | 4 | 4 |
| CLI launches | 1050 | 1051 |
| Tooling (s) | 28.4 | 36.2 |
| Unit (s) | 8.4 | 11.2 |
| Source integration (s) | 3.1 | 3.8 |

Qualification was 79.2 s longer; CAD was 61.9 s longer. The CAD inventory changes by 6 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (22.2 s) and `test_native_composed_seat_on_orthogonal_arms` (18.0 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 801 common cases: 719.4 → 980.0 summed case-seconds; 6 added identities (8.6 s), 0 removed (0.0 s). Median matched-case time ratio 1.30 across 797 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_scale_replay` (5 cases, 8.2 s); `test_public_scale` (1 cases, 0.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0165/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0166/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Early checks found a stale active-step CI selection and import/format
issues. The public fixed-point default exposed missing exact tuple
support in the documentation contract. Explicit tuple metadata,
strict type/value comparison and syntax rendering fixed the issue;
the API gate was not relaxed. Focused static and unit checks then
passed, followed by full Ready and fresh permanent execution.
The controlled /merge used the authenticated owner account within the
approved DEV scope, without further approval or direct API merge.

Independent research #1050, 49347677027, measured ten cases including
convex half-space retention and a concave fixed-removal counterexample:
504 mm³ intended, 792 mm³ actual, leaving an unwanted 288 mm³ arm.
Keep #1030 and #1032 open; neither public Keep nor dynamic side
composition follows from the convex evidence. CNC selected corner
probes pass, but public relief contract remains a separate decision.

Research #1051, 49351686976, passed four ordered Scale/Move/optional
Scale/Rotate cases at d9560ca401d5628272bb5829852b98f1b686b960 with
exact affine bounds, volume, transformed authored origin and saved
edits. Research of rotation before anisotropic scaling is separate.
The next bounded Scale composition step must preserve the authored
affine origin and unit roles; no rigid frame approximation or frozen
initial coordinates. The complete productive duration is not measured.
