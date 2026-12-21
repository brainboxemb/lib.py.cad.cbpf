# S142 final review — Direct applied feature mirror

Accepted 2026-12-12. Issues #946/#947, PR #950, [Change 0408](../../changes/0408-direct-applied-feature-mirror.md).

## Functional result and compatibility

- `Shape.mirror(plane, source=...)` and `mirror(plane, feature=...)`
  select exact applied cuts and associated chamfers or fillets. The
  original and reflected features remain on one receiver.
- Without either selector the existing whole-body reflection retains its
  original replacement semantics. No model migration.
- FeatureMirrorIR stores the receiver, typed plane and normalized exact
  operation offsets. Reuses S141 history helpers, the common feature-span
  resolver and existing execution ledger. The SolidCraft command binds
  observed feature names and validates the exact changed receiver; no
  body copy or removal in feature mode.
- Added 34 frontend, IR and controlled-transport cases and three measured
  CAD cases. Geometry includes independent volume, bore centers, top and
  bottom rim topology, saved edits and reopen. No new test framework.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused run 48967985981 | 1,517 unit, 475 source integration and 14 selected CAD tests passed |
| Ready run 48968178980 | 1,517 unit, 475 source integration, 539 tooling and 625 SolidCraft cases passed |
| DEV accepted source | c3069116efabf775656c49ed687dda9a4aaa698b (owner-policy squash) |
| Permanent run 48968965141 | Full primary and archive passed |
| Extended run 48969372772 | Passed |
| Immutable snapshot | snapshot/step0142, 08123fb9cb9cc9c48ad0fb32ad824ee7f4315d21 |
| Exact source/snapshot tree | f0557b7898d6a54731bb8ecc755bd16180c157b6 |

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S141](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0141/manifest.json) | [S142](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0142/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 285.0 | 196.3 |
| CAD phase (s) | 201.7 | 139.2 |
| CAD cases | 622 | 625 |
| CAD workers | 4 | 4 |
| CLI launches | 924 | 925 |
| Tooling (s) | 38.2 | 23.8 |
| Unit (s) | 10.1 | 6.0 |
| Source integration (s) | 4.1 | 2.5 |

Qualification was 88.7 s shorter; CAD was 62.5 s shorter. The CAD inventory changes by 3 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (11.5 s) and `test_hub75_exact_seam_loft_and_saved_edits` (8.2 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 622 common cases: 671.7 → 421.8 summed case-seconds; 3 added identities (2.3 s), 0 removed (0.0 s). Median matched-case time ratio 0.67 across 609 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_feature_pattern` (2 cases, 1.9 s); `test_shape_patterns_native` (1 cases, 0.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0141/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0142/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

S142 cheap checks initially exposed import order, formatting, tuple typing,
two explicit same-layer architecture imports and the missing exported IR
concept mapping. All were corrected before measured geometry execution.
Two focused runs passed: six selected CAD cases including direct
hole/modifier mirrors, then fourteen including the public cutter mirror
example. The latter selected run reported 15.42 s for CAD execution.
The full Ready CAD workers reported 115.54–164.67 s. Permanent reuse
again declined the candidate as not an ordinary complete modern primary
inventory; fresh execution passed. Permanent CAD workers reported
93.70–135.98 s, tooling 23.47 s, unit 5.70 s and source integration
2.32 s. Parallel timings must not be summed. The permanent full primary
ran approximately 11:30:53 to 11:34:09 UTC before publication.

S143 design and test-first examples were prepared separately during
permanent S142 execution; product implementation began after permanent
primary and exact snapshot verification. No geometry assertion was
weakened. Exact productive elapsed and idle time are not independently
measured. Direct additive groups, recursive repeat selection and general
multi-command cutter groups were not claimed in S142. Recursive
composition is S143, broader groups S144 and integrated consumer checks
S145. Stable promotion and catalog migration are separate.
