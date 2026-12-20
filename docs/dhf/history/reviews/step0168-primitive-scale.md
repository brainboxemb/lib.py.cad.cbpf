# S168 — Scale of stable analytic primitives

Date: 2026-12-14 UTC. Change 0437, PR #1063, issue #1062.

## Functional result and compatibility

Extend the existing exact scalar receiver guard to Box, Cylinder,
Sphere, Cone (including frustum) and ring Torus with exclusive ordered
Scale/Move/Rotate histories. The fixed owner-local point, uniform or
independent positive dimensionless factors, affine authored origin,
primitive axes and bounds anchors retain their existing semantics.
No signature, neutral IR, material ledger, runtime or production change.
An anisotropically scaled solid is not replaced by a different primitive
or approximated by a rigid orientation frame.

Associative pivots, external datums, arbitrary extrusion/Boolean/sheet
histories, dynamic material sets, other geometry consumers and MitCAD
lowering remain outside this acceptance.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate head | b9dbbb411589ceee22516dad2b5e3232389700a3 |
| Full Ready | 49374178099, all required checks passed |
| Accepted DEV | 36b60c8d88291c42c104e280570c95ed493c5038 |
| Permanent primary | 49375899140, fresh execution, backend 217.5 s |
| Permanent counts | 2187 unit, 494 source integration, 539 tooling, 7 architecture, 844 measured SolidCraft |
| Published evidence | 4ade6496a081110c7814b06e2870f4215e35a708 |
| Immutable archive | snapshot/step0168, d6a720b2fd46d66beff628ee886d560522ce8b01 |
| Extended | 49377130408 requested independently; status not asserted |

All 4071 counted tests passed in both Ready and permanent execution.
The Ready merge tree, accepted source tree and immutable archive tree
are identical: b37dd3a148276928c56e873db5f0f0be14699e74.
The archive records the exact accepted source and published evidence.

The sixteen earlier direct-engine curved affine cases now execute
through the neutral adapter. Twelve additional oriented-cylinder/cone
axis and anchor cases, public example and source/guard cases preserve
independent analytic bounds, determinant volume, editable dimensions,
position, angle and factors, exact receiver/owner identity, unchanged
witnesses and saved reopening.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S167](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0167/manifest.json) | [S168](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0168/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 400.9 | 283.1 |
| CAD phase (s) | 312.0 | 217.5 |
| CAD cases | 815 | 844 |
| CAD workers | 4 | 4 |
| CLI launches | 1052 | 1053 |
| Tooling (s) | 42.9 | 31.4 |
| Unit (s) | 12.9 | 8.9 |
| Source integration (s) | 4.3 | 2.9 |

Qualification was 117.7 s shorter; CAD was 94.5 s shorter. The CAD inventory changes by 29 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (14.7 s) and `test_native_composed_seat_on_orthogonal_arms` (11.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 815 common cases: 1096.8 → 705.8 summed case-seconds; 29 added identities (46.5 s), 0 removed (0.0 s). Median matched-case time ratio 0.69 across 802 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_primitive_scale` (28 cases, 46.0 s); `test_public_scale` (1 cases, 0.5 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0167/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0168/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Early candidate import and format failures were corrected without
relaxing gates or assertions. Ready passed at the exact candidate
head; controlled DEV integration used the owner-policy /merge command.
Permanent reuse was declined by the existing inventory gate; a fresh
full run passed. No duration claim beyond measured CI phases.

Independent associative-pivot research during the acceptance runs:

- #1060: successful earlier evidence at e5d8963b, run 49369731427,
  establishes the coincident-corner ownership limitation of raw XYZ
  selection and the exact incident-edge route. A later extension was
  rejected before tests by stale PR checkout metadata (49375344061).
- #1064, 49375533690: four curved-primitive centre-scale replay cases
  passed on a fresh S167 branch. Current bounds centre differs from
  the transformed authored origin for an asymmetric oblique frustum.
- #1065, 49376300749: all eight original Box corners passed exact
  incident-edge selection after affine history, with independent
  coincident witness, subsequent rotation about the independently
  derived authored origin and saved parameter edits.
- #1066, 49376774196: the asymmetric frustum centre scale followed by
  rotation about the derived authored origin passed, including edits
  across changes in the active analytic support branch.
  The initial #1065 and #1066 formatting failures were corrected.

Research branches remain unmerged. Do not equate bounds anchors with
material vertices after oblique transforms, or use an affine point
selector as a rigid orientation reference. A future public point-only
pivot contract must preserve exact receiver identity and distinguish
bounds centre from the original material corner. The public spelling
and bounded implementation design remain review items (#1048).
