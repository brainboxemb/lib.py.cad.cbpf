# S179 — Shared pattern quantities

2026-12-16 UTC. Change 0448, PR #1103, audit #1098 R4.
The original command matrix remains the functional input; the scope is
existing count and spacing behavior, not additional distance modes.

## Accepted architecture and behavior

One neutral owner, `ir/pattern_quantities.py`, now validates initial
original-inclusive counts, grid product, scalar pitch and extent, grid
indices and the physical original index. BodyPatternIR, Sketch pattern
IR and OccurrencePatternIR use it; profile selection uses the same
index bounds without prohibiting the original. This removes the
sketch-specific dependency from material quantity validation. The
SolidCraft `rectangular_row_fields` helper is used by the body/applied,
sketch and occurrence paths. Source references, observed curve binding,
material effects, occurrence identity and the distinct wire field names
remain owned by their respective execution paths.

The observable correction is consistent finite nonzero signed spacing
for existing count-spacing patterns in Shape, Sketch and root Component.
The initial sign and authored reversal determine physical index order;
the symbolic command and logical slot identity remain unchanged.
Sketch rejects suppression of the original during authoring, including
even centered and reversed arrangements, instead of discovering the
same invalid input during execution. Independent direct SolidCraft
research #1107 established signed behavior and reproduced the earlier
15 inconsistent seed refusals; the existing defensive observed identity
guard remains. Valid profile selection of the original is preserved.
The accepted product diff is nine files, +283/-148 lines as reviewed
on #1103; this is a responsibility diagnostic, not a quality threshold.

No new signature, runtime pin or additional distance mode. Existing
positive total extent, positive path spacing, circular/path count
limits and managed root occurrence scope remain. Sketch construction
flags on slots retired by count reduction do not have the same
persistence contract as solid pattern omission. Linked/nested managed
occurrence patterns are not claimed. R4 implementation is accepted;
the bounded #1109 closing verification separately addresses signed
Sketch saved replay and selected-profile evidence.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate | 7c79efed6c079292000308a7795b3a07eea4eab9 |
| Focused | 49739029633, passed, 43 SolidCraft cases |
| Full draft | 49739878889, passed |
| Ready | 49740993292, passed by exact reuse |
| Merged DEV | 0d7f720ce1418671b4924a380e41612ee7a07965 |
| Permanent | 49741309881, qualification and archive passed, 380.5 s runner report |
| Evidence | fc83bb6a94b673b36b8a3dd84dcee4efbb9bc2fe |
| Archive | snapshot/step0179, 929b8be7a2007e39577f297f9f964409166e1a10 |

2469 unit, 504 source integration, 539 tooling, seven architecture
and 910 SolidCraft cases passed (4429 total across these categories).
The permanent manifest identifies the exact merged revision and all five
gates passed. Independently fetched source and snapshot trees match
(36ba1e8ca0881849aadb65647b802149d04a1dd3); the archive links S178 and
the accepted S179 source.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S178](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0178/manifest.json) | [S179](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0179/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 309.4 | 379.1 |
| CAD phase (s) | 244.5 | 301.7 |
| CAD cases | 894 | 910 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 29.1 | 34.8 |
| Unit (s) | 9.6 | 12.0 |
| Source integration (s) | 3.0 | 3.7 |

Qualification was 69.7 s longer; CAD was 57.2 s longer. The CAD inventory changes by 16 cases and 0 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (20.2 s) and `test_native_composed_seat_on_orthogonal_arms` (15.9 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 874 common cases: 794.6 → 993.5 summed case-seconds; 36 added identities (39.8 s), 20 removed (14.8 s). Median matched-case time ratio 1.19 across 852 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_occurrence_pattern` (30 cases, 31.1 s); `test_adapter_pattern` (6 cases, 8.8 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0178/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0179/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

The initial positive-only candidate was not accepted as a consistency
correction. The renewed evidence identified the seed validation defect
and the arbitrary signed pitch restriction, leading to the two bounded
amendments rather than optional feature expansion. Focused run
49738867103 stopped at formatting; corrected without changing
assertions. A synchronization-only run did not execute software checks.
Full Ready reused exact draft evidence; permanent qualification executed
the current source. S180 implementation proceeded independently while
S179 permanent acceptance ran. Exact elapsed active work and avoided
waiting time were not measured. Retain the failed research evidence.
Do not start a second audit inventory or change accepted snapshots.
