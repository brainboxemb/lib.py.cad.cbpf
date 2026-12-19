# S143 final review — Recursive applied feature composition

Accepted 2026-12-12. Issues #946/#947, PR #952, [Change 0409](../../changes/0409-recursive-applied-feature-composition.md).

## Functional result and compatibility

Existing patterns and feature mirrors accept exact same-receiver prior
repeat results. A repeat represents generated members only; original
cuts and modifiers are selected explicitly. Independent body repetition
is still a boundary. The neutral IR and public method signatures are
unchanged. Reuse receiver offsets, feature-span planning and observed
feature identity binding.

Count-one and fully omitted repeats preserve editable history with zero
generated members. For an initially empty mirror selection require an
unchanged receiver inventory and valid feature identity. Nonempty
mirrors retain their strict changed-receiver result check.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused run 48970494068 | 1,550 unit, 475 source integration and 20 selected CAD cases passed |
| Ready run 48970953178 | 1,550 unit, 475 source integration, 539 tooling, 639 CAD cases passed |
| DEV accepted source | e954c092c76a773eaeb53037d6fe99e57e34972b (owner-policy squash) |
| Permanent run 48971424922 | Full primary and archive passed |
| Extended run 48971943231 | Passed |
| Immutable snapshot | snapshot/step0143, 2d84cfaa4088be73b267b0a28cb74a9abfd51eba |
| Exact source/snapshot tree | fad4a8be9fc9908ab37741b133c279717c34c46f |

33 additional unit cases and 14 CAD cases. Geometry cases cover all four
pattern modes, mirror-of-mirror, explicit seed inclusion, eight finished
bores, omission, saved diameter and rim edits and count growth/restoration.
Independent geometry checks and existing failure cases remain.

## Execution and deviations

First cheap runs exposed formatting errors and an obsolete negative
recursive-source test. Only the changed eligibility contract was updated;
material-only selection and independent-body rejection remain. The
initial ten geometry cases passed. A separate empty-repeat witness
exposed the legitimate unchanged-body reply that S142 did not accept;
four measured growth/restoration cases and three planning cases verified
the specific new contract. Another verification-marker formatting error
blocked the first Ready run; the corrected complete run passed.

Ready CAD workers reported 122.18–172.24 s. Permanent reuse declined
with the existing ordinary-complete-inventory restriction; fresh full
execution passed. Permanent CAD workers reported 125.94–177.88 s; unit
8.22 s, source integration 3.34 s, tooling 31.19 s. Permanent primary
ran approximately 11:58:13–12:02:28 UTC before publication. Parallel
timings must not be added. Exact productive elapsed and idle time are
not independently measured.

S144 test-first work was prepared separately. Product implementation
began only after permanent and identical-tree S143 snapshot checks.
Broader additive/multi-command groups and slot-rim references remain
separate. No test framework, stable promotion or catalog change.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S142](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0142/manifest.json) | [S143](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0143/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 196.3 | 255.0 |
| CAD phase (s) | 139.2 | 182.0 |
| CAD cases | 625 | 639 |
| CAD workers | 4 | 4 |
| CLI launches | 925 | 925 |
| Tooling (s) | 23.8 | 31.6 |
| Unit (s) | 6.0 | 8.6 |
| Source integration (s) | 2.5 | 3.6 |

Qualification was 58.7 s longer; CAD was 42.8 s longer. The CAD inventory changes by 14 cases and 0 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (17.4 s) and `test_feature_grid_omission_saved_edits[True-mixed]` (8.9 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 625 common cases: 424.2 → 573.3 summed case-seconds; 14 added identities (20.9 s), 0 removed (0.0 s). Median matched-case time ratio 1.26 across 612 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_feature_pattern` (14 cases, 20.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0142/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0143/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
