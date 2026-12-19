# S152 final review — Associative sketch references

Accepted 2026-12-12. [PR #977](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/977),
[Change 0418](../../changes/0418-associative-sketch-references.md), #947 and #959.

## Functional result and compatibility

One or more explicitly declared projections of original circles or straight
contour members from earlier independent direct extrusion roots are represented
by separate target-local projected addresses. The tested cases use one
projection at a time; multiple linked operands remain a proposed S153
integration case. A projected curve is linked construction geometry, not an
authored material boundary. The existing point-on-curve relation can refer
to the observed projected curve. The source remains an independent body;
exact earlier-root resolution avoids another realization or a consuming
material dependency. Original-only anchors and driving dimension operands,
legacy wire output, and face attachment without automatic projection are
retained. Public modeling signatures are unchanged.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [49011013914](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49011013914) | 1711 unit, 479 source integration, 33 selected SolidCraft cases, all four affected independent modules passed |
| Ready [49011180764](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49011180764) | 1711 unit, 479 source integration, 539 tooling, 684 SolidCraft cases passed |
| Permanent [49012192913](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49012192913) | Same counts; primary qualification, evidence publication and immutable archive jobs passed |
| Accepted source | `f59f9e06b117bb0621979529fc21b404261b9b04` |
| Evidence | `3c91eebfeadeec4f195f6433a3f1590c805f7c5a`, step0152 manifest matches accepted source |
| Immutable snapshot | `snapshot/step0152`, `cba7af6978203d9fead77ed37e0854b2676244a9` |
| Accepted and archived tree | `fd3074f0dde639acab396853bcbc0d80ce9cc5ee`, exact equality independently verified |
| Extended | [49012801320](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49012801320) independently requested; not asserted complete |

The measured witnesses cover a circle and a straight contour source,
independent target radius, separate construction-only geometry, exact
source sketch/curve link, target center and material membership. The
related circle source uses a driving radius of 10→14 mm (not a diameter);
depth 2 gives 200π→392π mm³. The straight contour source has height 20,
width 10→14 and depth 2, yielding 400→560 mm³. The target depth is -3,
radius 2→3, and its volume 12π→27π mm³. Each individual change and
restoration is measured and identity is checked after reopen. The
construction-only source uses diameter 10→14, giving 50π→98π mm³;
the independent target retains its material geometry.

## Technical incidents and execution efficiency

- Initial lint and formatting errors were corrected. Earlier focused
  49010736115 passed 1710 unit and 32 selected SolidCraft cases; the
  follow-up added one construction-only case, per-edit measurements and
  rejection checks. No assertion or required gate was weakened.
- Ready qualification took 263.6 s (189.7 s CAD batch). Permanent reuse
  was refused by the ordinary-inventory verifier; the fresh run passed
  in 280.2 s (206.7 s CAD batch). Both used four batch containers and
  999 observed CLI launches. Parallel case durations are not wall time.
  The source snapshot was independently verified after the archive job.
- During permanent execution, S153 preparation reviewed existing measured
  rectangle, crown, tangent and projection cases, actual scope guards,
  multiple-link verification and two independent extrude/revolve roots.
  Research commits 86c37ff9 and e142f64d also record a separate public
  authoring review against pinned production SCPF. No dependent code was
  committed before acceptance.
- The multi-link case is not inferred from the current three single-link
  cases. No alternate sketch executor, coordinate substitution or new
  scheduling registry was added.

## Requested work and observed interruptions

| Incident | Requested at (UTC) | Next user message (UTC) | Upper bound on elapsed interval | Work completed before interruption | Independent work still available |
| --- | --- | --- | --- | --- | --- |
| W10 | 18:41:42 | 18:49:13 | 7m31s | Checked full Ready, requested policy merge, inspected S153 source and tests | Record S153 preparation, verify permanent evidence and archive |

The maintainer had to request continuation again. This is separate from
W01–W09 in the earlier reviews. The interval includes user response time
and is not measured productive time. The following block recorded the
preparation and verified the permanent primary and archive.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S151](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0151/manifest.json) | [S152](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0152/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 305.6 | 280.2 |
| CAD phase (s) | 222.2 | 206.9 |
| CAD cases | 681 | 684 |
| CAD workers | 4 | 4 |
| CLI launches | 994 | 999 |
| Tooling (s) | 38.7 | 32.4 |
| Unit (s) | 10.7 | 9.0 |
| Source integration (s) | 4.1 | 3.5 |

Qualification was 25.4 s shorter; CAD was 15.3 s shorter. The CAD inventory changes by 3 cases and 5 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (22.8 s) and `test_native_composed_seat_on_orthogonal_arms` (17.4 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 681 common cases: 751.8 → 657.0 summed case-seconds; 3 added identities (2.5 s), 0 removed (0.0 s). Median matched-case time ratio 0.88 across 676 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sketch_dimensions` (3 cases, 2.5 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0151/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0152/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Remaining limits

The receiving profile is one original circle on the same unshifted
standard plane. Arbitrary transformed or repeated related sketches,
cross-occurrence references, projected arcs, topology-changing source
replacement, projected material loops and general construction authoring
are not established. The public Python API still has no general driving
dimension or relation authoring surface; #957 remains relevant to model
authors. S153 is the bounded integrated verification checkpoint.
No MAIN promotion, catalog change or immutable snapshot rewrite.
