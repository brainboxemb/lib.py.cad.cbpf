# S147 final review — Sketch entity and reference contract

Accepted 2026-12-12. [PR #960](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/960), [Change 0413](../../changes/0413-sketch-entity-reference-contract.md), #947 and #957.

## Functional result and compatibility

The immutable owner-local reference addresses original authored curve,
vertex or center members of closed contours and open chains, whole
circles/ellipses and local origin/X/Y datums. Exact source identity
precedes encoding; adjacent endpoints share one authored index.
Closed wrapping and open terminal points differ. Generated fillet
curves and rounded theoretical vertices are not original physical
members. Foreign, ambiguous, malformed and unsupported addresses are
rejected. Thirty new unit cases cover five verification obligations.
No second graph, runtime registry, public API, serialized existing
sketch or CAD command changes. Existing boundary selectors remain intact.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [48986837871](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48986837871) | 1605 unit, 479 source integration, reference obligations and cheap gates passed |
| Ready [48986966494](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48986966494) | 1605 unit, 479 source integration, 539 tooling, 651 SolidCraft cases passed |
| Permanent [48987547239](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48987547239) | Same counts; qualification, evidence publication and immutable archive passed |
| Accepted source | `4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed` |
| Evidence | `3d5ff11ed398485ced8699ccbdfcfe5db0288edc` |
| Immutable snapshot | `snapshot/step0147`, `5f94f6a52167a715a8070691ccbcc8e0c4a5b528` |
| Tested merge, accepted source and snapshot tree | `cffce972b033b702510e5d97ccae1291c067ba88` (exact equality independently checked) |
| Extended | [48988217324](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48988217324), independently requested; not asserted complete at primary closeout |

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S146](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0146/manifest.json) | [S147](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0147/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 230.8 | 331.0 |
| CAD phase (s) | 171.7 | 250.0 |
| CAD cases | 651 | 651 |
| CAD workers | 4 | 4 |
| CLI launches | 935 | 935 |
| Tooling (s) | 25.0 | 38.0 |
| Unit (s) | 6.7 | 10.3 |
| Source integration (s) | 2.7 | 4.1 |

Qualification was 100.2 s longer; CAD was 78.3 s longer. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (24.7 s) and `test_native_composed_seat_on_orthogonal_arms` (20.0 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 651 common cases: 486.1 → 717.2 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 1.44 across 643 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0146/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0147/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Initial cheap run 48986725049 failed formatting; the correction and
explicit source union annotation passed the focused gates. No geometry
assertion changed. Ready CAD batch used four containers and 935 CLI
launches, 165.4 s elapsed. Permanent reuse was declined by the existing
inventory verifier; fresh full qualification passed (four CAD workers,
156.01–244.68 s; 249.8 s CAD batch elapsed, 37.57 s tooling, 9.89 s unit,
3.84 s source integration). Parallel timings must not be added. No
performance gain is inferred. During CI, research PR #948 was extended
with S148 dimension, S149–S150 relation and crown, and S151–S153
composition/association design reviews. These distinguish design
expectations from actual solver evidence. Productive elapsed and idle
time were not independently measured.

## Remaining limits

Public relation handles, driving dimensions, solver binding, generated
or projected member references and wider composition are subsequent
steps. S148 must separate numeric starting geometry from authored
driving expressions; the exact public and IR contract needs normal
change-first review. No catalog migration, MAIN promotion or modification
of the immutable accepted snapshot is included.
