# Step0124 — Native backend simplification: completion review

Accepted 2026-12-08. [#647](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/647), [PR #648](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/648), [Change 0298](../../changes/0298-backend-topology-reuse.md), [Change 0300](../../changes/0300-api-inventory-preflight.md).

## Delivered

Reuse the exact edge-binding face response for generated operation lineage only before the same mutation and on the exact receiver. Reject foreign-body reuse. Each subsequent mutation still observes current topology; no global or cross-operation cache. Shell overlap was examined and removed from the candidate because the planner only permits named edge modifiers as generated-operation sources. Independent shell/after-mutation checks remain intact.

Extend the existing root unnamed applied pattern feature/name response path to native cylinder/cone/extrude/revolve cut or join, matching the pinned SolidCraft 0.57.0 FeatureResult schema. Preserve existing explicit configuration, suppression, component ownership and sheet-history guards. Reject invalid response identity or name; no guessing or retry through inspection. Independent test-side readback remains. No public API or runtime changes.

Integrate the independently qualified #649 / Change 0300 four exact blobs. The independent expected operation-ID list is now shared by the existing early API contract and final evidence assertion. Independently compared the original literal list with the fixture: all 165 IDs in identical order. All four blob hashes match the test-track candidate c8a0198a.

## Verification and release evidence

- DEV source: be7e40e2573c721c8b01c52f374de479cc5ca1d0.
- Permanent evidence: 804d4991ce98d9f48eb7fa03648c9f7d1e0f266b.
- Immutable snapshot/step0124: 31622656edde7c02637c65ca9988c81b047f0419.
- Qualified PR merge 08fe475b817adb8e531bf552b5afbef14266960b, accepted source and snapshot have identical Git tree d0149423a2be1d2c8900ea761e955e74dab29e21. Snapshot parents are the previous archive and accepted source. S123 tag unchanged.

| Gate | Run | Result |
| --- | --- | --- |
| Focused edge/shell | 48006768358 | 92 native, 1594 unit, 149 integration; 129.9 s runner |
| Source-only | 48007668497 | 1599 unit, 149 integration; 38.6 s runner |
| Full draft | [48007958887](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48007958887) | 215.9 s runner, 126.4 s backend, 4 workers |
| Exact ready | 48008609793 | Reused exact draft evidence, 35.6 s validation |
| Permanent | [48008933132](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48008933132) | 228.8 s runner, 150.4 s backend, evidence/archive success |

Permanent: 1599 unit, 149 integration, 525 primary native (110+161+155+99). Direct comparison of published S123 and S124 JUnit class/name inventories: zero removed or renamed cases; seven new unit cases (two edge reuse/receiver tests and five applied join response cases), identical integration and native inventories. Existing ten direct cut pattern unit cases preserved. Runtime digest unchanged; 821 observed CLI launches, four batch containers, no incomplete sessions, cleanup or preparation errors. Permanent artifact 16144579513. No MAIN promotion.

## Measured calls

Directly compared retained permanent initial session traces. Count tools/call requests, including independent verification and save/screenshot where present, excluding initialization. All ten new command sequences are subsequences of the old sequences; exactly the indicated inspection calls were removed. This comparison is command-name sequence evidence, not a byte-for-byte response or independent geometry comparison.

| Case | S123 calls | S124 calls | Removed |
| --- | ---: | ---: | --- |
| Corner bracket sharp | 28 | 25 | 3 model.faces |
| Corner bracket fillet | 33 | 29 | 4 model.faces |
| Corner bracket chamfer | 33 | 29 | 4 model.faces |
| Applied cylinder | 11 | 10 | 1 timeline.inspect |
| Applied extrude | 16 | 15 | 1 timeline.inspect |
| Applied annulus | 17 | 16 | 1 timeline.inspect |
| Applied tray annulus | 24 | 23 | 1 timeline.inspect |
| Shell face after additive pattern | 35 | 34 | 1 timeline.inspect |
| HUB75 revolve locator | 19 | 18 | 1 timeline.inspect |
| HUB75 revolve mount | 20 | 19 | 1 timeline.inspect |
| Total | 236 | 218 | 18 |

Corner bracket model.faces total 39 -> 28 (-28.2%). All ten selected traces: 18 fewer calls (-7.6%); not a whole-suite command-count or time reduction claim. Four additive tests retain one independent timeline.inspect each. No broad cache. No equivalent native face-boundary fillet replay proof; keep the explicit semantic edges. Chamfer still requires explicit edge picks. Preserve shell and join lineage, native global name refresh, mirror copy/remove and sketch-grid construction-toggle paths until native contracts independently establish equivalence. Prior S117 audit is not permission to remove defensive checks.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S123](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0123/manifest.json) | [S124](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0124/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 264.5 | 228.0 |
| CAD phase (s) | 147.3 | 150.4 |
| CAD cases | 525 | 525 |
| CAD workers | 3 | 4 |
| CLI launches | 821 | 821 |
| Tooling (s) | 53.0 | 26.6 |
| Unit (s) | 8.6 | 10.7 |
| Source integration (s) | 2.4 | 2.9 |

Qualification was 36.4 s shorter; CAD was 3.0 s longer. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (27.2 s) and `test_composed_cut_pattern_saved_edits` (25.8 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 525 common cases: 407.5 → 570.7 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 1.37 across 522 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0123/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0124/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Requested continuation 06:52 UTC. Source-only format failures 48006192991 and 48007476482 were avoidable; fixed before native. Initial speculative shell reuse discarded after planner reachability review. No failed native geometry run observed. Source/focused/full gates, exact reuse, merge, permanent evidence and immutable archive completed. During CI audited prior and current traces, pinned native schema, preserved test identities, checked CI #641 base and integrated exact #649 payload; no new modeling step, no external repository changes. Merge command 07:14:09 UTC, accepted 07:14:24, permanent runner finished 07:18:48, evidence published 07:19:29, archive verified subsequently. Approximately 28 minutes elapsed to archive verification, not measured active labor; exact active/idle split unavailable. No claim of continuous 30-minute labor.

The normal fresh qualification budget of 120 s is not achieved. S123 original permanent 265.5 s (3 workers, 147.3 s backend); subsequent independently integrated #641 S123 read-only permanent 48006087812 was 151.8 s (4 workers, 98.0 s backend). S124 draft 215.9 s and permanent 228.8 s with four workers, slower than the latter baseline despite observed inspection-call reduction. Different runners/loads; no causal speedup claim. Same-runtime paired measurements would be necessary to isolate time effects. #641 remains separately owned; #650 diagnostic not an acceptance dependency.

## Follow-up

Close #647 after this review and #649 as exact payload incorporated, not as a separate merge. Embedded export #645 parked pending actual guest-side need. Stabilization/API and release preparation remain a proposed successor, not begun in this step. Consumer catalog, Runtime and Remote adoption independent.
