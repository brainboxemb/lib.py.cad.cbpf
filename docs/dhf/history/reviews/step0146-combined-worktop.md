# S146 final review — Combined applied worktop operations

Accepted 2026-12-12. [PR #956](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/956), [Change 0412](../../changes/0412-s146-combined-worktop.md), #946 and #947.

## Functional result and compatibility

One additional primary public-chain integration case exercises the
existing S141–S145 capabilities together: bottom-anchored 220 × 180 mm
stock, four corner chamfers, a positioned revolved bore cut and its
rectangular pattern, a named diagonal slot cut and upper chamfer,
linear pattern and two feature mirrors. The resulting definition is
also placed as a linked occurrence rotated 90 degrees about Z.

Independent checks establish four bores, eight slots, 20 cylindrical
walls, 20 conical surfaces, 16 sloping planes, volume and exact cap
stations, surface areas and rim lengths. The ordered command inventory
and exact observed feature identities establish that repetitions use
the intended feature groups. Both physical placements retain their
geometry; sampled bevel heights agree at 72 transformed points.
Thickness, pitch and chamfer size edits, edited save/reopen and restored
values pass. No modeling implementation or public/IR contract change,
alternate geometry route, relaxed assertion or new test framework.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [48983698075](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48983698075) | New measured case passed, 10.09 s CAD |
| Ready [48983854264](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48983854264) | 1575 unit, 479 source integration, 539 tooling, 651 SolidCraft cases passed; all gates green |
| Permanent [48984438736](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48984438736) | Same counts, qualification, evidence publication and immutable archive passed |
| Accepted source | `a83d22e711fe6c396de14fe66989fc1622db099e` |
| Evidence | `fa0ea88a1128aba6c53ca2fe2eae117c41b28aa5` |
| Immutable snapshot | `snapshot/step0146`, `dddcf95ac88626672de7df427291d2bd9f04e147` |
| Tested merge, accepted source and snapshot tree | `27667ff6c65ba33b6c0e0de403bc5baf051f72c0` (exact equality independently checked) |
| Extended | [48984946575](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48984946575), independently requested; completion not asserted at primary closeout |

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S145](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0145/manifest.json) | [S146](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0146/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 294.6 | 230.8 |
| CAD phase (s) | 219.1 | 171.7 |
| CAD cases | 650 | 651 |
| CAD workers | 4 | 4 |
| CLI launches | 933 | 935 |
| Tooling (s) | 31.6 | 25.0 |
| Unit (s) | 8.6 | 6.7 |
| Source integration (s) | 3.5 | 2.7 |

Qualification was 63.8 s shorter; CAD was 47.4 s shorter. The CAD inventory changes by 1 cases and 2 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (17.0 s) and `test_native_composed_seat_on_orthogonal_arms` (12.6 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 650 common cases: 606.7 → 469.1 summed case-seconds; 1 added identities (17.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.79 across 641 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_combined_worktop_geometry` (1 cases, 17.0 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0145/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0146/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

First cheap run 48983132091 failed formatting; the formatter correction
passed cheap run 48983268570. First focused run 48983435994 selected a
shape as explicit root because the model script used the reserved
global name `model` inside a component. Changing the local name to
`board` retained component ownership and all geometry assertions.
The corrected focused run passed; no product defect was established.

Ready workflow elapsed 304 s (14:10:38–14:15:42 UTC), four CAD batch
containers, 935 CLI launches, 197.8 s CAD batch elapsed. Permanent reuse
was declined by the existing complete-inventory verifier; the fresh
full qualification passed with four workers (105.49–168.25 s),
171.5 s CAD batch elapsed, 24.65 s tooling, 6.41 s unit and 2.47 s
source integration. Parallel timings must not be added. Permanent
qualification and publication ran from 14:16:31 to approximately
14:21:40 UTC. No performance gain is inferred from a single comparison.

During CI, separate research PR #948 was extended with the P2 result
cardinality and ownership review, P3 distance and extrusion extent
review and P4 connected solid fillet, sheet pocket and projection
review. Each distinguishes existing evidence from proposed scope.
Exact productive elapsed and idle time were not independently measured.

## Remaining limits

The actual 46-hole, eight-slot Simple MFT and eleven-placement assembly
are not qualified by this compact case. The catalog maintainer's
later #433 decision (09:28:10 UTC) explicitly defers 1 mm opening
lead-ins and feature mirrors; current catalog geometry retains
0.5 mm dog-hole lead-ins and sharp slots. The 1 mm geometry oracle is
a deferred target, not a released model. Catalog migration and stable
promotion remain separate. The Flex Bench Dog's existing four sketch
fillets are intentional. P2–P5 implementation is not authorized by
this verification-only step.

This documentation closeout does not modify the accepted snapshot.
