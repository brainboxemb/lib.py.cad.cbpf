# S144 final review — Multi-command feature groups

Accepted 2026-12-12. Issue #947, PR #953, [Change 0410](../../changes/0410-multi-command-feature-groups.md).

## Functional result and compatibility

Explicit feature groups retain the complete ordered command span of a
supported unnamed cylinder/cone cutter union. All four existing pattern
modes and feature mirror accept the composed cut and selected modifier.
A complete selected direct cylinder join, later cut and optional
modifiers can be repeated by rectangular pattern and feature mirror.
Partial groups, unsupported tool types and independent receivers remain
excluded. Public signatures and IR serialization are unchanged.

The existing exact span resolver and observed feature binding are
reused; no second registry or new test framework. Twelve plan cases,
four controlled response cases and seven measured geometry cases added.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused run 48973693933 | 1,566 unit, 475 source integration and 27 selected CAD cases passed |
| Ready run 48973936311 | 1,566 unit, 475 source integration, 539 tooling, 646 CAD cases passed |
| DEV accepted source | c42ce8f2511f1aede7ba1f2fbddbf3a4b3e641ab |
| Permanent run 48974374287 | Full primary and archive passed |
| Extended run 48974962968 | Passed |
| Immutable snapshot | snapshot/step0144, 081deef8448afca67cc7d386a9694abcb5dfb9a8 |
| Exact source/snapshot tree | 0db5a5c3bb18c444b11277498c582ef13ddd2164 |

Independent measured volumes, bore positions, cylinder areas, chamfer
locations, saved edits and reopen passed. Composite cutter cases retain
sharp lower rims. The controlled replies bind all three actual feature
names and reject missing or malformed members.

## Execution and deviations

Initial run rejected an unregistered primary test module; it was added
to the existing inventory. Formatting feedback was applied. A path
witness initially assumed a first-vertex start, but the engine projects
the seed onto the guide. The corrected test uses a long forward
segment containing both seed centers; independent expected displacement
remains 20 mm. No geometry tolerance or group membership assertion
changed. The additive extension is deliberately limited to the
measured complete cylinder groups, not arbitrary additive histories.

Ready CAD workers reported 110.22–147.88 s; permanent workers
146.96–195.51 s. Permanent reuse declined under the existing
ordinary-complete-inventory restriction; fresh full tests passed.
Permanent primary ran approximately 12:30:28–12:35:12 UTC before
publication. Parallel timings must not be added.

S145 was prepared test-first during permanent execution. Product work
started after the exact snapshot check. The named-cut rim extension is
a bounded step before actual catalog acceptance (proposed S146).
No MAIN promotion or catalog change. Exact productive elapsed and idle
time are not independently measured.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S143](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0143/manifest.json) | [S144](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0144/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 255.0 | 285.2 |
| CAD phase (s) | 182.0 | 200.6 |
| CAD cases | 639 | 646 |
| CAD workers | 4 | 4 |
| CLI launches | 925 | 925 |
| Tooling (s) | 31.6 | 40.1 |
| Unit (s) | 8.6 | 10.9 |
| Source integration (s) | 3.6 | 4.2 |

Qualification was 30.2 s longer; CAD was 18.6 s longer. The CAD inventory changes by 7 cases and 0 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (18.7 s) and `test_hub75_exact_seam_loft_and_saved_edits` (9.9 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 639 common cases: 594.2 → 675.9 summed case-seconds; 7 added identities (11.9 s), 0 removed (0.0 s). Median matched-case time ratio 1.17 across 635 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_feature_spans` (7 cases, 11.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0143/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0144/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
