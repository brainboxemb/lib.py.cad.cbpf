# S169 — Receiver-relative associative Scale pivots

Date: 2026-12-15 UTC. Change 0438, PR #1071, issue #1048.

## Functional result and compatibility

Maintainer-approved ScalePivot.center() and ScalePivot.vertex(Anchor...)
extend the existing fixed-point Shape.scale origin. Current bounds
center for stable Box, Sphere, Cylinder and ring Torus; original
material corners of Box only. Ordered Move/Rotate/Scale, exact
definition-local construction and shared occurrence definitions,
symbolic dimensions and factor edits. Point-only neutral semantics,
exact live owner-qualified incident-edge binding for vertices, and
preflight rejection of overlength generated rotation origins.
No rigid datum approximation, runtime change, production SCPF change
or consumer migration. Frustum-associated center, arbitrary geometry
histories, dynamic sets, downstream geometry and post-placement direct
editing remain outside acceptance.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate head | 092ce75352bcf94b0e64ca8c5b276e274220b469 |
| Focused | 49490927044, 23 selected SolidCraft cases, all checks passed |
| Full Ready | 49491355270, all required checks passed |
| Accepted DEV | 8556c275337623451bcb16a6d3329a34597fc6cd |
| Permanent primary | 49492648311, fresh execution, backend 356.1 s |
| Permanent counts | 2203 unit, 495 source integration, 539 tooling, 7 architecture, 864 measured SolidCraft |
| Published evidence | b4cefa25a27db6111c5665dc22196594e4f1baa2 |
| Immutable archive | snapshot/step0169, 8ff6ecc4a1df368636ee487738e0866c97908882 |
| Extended | 49494084501 dispatched independently; status not asserted |

All 4108 counted tests passed in both Ready and permanent execution.
The candidate, Ready merge, accepted source and immutable archive trees
are identical: ad7a8ef057bedc863cb626e132a146bff9d7d4a6.
The archive records exact source and published evidence. The 37 new
cases include file/memory source equivalence, all eight Box corners,
alternating pivots, curved symmetric primitives and shared definitions.
Existing literal XYZ intent and behavior remain unchanged.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S168](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0168/manifest.json) | [S169](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0169/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 283.1 | 446.9 |
| CAD phase (s) | 217.5 | 356.1 |
| CAD cases | 844 | 864 |
| CAD workers | 4 | 4 |
| CLI launches | 1053 | 1054 |
| Tooling (s) | 31.4 | 44.2 |
| Unit (s) | 8.9 | 13.4 |
| Source integration (s) | 2.9 | 4.3 |

Qualification was 163.7 s longer; CAD was 138.6 s longer. The CAD inventory changes by 20 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (22.7 s) and `test_native_composed_seat_on_orthogonal_arms` (19.0 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 844 common cases: 752.2 → 1097.8 summed case-seconds; 20 added identities (52.3 s), 0 removed (0.0 s). Median matched-case time ratio 1.40 across 831 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_associative_scale_corner` (8 cases, 23.4 s); `test_adapter_associative_scale_repeat` (4 cases, 12.3 s); `test_adapter_associative_scale_symmetric` (3 cases, 10.7 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0168/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0169/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Corrected candidate import, format and typing failures without relaxing
gates. Corrected the focused library_tests selection to include only
backend paths; the runner independently executes unit and source
integration layers. Full Ready acceptance used the exact head/base;
controlled DEV integration used the owner-policy /merge command.
Permanent reuse was declined by the existing modern primary inventory
gate, so a fresh full run passed. No duration claim beyond CI phases.

Independent research during acceptance: #1074, run 49493538809, eight
measured cases establish bounded terminal oriented convex retention
and independent stable side Move. #1050 concave changing-cardinality
counterexample still forbids general fixed-name retention. #1075,
run 49492870636, two measured exact scaled scalar cut cases establish
native feasibility, not public Boolean continuation. Both branches
remain research only. Next bounded approved Split/Keep work must
retain the terminal role and existing owner ledger; broader side
references remain a distinct architecture problem.
