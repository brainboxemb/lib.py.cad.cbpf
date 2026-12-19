# S160 — Parametrically moved cylinder join repeat

Date: 2026-12-13 UTC. Change 0428, PR #1017, issue #475.

## Functional result and compatibility

Repeat the exact immediate applied join of an exclusive unnamed and
unannotated cylinder and its relative move chain using the existing
rectangular_pattern(source, ...) method. Preserve the authored tool
identity, parameter expressions, dimensions, anchor and signed axis.
Default XY directions, start alignment, no reversal or omission, one
singular operation reference. Count includes the original and remains
editable at count one. Apply the original cylinder on the receiver and
repeat its observed feature, without an independent tool or Combine.
Ordinary symbolic patterned Boolean tools, named/grouped selection of
the moved tool and general new mirror modes are outside this extension.
Existing ordinary operations, cutting patterns and standalone body sets
remain unchanged. No new signature, neutral IR, runtime or production
SCPF changes.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused source | 49139170588; 1825 unit, 479 integration, 7 architecture, 30.4 s |
| Focused geometry | 49139410033; four cases passed, 40.1 s; separate verification description corrected before Ready |
| Full Ready | 49139666569; all required checks passed in 278.7 s |
| Candidate head | 85fb2509c25feb4e755fffc3c40606b4046f17d6 |
| Tested merge | 19ea6eb324024565d569b967e1323adb754dbdc3 |
| Accepted DEV | 91d5a3f1643b41ee5d36c55a1132abe73818ca21 |
| Permanent primary | 49148293429; fresh execution, all required checks passed in 350.5 s; evidence publication succeeded |
| Permanent counts | 1825 unit, 479 integration, 539 tooling, 729 SolidCraft, seven architecture |
| Published evidence | 7eb9b8afaaca23f034d6cd6ae6422c511118f38e |
| Immutable snapshot | snapshot/step0160, 824009c5fee317ff2ebd58142ed0f7354efcefca |
| Exact tested/accepted/snapshot tree | 34520e7901b3e3d36686d172dfbd0b3dd4254489 |
| Independent Extended | 49149072827; four cases passed, 106.9 s |

Eighteen source cases verify precise seed and repeat binding, one or
more moves, signed Z axes, exclusive use of all move-chain nodes,
cross-component references, copies, distinct equal-valued geometry and
linked occurrences. Four measured cases verify both signed Z axes,
successive component-local cylinder patterns and the catalog BusPrint
base with only spacer construction replaced. Count and pitch, position
and size edits, independent volume, bounds, surface stations, cylindrical
bore walls and saved reopening pass. The BusPrint source blobs are
19da0e950846ad2644401e6fe763cc35f42063e0 and
b14fece6b7d278a1e0923cbb2c275871568358ec; the nominal reference volume is
3003.0371434285585 mm³. Its actual catalog source, reference STEP and
model acceptance remain independent.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S159](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0159/manifest.json) | [S160](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0160/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 231.5 | 349.5 |
| CAD phase (s) | 172.1 | 265.2 |
| CAD cases | 725 | 729 |
| CAD workers | 4 | 4 |
| CLI launches | 1027 | 1031 |
| Tooling (s) | 25.9 | 40.6 |
| Unit (s) | 7.4 | 11.7 |
| Source integration (s) | 2.7 | 4.2 |

Qualification was 118.0 s longer; CAD was 93.1 s longer. The CAD inventory changes by 4 cases and 4 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (24.1 s) and `test_native_composed_seat_on_orthogonal_arms` (19.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 725 common cases: 585.4 → 907.3 summed case-seconds; 4 added identities (17.5 s), 0 removed (0.0 s). Median matched-case time ratio 1.55 across 705 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_symbolic_cylinder_repeat` (2 cases, 9.6 s); `test_public_symbolic_cylinder_repeat` (2 cases, 7.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0159/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0160/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Initial source checks found formatting, scalar type assignment and
fixture parameter-name identity problems. The focused geometry run
passed, while the independent verification module found a missing
Given/When/Then description on the BusPrint test. The description and
separate verification ID were corrected without changing geometric
assertions. Full Ready passed and the maintainer's continuation under
the documented end-to-end policy authorized the owner merge command.
The permanent runner executed the full primary set again rather than
reusing the Ready evidence. Exact archive identity was checked; no
acceptance criteria, tolerances or snapshot contents changed.

The initial batch did not occupy the requested full 30 minutes. The
subsequent batch completed the integration and reviewed the next P3
boundary. Research PR #1018 on the accepted S160 tree remains separate:
run 49148922431 passed ten cases. The public ordinary moved-cylinder
join and cut both still refuse with the existing planning diagnostic;
independent terminal body patterns and the existing explicit applied
cut route remain editable. Direct SolidCraft symbolic cylinder
cut/overlap/outside-original command tests preserve receiver geometry
through saved edits. This is feasibility, not accepted ordinary
pattern-tool support. #483 holds a concrete proposed next design;
no new active step or dependent product implementation is authorized
by this retrospective.

Additional research 49149119813 passed 14/14 cases in 68.3 s (42.11 s
selected tests). The four extra public S160 witnesses verify signed X/Y
axes and center/top anchors with independent half-cylinder volumes,
surface heights, stock/diameter/height/position/count/pitch edits and
saved reopening. They are supplemental research, not a change to the
frozen S160 acceptance set.
