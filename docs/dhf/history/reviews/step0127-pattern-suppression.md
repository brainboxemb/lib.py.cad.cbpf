# Step0127 — Automatic exclusive pattern-cut suppression

Accepted on DEV 2026-12-08. [Issue #626](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/626),
[PR #681](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/681), [Change 0320](../../changes/0320-automatic-sketch-pattern-suppression.md).

## Delivered contract and compatibility

One optional keyword, `auto_suppress=True`, on the existing
`Sketch.linear_pattern` operation. Count includes the seed; valid positive
initial count is still required. Later exact zero suppresses the exclusive
dependent applied cut; positive count restores it. No explicit
feature_suppress_when call, duplicated threshold, new editable parameter,
geometry splitting or Python replay. Existing manual feature switch and
default linear pattern semantics remain unchanged. Supported cases are a
final ordinary cut and eligible pre-fold sheet cut, with one exclusive
linear row; mixed sketches, chains, explicit selected profiles and other
unqualified dependencies remain excluded. Fixed positive count needs no
switch. Invalid nonzero native edits reject atomically in the tested domain.

Production SCPF comparison pinned at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
the audited existing positive pattern contract is preserved; automatic
exclusive cut suppression is an additive CBPF authoring convenience, not
claimed production parity. Reuse S119 configuration/feature-switch IR and
native rules, with zero-only conditional native count lowering. Resolve
document-level automatic switches once, forward exact ownership to local
assembly plans. No change to production Forge or pinned CAD engine.
No new public API operation; the existing linear-pattern signature is extended.

## Qualification and exact acceptance

| Gate | Run | Result |
| --- | --- | --- |
| Focused public API | 48082844624 | 1645 unit, 81 selected native passed |
| Expanded focused | 48085020336 | 1645 unit, 88 selected native and 8 owner modules passed |
| Full draft | 48085698946 | All five layers and 8 owner modules passed |
| Exact Ready on I003 | 48086546475 | All five layers passed |
| Governed merge | 48087670861 | Squash passed |
| Permanent | 48087751264 | Primary and archive passed; backend 92.2 s |

Permanent: 1645 unit, 160 integration, 535 primary native, 317 tooling
passed, two existing skips. Static and API checks passed. All six
TEST-SKPAT-AUTO identifiers passed, including multiple dependency edits,
invalid counts, separate mandatory geometry, independent folded sheet
definitions, linked instances and saved native reopening. Actual M8 rail
explicit and automatic variants match measured volumes at all eleven
sampled lengths 50–2000 mm. Source and observations of the earlier
mixed-sketch negative controls are retained in draft history and evidence,
not a permanent assertion about an engine deficiency.

Ready tested merge 38941a8a7af2b7c5089505ad19349353d636d9cd on I003
5bc1352c405a91d3201291c1756766a03074b805 and head
e599f42b10a52769531b16dfc2c62f13b85353bf.
Accepted DEV ae2c76e7bd8cf5f027098765e4ccc2a9daa7dd55.
Permanent evidence 584653e62903170f4bb7461b6d158967a5b001f4;
snapshot/step0127 656e2b6d788ceacffbd8b204d2bbda56adc2f08e.
Qualified, accepted and archive tree
61bd1f5974c51e7e1a0903bcd936b8a34180e680 verified from Git.
Archive parents S126 e600639998b8e515a7698d6ef6d576e418d7e987 and accepted
S127 source. S126 tag unchanged. Permanent artifact 16181155463.

## Iteration account

Approval 13:31 UTC; initial investigation incorrectly treated mixed
sketch-local suppression as the mandatory objective. It demonstrated the
native limitation, but the maintainer clarified at 14:19–14:22 UTC that
the requirement is automating the existing extra statement. The first
research batch ran about 12 elapsed minutes, not the requested 30.
The corrected implementation batch ran approximately 28 elapsed minutes;
elapsed time is not measured continuous labor. Avoidable scope drift and
formatter feedback cycles delayed the actual feature. Focused failures in
typing, architecture dependency inventory and local assembly projection
were repaired without weakening assertions. While CI ran, expanded the
native and real rail witnesses and reviewed the source/evidence.
Merge authorized 14:51:42; exact Ready reran because current DEV included
I003. First policy merge refused stale PR base metadata, refreshed the
existing dev base without modifying the qualified head/tree. Governed
merge 14:58:01 UTC; permanent primary passed and archive tag created
15:02:00 UTC. Approximately ten elapsed minutes from merge authorization
to archive, including necessary full qualification and polling.
Improve by starting with the existing consumer API statement and
qualification witness, using cheap formatter/type gates before native
runs, and checking live base metadata before merge.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S126](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0126/manifest.json) | [S127](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0127/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 224.8 | 146.2 |
| CAD phase (s) | 149.6 | 92.2 |
| CAD cases | 530 | 535 |
| CAD workers | 4 | 4 |
| CLI launches | 830 | 804 |
| Tooling (s) | 25.8 | 17.1 |
| Unit (s) | 10.6 | 6.5 |
| Source integration (s) | 2.9 | 1.8 |

Qualification was 78.6 s shorter; CAD was 57.4 s shorter. The CAD inventory changes by 5 cases and -26 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (14.5 s) and `test_hub75_exact_seam_loft_and_saved_edits` (8.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 529 common cases: 560.0 → 330.3 summed case-seconds; 6 added identities (14.8 s), 1 removed (9.3 s). Median matched-case time ratio 0.66 across 527 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_mounting_rail_native` (2 cases, 10.5 s); `test_automatic_pattern_native` (4 cases, 4.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0126/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0127/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Remaining scope

No MAIN promotion or consumer repin. General sketch-local suppression is
not part of accepted S127. Extended and Pages are independent; their final
outcome was not verified at the time of this review. S128 reusable planes
is a separate approved scope; no implementation in this retrospective.
