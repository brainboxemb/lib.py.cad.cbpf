# S161 — Ordinary symbolically moved cylinder pattern tool

Date: 2026-12-13 UTC. Change 0429, PR #1020, issue #483.

## Functional result and compatibility

Preserve the authored ordinary rectangular pattern and Boolean, using
one exclusive unannotated relative move chain ending in a cylinder.
Support join and cut on one receiver, default XY, start alignment,
no reversal or omission. Share S160 move-chain recognition and
symbolic center composition with S158 ordinary ownership and feature
binding. Count includes the original and remains editable at count
one. No temporary bodies, Combine, synthesized operation, parameter
evaluation, new public signature, neutral IR, runtime or production
SCPF changes. Existing explicit and independent patterns and attached
extrusion restrictions remain unchanged.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused source | 49150712700; 1850 unit, 479 integration, 7 architecture, 34.6 s |
| Focused geometry | 49150845168; 11/11 cases, 61.1 s |
| Focused geometry with BusPrint and S160 controls | 49151073086; 14/14 cases, 56.4 s |
| Full Ready | 49151328672; all required checks passed in 246.3 s |
| Candidate head | 2b9f32eae6a427e7b9e2840621a8b809f2d14dba |
| Tested merge | 4f2a83de2a8c1a4c08639eccb1879b41af594a85 |
| Accepted DEV | 106652d11883b132d99e9063027d40291dba501d |
| Permanent primary | 49151924837; fresh execution, all required checks passed in 335.2 s; evidence publication succeeded |
| Permanent counts | 1850 unit, 479 integration, 539 tooling, 741 SolidCraft, seven architecture |
| Published evidence | dc517cdc7edb6e5b86020bd50ba5235c0d1f7fd3 |
| Immutable snapshot | snapshot/step0161, 4c3f37f4075fdd241a2285955d31d63e252ea568 |
| Exact tested/accepted/snapshot tree | f71ad0d907d4721b4507b45a3df5dd8ad37e86d6 |
| Independent Extended | 49152696139; pending when recorded |

Twenty-five additional unit cases verify exact binding, authored
serialization, move-chain exclusivity, linked and nonmaterial
references, multiple moves, signed axes and refusals. Twelve new
measured cases cover both signed Z axes, join/cut, overlap, outside
original cut, public +, | and -, and ordinary patterned BusPrint
spacers. Two earlier S160 witnesses remain in the focused check.
The BusPrint oracle is unchanged: six bores, appearance and reference
geometry at PCB lengths 64 and 68 mm through saved reopening; nominal
volume 3003.0371434285585 mm³. No catalog source or acceptance migration.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S160](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0160/manifest.json) | [S161](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0161/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 349.5 | 333.9 |
| CAD phase (s) | 265.2 | 256.3 |
| CAD cases | 729 | 741 |
| CAD workers | 4 | 4 |
| CLI launches | 1031 | 1039 |
| Tooling (s) | 40.6 | 35.3 |
| Unit (s) | 11.7 | 10.3 |
| Source integration (s) | 4.2 | 3.8 |

Qualification was 15.5 s shorter; CAD was 8.9 s shorter. The CAD inventory changes by 12 cases and 8 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (22.1 s) and `test_native_composed_seat_on_orthogonal_arms` (18.7 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 729 common cases: 924.8 → 855.5 summed case-seconds; 12 added identities (65.2 s), 0 removed (0.0 s). Median matched-case time ratio 0.89 across 727 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_symbolic_pattern_tool` (8 cases, 45.3 s); `test_public_symbolic_pattern_tool` (3 cases, 16.1 s); `test_public_symbolic_cylinder_repeat` (1 cases, 3.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0160/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0161/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Corrected lint/format and an architecture dependency failure by
retaining recognition in the existing shape planner and passing the
typed chain to the Boolean translator. No architecture assertions,
geometry tolerances or existing supported contracts were relaxed.
A Ready transition adjacent to a draft Markdown-only commit produced
a successful job without software qualification; it was not treated
as acceptance. Reported the observation to #374; exact original event
metadata was unavailable, so no confirmed classifier defect is
claimed. Explicit full selection and actual complete Ready preceded
the owner merge. Permanent primary and the exact archive were
independently checked.

During the continuing session, separate research #1021 passed four
direct sphere join/cut cases (49151653446, 43.3 s); the initial
sphere pole ray reported an undefined outward normal. Nonpolar
surface stations plus independent volume and bounds passed without
changing tolerances; the pole-ray behavior is not established.
Research #1022 passed four direct XZ/YZ cylinder cases (49151984750,
49.6 s) and then eight including four mixed center/end-aligned and
reversed cases (49152545786, 73.4 s). The old S160 research checkout
had refused stale base metadata; these cases use a separate current
research branch, not obsolete refusal controls against S161.
These are direct command feasibility checks, not accepted public
ordinary pattern support. Next proposal in #483 is review-only.
