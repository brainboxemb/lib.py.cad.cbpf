# S164 — Parametric root occurrence pattern

Date: 2026-12-14 UTC. Change 0433, PR #1041, issues #947/#1033.

## Functional result and compatibility

`Component.linear_pattern(count=..., spacing=..., direction=Axis.X)`
produces a terminal occurrence row retaining the original placement and
shared definition. Count includes the source; count one creates a managed
feature. Count and pitch remain editable, direction is expressed in
parent axes, not the rotated component frame. Supported first root leaf
and bounded named root subassembly; independent siblings remain intact.
No generated authored components or material operands. Explicit model
selection may select the producer or only the original component.

Reuse the existing authoring owner, neutral OccurrencePatternIR, compiler,
assembly planner and adapter. Verify exact source path, managed feature,
definition membership, root additions and retained poses. Pinned
production SCPF 0baee90cba948910821673293c2c58b8c58673f5 has explicit
linked copies, not this public pattern contract. No production changes,
consumer migration or runtime upgrade. Later linked or nested source
paths, generated-member selection, downstream composition, joints,
configuration, exploded/drawing behavior and other adapters remain
outside the accepted scope.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused candidate | 49323461766, 24 measured SolidCraft cases |
| Full Ready | 49324194181, exact head a1b4ea1f31e387f56f96746d48d9629069c5d18a |
| Accepted DEV | 33250bc60be216c558acc8d615185bc18334f184 |
| Permanent primary | 49332358945, fresh execution, 396.2 s, backend 308.1 s |
| Permanent counts | 2118 unit, 487 source integration, 539 tooling, 7 architecture, 796 measured SolidCraft |
| Published evidence | ef4559d976b9fbd066a5bb2619a898a4cf116893 |
| Immutable snapshot | snapshot/step0164, ba29a81bc500592176e2399a8093084064e73f1e |
| History request | 49334252859; independent of acceptance |

The permanent primary and archive-accepted jobs succeeded. The archive
job checked out the accepted source and published the exact named
snapshot; the tag's commit message binds the accepted source and evidence
above. The public example and measured tests cover initial count one/two,
signed principal and nonprincipal directions, source/pitch/height edits,
save/reopen, unchanged independent witnesses and shared leaf/subassembly
definitions. Surviving stations retain identity in the tested bounded
case; no arbitrary generated-member persistence is claimed. Independent
Extended status is not verified in this review.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S163](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0163/manifest.json) | [S164](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0164/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 324.9 | 395.1 |
| CAD phase (s) | 243.0 | 308.1 |
| CAD cases | 772 | 796 |
| CAD workers | 4 | 4 |
| CLI launches | 1048 | 1049 |
| Tooling (s) | 37.6 | 41.6 |
| Unit (s) | 9.9 | 12.7 |
| Source integration (s) | 3.3 | 4.2 |

Qualification was 70.2 s longer; CAD was 65.1 s longer. The CAD inventory changes by 24 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (24.6 s) and `test_native_composed_seat_on_orthogonal_arms` (20.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 772 common cases: 832.7 → 1001.6 summed case-seconds; 24 added identities (23.7 s), 0 removed (0.0 s). Median matched-case time ratio 1.19 across 763 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_occurrence_pattern` (23 cases, 23.6 s); `test_public_occurrence_pattern` (1 cases, 0.1 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0163/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0164/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Focused tests and affected module jobs passed before Ready. Full Ready
passed; the earlier report then requested another owner message rather
than using the authorized route. The maintainer clarified that approval
of a bounded DEV change includes controlled integration (#1042).
The authenticated owner-account /merge comment on #1041 triggered the
existing workflow and the bot confirmed the squash. No direct API merge,
new workflow or gate relaxation. Permanent acceptance ran freshly; the
exact archive was verified before starting dependent product work.
The documentation clarification itself was accepted in #1043, without
retesting or replacing the S164 snapshot.

Independent research during S164: #1036 measured 26 Split/Scale cases,
including changing split cardinality, rotated linked definitions, fixed
member scale, invalid-edit recovery and the preserved dynamic-participant
counterexample. #1038 measured CNC relief alternatives. These are
engine-level research, not accepted public CBPF features. Product work
continues with P3e Split (#1044), then reviewed side selection and P3f
Scale. General member identity and dynamic participation remain open.
The exact productive elapsed time and complete prior failed-run
inventory are not independently measured.
