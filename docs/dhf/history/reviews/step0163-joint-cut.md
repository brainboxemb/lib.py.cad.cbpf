# S163 — Multi-body material operations

Date: 2026-12-14 UTC. Change 0432, PR #1031, issue #947.

## Functional result and compatibility

Public `cut(targets=(a, b), tool=cutter)` removes material from two
or more distinct current shapes in the same owner, without fusing
them. Stable independent Boxes and Z-axis Cylinders with supported
relative moves; positive finite default XY rectangle/circle sketch
extrusion; root or unannotated linked/nested component definitions.
Selected bodies may split, disappear and be restored by valid saved
parameter edits. Unselected intersecting bodies remain unchanged.
The terminal result does not provide a single-body datum or further
geometry, naming, configuration or presentation.

Reuse the existing Shape, atomic owner registration, neutral JointCutIR,
one material ledger and ordinary extrusion planner/executor. The
SolidCraft adapter binds an exact fixed participant list and checks
effects and ownership, including empty definitions. No separate
cutter body, Combine, backend dependencies in IR, or second registry.
Binary subtraction remains unchanged; pinned production SCPF
0baee90cba948910821673293c2c58b8c58673f5 has the original single-target
contract. This is a CBPF extension, not production parity. MitCAD
refuses the unsupported operation without modifying neutral intent.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Earlier full draft | 49289319877, 326.1 s |
| S163 source gate | 49296180835, 30.3 s |
| Full Ready | 49296490847, 266.6 s |
| Candidate | 05ce79b892129c40281a16acf645037145de0729 |
| Accepted DEV | 3e434af854b29e33844d47468c124160f933efc9 |
| Permanent primary | 49297727975, fresh execution, 326.6 s |
| Permanent counts | 2084 unit, 483 source integration, 539 tooling, 7 architecture, 772 measured SolidCraft |
| Published evidence | 6b8a1c6d4d914069cee0de8e68e28addd3898aa7 |
| Immutable snapshot | snapshot/step0163, 2a335c7b8c2c7e0d6be45de9cece4884898912e9 |
| Exact candidate/accepted/archive tree | 7c0dfe951853c46f97277501ca5fc10233e3ca54 |
| Independent Extended | 49299067360, passed |

The public example leaves two independent closed 200 mm³ blocks.
The measured cases verify fixed participation, mixed primitives,
initial miss, removal and restoration, profile selection, linked
and nested owners, saved edits and reopen. Three existing unit
controls received explicit verification identities at activation:
unsupported adapter, linked neutral ownership and external
references to consumed material.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S162](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0162/manifest.json) | [S163](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0163/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 319.1 | 324.9 |
| CAD phase (s) | 231.0 | 243.0 |
| CAD cases | 750 | 772 |
| CAD workers | 4 | 4 |
| CLI launches | 1043 | 1048 |
| Tooling (s) | 38.4 | 37.6 |
| Unit (s) | 10.2 | 9.9 |
| Source integration (s) | 3.6 | 3.3 |

Qualification was 5.8 s longer; CAD was 12.0 s longer. The CAD inventory changes by 22 cases and 5 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (17.6 s) and `test_native_composed_seat_on_orthogonal_arms` (14.7 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 750 common cases: 837.4 → 804.7 summed case-seconds; 22 added identities (28.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.95 across 740 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_joint_cut_replay` (14 cases, 20.5 s); `test_fixed_participant_contract_probe` (5 cases, 4.3 s); `test_joint_cut_authoring_probe` (3 cases, 3.3 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0162/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0163/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

S162 was archived before activating S163. Reconciled the earlier
draft with current DEV and retained its executable behavior.
One formatter-only failure (49295995951) in a verification marker
was corrected before the source gate and complete Ready. No
geometric assertion or acceptance gate was relaxed. The owner
command merged the exact tested tree; permanent tests, publication
and immutable archive were separately verified.

Independent research during CI: #1026 seven occurrence-set cases
including initial count one and rotated editable source; #1036
positive split and scale, explicit invalid split and recovery;
#1038 four blind-pocket CNC relief cases. Initial research formatting,
inventory and stale-base failures were corrected; the missing-plane
singleton counterexample was preserved. These are not accepted
public features. S164 remains next, with later-sibling selection
(#1033), persistent generated-member identity (#1030) and dynamic
material participation (#1032) explicitly unresolved. No consumer
migration, runtime upgrade or new framework. The exact wall-clock
productive work time is not independently measured.
