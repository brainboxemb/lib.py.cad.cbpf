# Step0120 — Native Hinge revolute relationship: completion review

Accepted 2026-12-07. [#412](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/412),
[Change 0285](../../changes/0285-native-hinge-revolute.md),
[PR #628](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/628).
All timestamps UTC; elapsed time is not measured active labor.

## Delivered and accepted

Restore named AnchorFrame and explicit revolute attachment authoring using
neutral occurrence identity, existing AssemblyPlan/Executor and typed native
joint.create/joint.inspect commands. Ground the parent and preserve the moving
child, not a fixed-pose surrogate or Python solver. Both original and linked
Hinge forms retain the 40 × 30 × 3 plate and diameter 8 × 40 cylinder, source
axis and clocking, exact 60-degree source pose, 0/60/90/180-degree motion,
clamping, geometry, identity and save/reopen. The outward bottom-rim axis
correction was necessary for the independent signed-pose oracle.
Reuse the existing assembly execution and identity contracts; production SCPF
reference 538faa7e999b5b40c111d1a7c105bbceb15c7ce5. This is bounded revolute
parity, not acceptance of all remaining #412 joint/assembly functionality.
Actual catalog adoption remains separate. #620 fixed-expression correction
is intentionally excluded from S120 product implementation.

## Verification and release evidence

- Accepted dev source: fe92281903b0824ee63eded6bce11b542b22b4f7.
- Permanent evidence: 8340232d54abcb5f8d0c8a24545092fdee0f5134.
- Immutable snapshot/step0120: be0183bf68bf922dd35adf8c407889dab0ddedc5.
  Archive commit explicitly records the accepted source and evidence above.
- No main promotion claimed.

| Gate | Run | Verified result |
| --- | --- | --- |
| Focused candidate | [47864516928](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47864516928) | 1556 unit, 129 source integration, 111 selected native, 26 composition witnesses; 96.2 s, native 40.4 s |
| Final ready exact head b50d827c / base 28b40240 | [47865212664](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47865212664) | All gates passed; 1556 unit, 129 source, 516 native, 26 composition witnesses; 203.0 s, native 109.1 s |
| Permanent qualification and archive | [47866438559](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47866438559) | 1556 unit, 129 source, 486 tooling (13 skipped), 516 primary native (137+214+165); architecture/API green; archive, agent publish and Pages request passed |
| Independent Extended | [47867655182](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47867655182) | 3 native passed, 54.51 s backend; green |

Permanent native worker elapsed times 146.13/146.56/148.98 s; 17 cases not
selected in primary. These are runner observations, not a controlled benchmark.
Pages request success is not a claim that the separate Pages deployment completed.

## Chronology and efficiency

| UTC | Event |
| --- | --- |
| 15:39:51 | PR opened |
| 16:19:05 | First focused native success |
| 16:25:27 | Policy squash to dev |
| 16:26:22 | Permanent run created |
| 16:32:10 | Permanent evidence recorded |
| 16:32:25 | Immutable archive commit |
| 16:33:26 | Permanent workflow completed |
| 16:35:04 | Independent Extended completed |

PR to first focused success: 39m14s; PR to merge: 45m36s; PR to archive:
52m34s; permanent dispatch to archive: 6m03s; permanent workflow wall time:
7m04s. Extended wall time 2m53s and independent, not a next-step dependency.
The initial design start time was not established in this review.

The [working retrospective](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/628#issuecomment-7488578366)
records 19 draft runs before focused success: 2 successful, 5 superseded or
cancelled, 12 failed. Causes:

| Cause | Runs | Prevention |
| --- | ---: | --- |
| Invalid AnchorFrame geometry contract | 2 | Review public contract and source unit witness first |
| Ruff formatting | 3 | Complete formatter/preflight before requesting native |
| Unbound linked Hinge evidence/example | 4 | Atomic example, API binding, verification metadata and test review |
| Repeated mypy grounding variable collision | 2 | Type-review changed declarations; do not retry an unresolved error |
| Native signed orientation | 1 | Independent source-frame and pose oracle |

11 of 12 failures were cheap preflight/contract errors, not native CAD
failures. Five superseded/cancelled runs and repeated failures show avoidable
iteration churn. Several pushes preceded feedback. The previous working session
reported no local checkout (github.com resolution unavailable) and no local
Ruff/mypy; remote source-only checks were therefore necessary. This explains
feedback constraints, not repeated incomplete submissions. No verified active
labor, idle, polling, or exact dependency-wait durations are available; do not
infer these by subtracting overlapping CI durations from elapsed time.

Work demonstrably done during S120: Change 0288 preparation for the actual
#620 consumer, S119 coverage audit, reusable implementation checklist,
condition/layer regression matrix and source pin investigation. No dependent
S121 code was stacked before archive. Exact time spent on each preparation
activity is not recorded. CI consolidation #625/#627/#629 was an independent
track, not a blocker to Hinge implementation.

## S121 corrective execution

Use [Change 0288](../../changes/0288-fixed-sheet-driver-expressions.md) and
the existing [checklist](../../architecture/implementation-checklist.md).
Start from accepted S120. Establish representative red regression with real
module constants, arithmetic and component binding, then implement the narrow
frontend classification, source-to-stub evidence, and batch native checks.
Avoid native runs for known cheap errors. Include example and evidence bindings
in the same reviewed work batch. Do not retry an unchanged failure. Preserve
full acceptance and consumer reference oracles; #620 stays open until actual
consumer success. Record actual activity checkpoints and distinguish CI
overlap, necessary waits and avoidable idle in the next retrospective. Do not
change shared CI policy, frozen S120, or the public API to mask the issue.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S119](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0119/manifest.json) | [S120](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0120/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 288.3 | 284.3 |
| CAD phase (s) | 155.9 | 153.4 |
| CAD cases | 514 | 516 |
| CAD workers | 3 | 3 |
| CLI launches | 802 | 806 |
| Tooling (s) | 64.4 | 64.0 |
| Unit (s) | 10.1 | 10.0 |
| Source integration (s) | 2.5 | 2.6 |

Qualification was 4.0 s shorter; CAD was 2.4 s shorter. The CAD inventory changes by 2 cases and 4 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (21.2 s) and `test_composed_cut_pattern_saved_edits` (20.9 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 514 common cases: 446.2 → 436.3 summed case-seconds; 2 added identities (1.8 s), 0 removed (0.0 s). Median matched-case time ratio 0.99 across 512 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_hinge` (2 cases, 1.8 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0119/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0120/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
