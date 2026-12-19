# Step0125 — Stabilization and public API readability: completion review

Accepted on DEV 2026-12-08. [#654](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/654),
[PR #669](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/669),
[Change 0315](../../changes/0315-s125-milestone-recovery.md),
[Change 0304](../../changes/0304-api-reader-hierarchy.md).

## Scope and corrected milestone boundary

The premature maintenance classification of #657/#660 and S124 MAIN
promotion #662 were a process error. The maintainer directed a rollback
and a real numbered S125. Original S124 accepted source be7e40e2, permanent
evidence 804d4991 and snapshot 31622656 were not modified. Recovered stable
source eca2da508 (S121) with backup of 81cc3219. The initial regular Pages
regeneration incorrectly selected S124 from retained build/main evidence;
restore the exact pre-promotion build/main and MAIN Pages trees using
fast-forward recovery commits ca47a447 and 89282ce6, preserving their
history. Verified doc/main and gh-pages returned to S121. No DEV/test
publication tree was reverted. #668 selectively reversed only #657/#660
on DEV, retaining independent #653/#659 CI, #658/#661 homepage and S124
review. Reapplied the verified reader and consumer payloads plus #665
canonical prose under step0125. #665 closed as superseded, not separately
merged. Original S124 manifest blob and immutable tag verified unchanged.

## Delivered

API reader groups tasks and receivers: constructors are distinguished
from operations on existing geometry/components; purpose and short usage
precede full contract. Preserve reference/cheatsheet routes, canonical IDs,
verification links and history rendering. Add 11 missing drawing/presentation
summaries, 12 usage snippets, 60 parameter descriptions, and correct the
on_center example caption to “Centered on the top face”. All 11 original
executable guide blocks are byte-identical. Extend the existing reader
regression with the new prose/order and caption expectations. No new CAD
capability, public signature, neutral IR, binding, executable example,
geometry, runtime or backend change. No new framework.

Pinned production comparison 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
[compatibility inventory](../../../notes/research/production-parity-inventory-s124.md)
retains intentional gaps and stable-to-development deltas.
S121 → S125: 162 → 165 operation IDs; additive S122 flange/hem selectors
and S123 exploded view methods; S124 internal observation reuse; S125
reader/prose only. 86 root exports, 133 generated symbols and ten geometry
value types preserved. No new compatibility aliases. Do not interpret
declaration comparison as every consumer's behavioral equivalence.
The 29 conservative SolidCraft not-verified labels remain unchanged.
Actual catalog consumer status remains in the
[register](../../../notes/planning/consumer-blockers.md). Both catalog
lanes still pin S121 at the reviewed revision; native #591 confirms an
upstream visibility defect rather than a CBPF geometry fix. No workaround
or claim of consumer acceptance. Runtime/Remote adoption independent.

## Verification and release evidence

- DEV source: 543063d153e0f0b36a35adb1716dffb1efd66c16.
- Permanent evidence: ce424db66d4b28eab9bc73dcfab8711a40515d8c.
- Immutable snapshot/step0125: f18d896355a49acb9556352def06b4152e4f0c00.
- Exact qualified PR merge 7b57fc0052d19c8ea4f3e78affaaf5dc4685e0a6,
  accepted source and snapshot share tree 7b668b064fc3adb8cef174d60786c4832b0997ec.
  Archive parents are S124 snapshot 31622656 and accepted S125 source;
  archive message binds exact permanent evidence.

| Gate | Run | Result |
| --- | --- | --- |
| Recovery PR #668 | [48032614425](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48032614425) | Primary passed; Pages 48032614579 and history 48032614539 passed |
| Recovery permanent | [48033658593](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48033658593) | Passed; frozen S124 archive not rewritten |
| S125 exact ready | [48033921348](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48033921348) | 192.42 s qualification, 121.44 s backend; all four affected owner module jobs passed |
| S125 actual rendered preview | [48033921311](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48033921311) | Pages/workspace browser passed; history 48033921214 passed |
| S125 permanent | [48035562285](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48035562285) | 159.22 s qualification, 106.08 s backend; primary and archive passed |

Permanent artifact 16156033329; PR artifact 16156445371; S124 baseline
artifact 16144579513. Downloaded and independently compared all three:
1,599 unit, 149 integration, 525 native cases passed with identical
class/name/outcome inventories across S124, PR and permanent; all five
gates passed. PR/permanent tooling: 308 passed, 2 skipped; six static,
one docs, one active API contract passed. Tooling changes relative to
S124 reflect already-integrated independent CI and reader tests, not
removed geometry assertions. All 305 TEST IDs, 700 linked case records
and 165 modeling operation IDs unchanged; all 306 linked artifact
SHA256 checks valid for each bundle. 234 API example outputs and 189 IR
outputs byte-identical. S124/PR review-inventory's 1,007 contracts
identical. Generated api.json and specifications.json identical after
normalizing milestone field; PR and permanent modeling.json identical
after normalization. Only the intended prose/usage and caption fields
differ from S124. Runtime image digest unchanged. Primary native scope;
Extended is independent, not claimed executed here.

Rendered preview artifact 16156515059: all 165 unique operation anchors,
reference/cheatsheet targets and eleven usage-before-syntax checks pass.
Offline Chromium desktop/mobile inspection at 1440×900 and 390×844
for five pages each, no overall document overflow; code blocks scroll
horizontally as intended. Actual CSS inlined for offline inspection;
local HTTP attempt timed out, so interactive navigation not exercised
locally. CI workspace browser passed.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S124](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0124/manifest.json) | [S125](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0125/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 228.0 | 159.2 |
| CAD phase (s) | 150.4 | 106.1 |
| CAD cases | 525 | 525 |
| CAD workers | 4 | 4 |
| CLI launches | 821 | 821 |
| Tooling (s) | 26.6 | 16.6 |
| Unit (s) | 10.7 | 6.8 |
| Source integration (s) | 2.9 | 1.9 |

Qualification was 68.8 s shorter; CAD was 44.3 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (17.5 s) and `test_composed_cut_pattern_saved_edits` (16.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 525 common cases: 570.7 → 399.9 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.72 across 523 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0124/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0125/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

The separately qualified combined test-performance candidate later ran in 131.16 s overall, including 81.09 s CAD, with 525 CAD cases. See the [combined performance research](../../../notes/research/combined-test-performance.md) for its retained evidence and scope. This is not the same execution as the permanent manifest above.

Continuation requested 09:42 UTC. Recovery candidate opened 09:45:11,
primary finished 09:48:41, recovery permanent 09:51:18–09:56:08.
S125 PR opened 09:52:49, exact primary 09:52:53–09:56:33.
Reviewed actual rendering, evidence, consumer and contract preservation,
stable publication recovery, and prepared/qualified the new step while
independent recovery ran. Merge command at 10:02:04, accepted 10:02:21,
permanent started 10:02:34, archive verified after 10:06 UTC.
Approximately 25 elapsed minutes to archive verification, not measured
continuous active labor. No failed S125 primary/native run observed.
Avoidable rework: previous premature promotion and wrong maintenance
classification; regular stable Pages rebuild retained a later evidence
step, corrected by exact tree recovery and readback. Local preview HTTP
timeout and one connector call-count limit were recovered without changing
the candidate. Permanent verification/archive is a necessary dependency
before retrospective and promotion; no new dependent implementation began.
No causal performance improvement claimed: S124 primary 228.01 s versus
S125 PR 192.42 s and permanent 159.22 s on variable runners. PR and S124
both observed 821 CLI launches and four batch containers; 120 s fresh
qualification budget remains unmet. Independent #374/#622 retains its
own work and acceptance.

## Follow-up

Promote DEV S125 to MAIN only after this review is merged; verify exact
primary and permanent stable publication. Keep the S124 and S125 snapshots
immutable. No catalog dependency update, runtime release or package
publication in this milestone. Before future stable promotions check the
active step number, accepted snapshot and permanent evidence, completion
review and explicitly intended release scope; a qualified maintenance
commit is not a substitute for the intended numbered milestone.
