# S151 final review — Sketch path composition

Accepted 2026-12-12. [PR #974](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/974),
[Change 0417](../../changes/0417-sketch-path-composition.md), #947 and #959.

## Functional result and compatibility

Open related paths reuse the existing three-point arc segment and
closed-contour validity rules. Open member order, terminal identity
and observed reversed arc order are retained. The legacy fixed-endpoint
tangent arc route and public modeling signatures are unchanged.
Open three-point arcs require explicit related numeric seed intent.
No implicit closing segment, public Path2D inheritance change or
consumer migration is included.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [49003582743](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49003582743) | 1706 unit, 479 source integration, 30 selected SolidCraft cases, all affected independent module checks passed |
| Ready [49008150588](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49008150588) | 1706 unit, 479 source integration, 539 tooling, 681 SolidCraft cases passed |
| Permanent [49008713788](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49008713788) | Same counts; primary qualification, evidence publication and immutable archive passed |
| Accepted source | `e6a5caf5c12a32df29f7502ef6478049de394b90` |
| Evidence | `c850f013a0305f9b748f6e97e4587fa270204b5a` |
| Immutable snapshot | `snapshot/step0151`, `42fa64ea4f6e0f0e04eba1e37db20210438014fb` |
| Accepted and archived tree | `e4c4703e000dc6d65012f064c7a49f3583ef0d75` (exact equality independently verified) |
| Extended | [49009421672](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49009421672) independently requested; not asserted complete |

The open tangent witnesses cover both signed orientations, independent
length/radius/sweep edits and exact shared point identity after reopen.
The measured sheet contour case retains two tangent rolls and exact
ordered curve inputs to the sheet flange without an extrusion substitute.
The thickness is 0.7 mm, width 8.4 mm, initial straight lengths
13.85 and 12.8 mm, first radius 1.5 mm and sweep -90 degrees.

| Second roll radius mm | Sweep deg | Inside radius mm | Developed length mm | Volume mm³ |
| ---: | ---: | ---: | ---: | ---: |
| 1.7 | -262 | 1.0 | 34.629645340 | 203.622314600 |
| 1.7 | -240 | 1.0 | 34.111282552 | 200.574341407 |
| 1.9 | -240 | 1.2 | 34.949040593 | 205.500358688 |

Independent expected values derive from neutral mid-thickness roll
lengths; actual measurements are compared to those expectations.
The sheet case also checks the roll table and saved edits.

## Technical incidents and execution efficiency

- Initial formatting failure corrected. Candidate 179f6a5 reported
  29 focused CAD cases passed before its workflow was canceled by the
  later major-roll test commit. That log was diagnostic evidence only.
  Current-head focused 49003582743 passed all 30 cases.
- Final Ready used four CAD workers, 994 observed CLI launches,
  172.2 s CAD batch and 243.0 s total qualification. Permanent reuse
  was refused by the ordinary-inventory verifier at the step transition.
  Fresh permanent qualification passed with four workers, 994 launches,
  222.0 s CAD batch and 306.6 s total qualification. Evidence publication
  completed separately. Parallel durations are not additive; no
  performance improvement is inferred.
- Independent S152 preparation in #948 compared exact source sketch
  links, construction membership, source scheduling, saved link
  inspection and 20 proposed verification cases. No dependent code
  was committed before the accepted archive.

## Requested work and observed interruptions

| Incident | Requested at (UTC) | Next user message (UTC) | Upper bound on elapsed interval | Work completed before interruption | Independent work still available |
| --- | --- | --- | --- | --- | --- |
| W09 | 18:07:03 | 18:08:57 | 1m54s | Read repository and successful focused evidence | Mark Ready, follow full qualification and prepare S152 |

The maintainer had to request continuation again. This is separate
from W01–W08 in the S149 and S150 reviews. The elapsed interval includes
user response time and is not measured productive time. The subsequent
block advanced Ready, policy merge, permanent evidence and exact
archive, and prepared the next internal projection candidate.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S150](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0150/manifest.json) | [S151](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0151/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 286.7 | 305.6 |
| CAD phase (s) | 211.5 | 222.2 |
| CAD cases | 678 | 681 |
| CAD workers | 4 | 4 |
| CLI launches | 987 | 994 |
| Tooling (s) | 33.2 | 38.7 |
| Unit (s) | 9.2 | 10.7 |
| Source integration (s) | 3.6 | 4.1 |

Qualification was 18.9 s longer; CAD was 10.8 s longer. The CAD inventory changes by 3 cases and 7 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (23.7 s) and `test_native_composed_seat_on_orthogonal_arms` (20.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 678 common cases: 666.5 → 749.2 summed case-seconds; 3 added identities (2.5 s), 0 removed (0.0 s). Median matched-case time ratio 1.10 across 672 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sketch_dimensions` (3 cases, 2.5 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0150/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0151/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Remaining limits

Public relation authoring, coordinate-driven open three-point arcs,
arbitrary transformed/repeated related geometry, projected source
references, arbitrary signed point-coordinate edits and free-point
merging remain outside the accepted contract. S152 follows the bounded
association design. No MAIN promotion, catalog migration or alteration
of immutable snapshots is included.
