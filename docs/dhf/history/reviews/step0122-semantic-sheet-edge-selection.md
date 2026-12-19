# Step0122 — Semantic sheet edge selection: completion review

Accepted 2026-12-07. [#595](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/595),
[Change 0292](../../changes/0292-semantic-sheet-edge-selection.md),
[PR #635](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/635).
Timestamps UTC. Elapsed time is not measured active labor.

## Delivered

Restore semantic sheet edge selection using existing Anchor and Edges
contracts. Cardinal skin/rim pairs and unions resolve against live,
body-scoped native topology. The existing named profile segment selector
supports an explicit original top/bottom skin; default both for ordinary
solids is unchanged. Preserve exact fixed XYZ requests, the existing
sheet history, feature identities and native edge names. No new selector
family or runtime API. Reuse shared normalization, neutral IR, named
profile planning and the existing SolidCraft executor. Reject ambiguous,
split, missing, curved and unsupported lineage rather than guessing.
Scope is straight surviving unsplit original closed-base contour edges;
new flange/path-flange boundaries are not claimed. Source method
docstrings for flange/hem remain narrower than the API contract; update
when next editing those methods.

The actual catalog bracket source and immutable reference STEP were
retained as independent witnesses: 120 x 60 x 2 mm blank, radius 2,
k=0.44, two 90-degree flanges, one 60-degree flange, and hem.
Nominal volume 30855.259738561967 mm³, reference bounds and bend count
independently checked. Cardinal and named forms preserve exact F2
source edge names through width/depth/thickness edits and reopen.
Overlapping separate owners and linked occurrences retain their native
body and component identities; explicit top/bottom skin cases prove
opposite direction. Actual source-to-stub replay proves exact command
and parameter identity. Pinned SolidCraft 0.57.0; production comparison
SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5. This is a bounded
extension to the CBPF selector contract, not arbitrary edge-name parity.

## Verification and release evidence

- DEV: 5964128dafd4466d9934df54b8532d75d43b7659.
- Permanent evidence: 150031f464813fa390c56053c639afde61f7851f.
- Immutable snapshot/step0122: ec5d60a159db27782e8e4af3ff18a1fd17264151.
- Independently compared accepted and archived Git tree:
  acf861d176e05039fd89fbb38b29c8cfaab205e6, identical.
- No MAIN promotion claimed.

| Gate | Run | Result |
| --- | --- | --- |
| Focused cardinal | 47890636816 | 112 native; 50.8 s backend |
| Full cardinal | 47892350117 | 1574 unit, 148 integration, 519 native; 207.8 s runner |
| Focused named | 47895517910 | 116 native; 73.9 s backend, 147.5 s runner |
| Source replay | 47896445255 | 1582 unit, 149 integration |
| Full draft | [47896867678](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47896867678) | All pass; 269.1 s runner, 131.9 s backend |
| Exact ready | [47898135656](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47898135656) | All pass; 267.7 s runner, 130.3 s max native worker |
| Permanent | [47904612416](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47904612416) | All pass; 305.0 s runner, 161.0 s max native worker, archive and agent publication succeeded |
| Extended | 47905949913 | Independent; in progress at review |

Permanent 1582 unit, 149 source integration, 523 primary native
(137+214+172; 17 not selected of 540), static/API/docs passed.
Full draft artifact 16093339260 verified against GitHub byte size
42,523,523 and SHA256
9498241a8879b33c09bc44b695c6832a1aad3a9be4793993263a8137d57e9657.
Compared JUnit/verification links against permanent S121 artifact
16085652197: 1556 -> 1582 unit, 144 -> 149 integration,
516 -> 523 native, TEST-ID 296 -> 303, passing links 677 -> 698;
no lost product cases or links. Tooling changes belong to parallel
CI ownership. Same runtime image digest. Independent saved model
readback confirms names and IDs across all seven named bracket states.
No failed native geometry run.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S121](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0121/manifest.json) | [S122](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0122/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 198.9 | 304.1 |
| CAD phase (s) | 98.5 | 165.6 |
| CAD cases | 516 | 523 |
| CAD workers | 3 | 3 |
| CLI launches | 806 | 819 |
| Tooling (s) | 49.8 | 65.6 |
| Unit (s) | 6.6 | 10.1 |
| Source integration (s) | 1.8 | 2.8 |

Qualification was 105.2 s longer; CAD was 67.1 s longer. The CAD inventory changes by 7 cases and 13 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (21.9 s) and `test_native_composed_seat_on_orthogonal_arms` (21.4 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 516 common cases: 281.4 → 446.8 summed case-seconds; 7 added identities (10.6 s), 0 removed (0.0 s). Median matched-case time ratio 1.46 across 499 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sheet_continuation` (7 cases, 10.6 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0121/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0122/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

| UTC | Event |
| --- | --- |
| 17:30:47 | S122 PR opened |
| 19:03:09 | Full draft green |
| 19:04 | Ready transition / DEV stable-lane sync observed |
| 19:09:54 | Exact current-revision ready qualification completed |
| 19:13:46 | First owner merge command posted |
| 19:15:07 | Merge workflow 47899773090 queued |
| 19:52:18 | Retry merge workflow created after exact gate/base recheck |
| 19:52:31 | Policy squash completed |
| 19:52:40 | Permanent qualification dispatched |
| 19:58:05 | Qualification runner complete |
| 19:59:05 | Immutable archive pushed |

PR to merge 2h21m44s; PR to archive 2h28m18s. Ready run completion
to merge about 42m37s, largely an observed queued merge workflow,
not native execution time; original merge run remained queued with
no jobs. Other workflows exhibited startup failures, cause not
established. Retry used the owner policy, not direct merge API.
Permanent qualification took 305.0 s runner, dispatch to archive 385 s.
Exact active labor and idle split unavailable. Do not equate elapsed
wall time with active work.

Avoidable source failures: 47884808466 invalid build request risk_reason;
47887751341, 47888488867, 47888877325, 47891506894 formatting;
47893988649 lint, 47894396822 format, 47894635005 types.
Intentional red regressions 47879993089 and 47888172520.
No local Ruff/complete checkout execution evidenced; source gates used
before native. DEV #639 advanced ancestry with identical base tree
2e44d017aef9b6ced86261d016698f4b8bde24d5 after the draft run.
Ready was marked before syncing, causing cancelled stale run
47897999960 and extra full exact run 47898135656 even though full
tree remained identical. Sync before ready; preserve exact revision
checks. Concrete unchanged-tree evidence reported to #623; no
unsupported reuse, no shared CI changes in this modeling PR.

During CI: verified saved names, compared artifacts and IDs,
coordinated catalog handoff, inspected S123 native API and existing
production tests, prepared approved Change 0297. While the merge
workflow was queued, prepared the efficient verification pilot;
actual controlled local CadQuery/OCCT comparisons completed
during permanent qualification. No dependent S123 product
implementation before S122 archive. See Change 0297 for measured
diagnostic limitations; these are not SolidCraft runtime evidence.

## Follow-up

Catalog issue #5 retains actual bracket migration and reference
qualification; library issue #595 stays open until consumer evidence
and remaining path-flange scope are resolved. Notify catalog of
accepted S122 exact pin. Extended and Pages independent.
S123 approved native exploded-view parity with a bounded verification
cost pilot; use existing APIs and simple evidence, not duplicate geometry
or a new verification framework.
