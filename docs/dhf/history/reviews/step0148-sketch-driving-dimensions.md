# S148 final review — Sketch driving dimensions

Accepted 2026-12-12. [PR #962](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/962),
[Change 0414](../../changes/0414-sketch-driving-dimensions.md),
#947 and #957.

## Functional result and compatibility

Typed driving length, radius, diameter, line angle and signed arc sweep
are retained as scalar expressions with static length/angle unit roles.
Numeric seed sources are explicitly declared and fixed point anchors
are separate from dimensions. The existing sketch executor binds
observed curve identities, checks the driving dimension response,
and requires a fully constrained result. Existing coordinate-driven
sketches retain their wire representation and command route. No public
modeling API or catalog migration is included.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [48992512977](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48992512977) | 1655 unit, 479 source integration and 8 selected SolidCraft cases passed |
| Ready [48993050066](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48993050066) | 1655 unit, 479 source integration, 539 tooling and 659 SolidCraft cases passed |
| Permanent [48993678186](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48993678186) | Same counts; qualification, evidence publication and immutable archive passed |
| Accepted source | `4d7e994ee098ea086ba3751521c17af0a9647dcb` |
| Evidence | `ba21e72f6c6d7a0e20149b9ec808b3764a5ea17f` |
| Immutable snapshot | `snapshot/step0148`, `c175260fcf0f8975ec43a867f9c8ddfbd88277ed` |
| Accepted source and snapshot tree | `d44276780a2013722f5040bb9629199258261df9` (exact equality independently checked) |
| Extended | [48994348171](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48994348171) passed |

Measured witnesses cover circle size and fixed center, signed line
orientation, and both arc directions with independent radius, sweep,
directed chord, closed extrusion volume and reopened curve identity.
The focused cases include radius edits and major arc sweeps, not just
a successful command response.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S147](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0147/manifest.json) | [S148](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0148/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 331.0 | 320.4 |
| CAD phase (s) | 250.0 | 235.1 |
| CAD cases | 651 | 659 |
| CAD workers | 4 | 4 |
| CLI launches | 935 | 951 |
| Tooling (s) | 38.0 | 39.0 |
| Unit (s) | 10.3 | 10.6 |
| Source integration (s) | 4.1 | 4.2 |

Qualification was 10.7 s shorter; CAD was 14.9 s shorter. The CAD inventory changes by 8 cases and 16 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (24.9 s) and `test_native_composed_seat_on_orthogonal_arms` (19.9 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 651 common cases: 717.2 → 778.8 summed case-seconds; 8 added identities (5.3 s), 0 removed (0.0 s). Median matched-case time ratio 1.07 across 651 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sketch_dimensions` (8 cases, 5.3 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0147/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0148/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Initial checks exposed formatting, typing, test inventory and duplicate
test-module names. A first measured arc failed because automatic point
connection tied its seed center to the origin. Related drawing now
disables implicit connection and binds explicitly shared vertices.
The clockwise witness then exposed reversed arc endpoint aliases.
Inspect the actual arc and map its authored endpoint roles before
binding subsequent joins and anchors. No acceptance criterion was relaxed.

Ready reused no earlier evidence because the tested revision differed.
Permanent reuse was declined by the existing verifier with
"Not an ordinary complete modern primary inventory"; fresh qualification
passed. Permanent CAD batch used four containers, 951 observed CLI
launches and 234.9 s elapsed; tooling took 38.45 s, unit 10.08 s and
source integration 3.89 s. Parallel timings must not be added.
Do not infer a performance improvement. During qualification, research
PR #948 was extended with generic constraint witnesses and exact
upstream reply and signed coordinate behavior. Productive elapsed and
idle time were not independently measured.

## Remaining limits

Public relation handles and geometric constraints, general point
coordinates, ellipse axes, measured dimensions, generated members,
mixed coordinate and seed sources, patterns and projection are deferred.
Signed sweep crossing direction during saved edits has not been
qualified by the current same-direction witnesses. S149 adds bounded
geometric constraints; S150 handles connected arc construction.
No change to the accepted immutable snapshot is required.
