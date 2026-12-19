# Step0121 — Fixed scalar sheet drivers: completion review

Accepted 2026-12-07. [#620](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/620),
[Change 0288](../../changes/0288-fixed-sheet-driver-expressions.md),
[PR #633](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/633).
All timestamps UTC. Elapsed time is not measured active labor.

## Delivered and accepted

S119 had accepted literal fixed numeric drivers and independent native
switches, but the actual Simple MFT source failed before CAD execution:
uppercase dimensioned constants arrive as Expression(DimensionedLiteralIR)
and arithmetic as Expression(BinaryIR). The original regression retained
the real catalog rail modules and the actual imported 1000/1000/519 mm
instance arguments and placements.

S121 changes only two product frontend files. Reuse neutral parameter
dependency traversal and the canonical length-unit resolver, evaluate only
parameter-free expressions, preserve exact editable Parameter identity and
existing numeric fixed-driver behavior. Reject parameter-dependent derived
expressions and invalid dimensions. No new operation, native API, backend
implementation, hidden parameters, configuration table or model-specific
workaround. The accepted sheet switch IR and execution path are unchanged.
Pinned production comparison: SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5;
this is a correction to CBPF's existing switch contract.

The source regression proves two definitions and three occurrences, with
two linked 1000 mm instances and one independent 519 mm instance,
40/40/21 intended openings and no artificial parameters. The independent
source-to-StubConnector regression checks exact fixed cut identity and
absence of native parameter/configuration commands in 134 protocol
exchanges. This is binding evidence, not fresh physical geometry evidence
for the complete Simple MFT. Actual catalog qualification remains
outstanding; issue #620 remains open. Do not alter the historic STEP oracle.

## Verification and release evidence

- Accepted dev source: 378aacfef98f915b5409a44dd865249019ebe2f8.
- Permanent evidence: 2b8c9329ac282cf53b0cca89448e35e714e49358.
- Immutable snapshot/step0121: 84e953381052c73319491a52aea43ddcc3c7234a.
- Independently compared Git tree SHA of accepted source and snapshot:
  62b5e650cf036275fc876e3efae62fe4a860e326, identical. Archive commit records
  the exact source and evidence above.
- No main promotion claimed.

| Gate | Run | Verified result |
| --- | --- | --- |
| Red source regression | [47873071963](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47873071963) | Failed at intended INVALID_CONFIGURATION before native; fail-fast did not run subsequent cases |
| Green source candidate | [47874863040](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47874863040) | 1556 unit and 144 integration; static/API/docs and selected tooling passed; no native CAD |
| Final ready exact head f28401f1 / base ebc36ec7 | [47875347584](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47875347584) | All gates passed; 1556 unit, 144 integration, 486 tooling (13 skipped), 516 primary native |
| Permanent qualification and archive | [47877954744](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47877954744) | Same counts, native 98.5 s, API/evidence passed; archive job and exact tree verified |
| Independent Extended | [47878846091](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47878846091) | Passed: 3 extended native cases, backend 38.9 s; runtime matches primary evidence |

Permanent native worker counts: 137 + 214 + 165, 516 passed; 17 of 533
collected cases not selected in primary. Three batch containers, 806 CLI
launches and 98.4 s native session wall time. Permanent evidence was
published and archive succeeded. Independently verified agent publication,
Pages request and Extended jobs succeeded. Actual Pages deployment was
not verified.

## Chronology and efficiency

| UTC | Event |
| --- | --- |
| 16:54:50 | Regression-first draft PR opened |
| 17:07:22 | Green source workflow started |
| 17:09:09 | Green source workflow completed |
| 17:09:43 | Final ready workflow started |
| 17:13:17 | Final ready workflow completed |
| 17:22:14 | Policy squash to dev |
| 17:22:29 | Permanent workflow dispatched |
| 17:26:37 | Permanent evidence commit |
| 17:27:04 | Immutable archive commit |

PR to merge 27m24s; PR to archive 32m14s. Source workflow wall time 107 s
(previous working checkpoint reports 88 s for the qualification itself).
Final ready workflow wall time 214 s; backend 97.9 s. Permanent dispatch
to archive 275 s. Final-ready completion to merge 537 s: this gap was not
a required native dependency wait; merge was requested after the next
session verified the successful exact head/base. No measured active
labor/idle split is available, so do not equate elapsed time with
productive work or infer precise idle by subtracting overlapping CI.

Four avoidable failed source runs plus the intentional red regression:

| Run | Cause | Prevention |
| --- | --- | --- |
| 47872289656 | Two formatter diffs in regression | Review complete formatting before push |
| 47872806906 | Invalid source-only override risk_reason | Validate request against existing selection schema |
| 47873547157 | Two formatter diffs in repair/test | Apply preflight to the entire batch |
| 47874303718 | New frontend neutral-IR dependency edges missing from architecture inventory | Review imports and explicit architecture edges together with product diff |
| 47873071963 | Intended original frontend failure | Required regression evidence, not avoidable churn |

Run 47872520340 was green but automatic draft selection omitted integration;
it did not establish the red regression. The source-only override was
subsequently corrected. No native run before green source integration;
no failed native qualification and no shared CI change. The new source
integration case count increased 129 to 144 (15 added cases). No local
checkout/formatter execution is evidenced in this work batch. The previous
session reported missing local setup; remote cheap checks were used.
The precise actual start of the design and active labor were not recorded.

Work performed while S121 qualified: issue #595 source review of the
semantic sheet selector path, production comparison and current
SolidCraft 0.57.0 saved edge-name handling; draft Change 0292 with
stage-by-stage bracket baseline, implementation checklist and clear
native-only questions. No dependent S122 product implementation before
archive. CI maintenance #630/#631 is independently owned. Coordinate
its acceptance boundary without invalidating either lane's exact primary
result. #630 subsequently merged at b0a2992b; its permanent qualification
47879796728 succeeded with archive skipped as required for maintenance. No reason to delay S122 preparation for independent Extended,
Pages or catalog adoption.

## Follow-up

Use the existing implementation checklist, including actual input
representations and source-to-stub tests when binding crosses layers.
For S122, preserve existing XYZ and solid selector meanings. Establish
the actual formed bracket topology and native saved name identity before
expanding named or cardinal selection. Do not treat successful nominal
geometry as proof of persistence. Record the real native and consumer
results separately, preserve historical snapshots, and review formatting,
request schema and dependency inventory in the same cheap preflight
batch. Do not repeat native qualification to discover known source errors.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S120](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0120/manifest.json) | [S121](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0121/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 284.3 | 198.9 |
| CAD phase (s) | 153.4 | 98.5 |
| CAD cases | 516 | 516 |
| CAD workers | 3 | 3 |
| CLI launches | 806 | 806 |
| Tooling (s) | 64.0 | 49.8 |
| Unit (s) | 10.0 | 6.6 |
| Source integration (s) | 2.6 | 1.8 |

Qualification was 85.4 s shorter; CAD was 54.9 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (12.1 s) and `test_composed_cut_pattern_saved_edits` (11.7 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 516 common cases: 438.0 → 281.4 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.69 across 499 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0120/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0121/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
