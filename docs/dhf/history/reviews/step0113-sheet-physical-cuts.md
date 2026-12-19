# Step0113 — Standard physical operations on sheet metal: completion review

Accepted 2026-12-06. [#413](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/413),
[Change 0261](../../changes/0261-sheet-physical-cuts.md),
[PR #581](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/581).
Times UTC; elapsed times are not active labor measurements.

## Delivered and accepted

Restore ordinary Hole and CounterboreHole on the existing native sheet
receiver; direct finite sketch extrusion cuts and cylinder cuts can
continue before or after forming. Reuse existing neutral IR, public
operations, native lowering and component ownership. Keep exact target,
feature identity and no created/removed receiver in physical cut
transitions. No new public modeling interface or sheet-specific hole
primitive; no concrete primitive dependency in the execution engine.

Native physical-cut and contour-hole tests independently verify both
standalone and component-owned material, true underside Ø3.2/Ø4 x
0.4 mm counterbore pocket, folded sheet with direct physical cuts,
two-roll contour with ordinary through-hole, saved edits and reopen.
Native rule, bends, cutout positions/radii, volume and pocket depth
are checked. Existing S109 pattern boundary and negative arbitrary
solid Boolean tests remain. This is bounded SCPF parity restoration,
not an assertion that all face-relative through-all extrusions,
threaded/countersink holes, arbitrary joins or interleaved sheet
patterns are now qualified.

Accepted dev source da542ecdb8bf229dcaa35ea695b9ebb6873f2e4e;
permanent evidence b27df4997a4fe6e9bdcfd24414e6267a7bccac85 on build/dev.
Immutable snapshot/step0113 = ab007c5e92d1093656e3a4df6f406f38b6b51a9e.
Source and archive tree both eebdc6a47b4952e2cc9ae8d88ce34ab673ce87d9.
Archive parents S112 snapshot and exact source. No main promotion.

## Verification

| Gate | Exact run | Outcome |
| --- | --- | --- |
| Focused candidate | 47695995908 / 82432110 | 1506 unit, 73 integration; counterbore and formed cuts passed twice; contour-hole test failed because test named result but not creation receiver |
| Corrected focused | 47696643831 / a5066156 | 1506 unit, 73 integration, 96 native; backend 53.7 s; all four new native cases passed |
| Full candidate | 47697074252 / a5066156 | 1506 unit, 73 integration, 492 native; backend 151.2 s, docs passed |
| Permanent | 47697888465 / da542ecd | 1506 unit, 73 integration, 492 native; backend 130.1 s, docs/evidence and archive passed |
| Extended | 47698388447 / da542ecd | Passed |

Actual latch catalog #86 remains a separate consumer qualification.
Handoff documents authored counterbore before four folds and ordinary
hole on the straight leg of the existing contour; replace verification-only
cuts only after consumer checks pass. No changes to independent STEP
references, tolerances or consumer source by this step. S114 is separate
#175 original-inclusive pattern count and full-length boundary work.

## Chronology and efficiency

| UTC | Event |
| --- | --- |
| 19:46:01 | Change-first design after S112 merge; permanent predecessor pending |
| 19:52:09 | S112 permanent workflow completed |
| 20:01:36 | First S113 implementation commit |
| 20:04:32 | Draft PR created |
| 20:04–20:10 | Avoidable lint/format and exact import-allowlist failures; concrete engine dependency then moved to response validation |
| 20:10:52–20:13:41 | Focused candidate, cheap gates and both physical-cut cases green, contour test name mismatch |
| 20:16:48 | Correct creation receiver name in test, preserve identity checks |
| 20:16:53–20:20:26 | Corrected focused qualification green |
| 20:20:59–20:25:51 | Full candidate qualification green |
| 20:28:34 | Owner-authorized policy squash |
| 20:28:54–20:34:41 | Permanent primary, publication/archive and agent jobs passed |
| 20:33:51 | Exact immutable archive commit |
| 20:33:37–20:36:21 | Extended qualification passed independently |

Design start to archive 47m50s, including predecessor wait and
interruptions. First implementation commit to archive 32m15s;
draft PR to archive 29m19s. Full candidate workflow wall time 4m52s;
permanent workflow wall time 5m47s. Full green to squash 2m43s.
No independently measured active labor total. Initial formatting and
architecture preflight failures were preventable; so was the incorrect
test's late body name. Native geometry did not need a workaround.
Earlier premature reports and gaps required renewed maintainer prompts.
The required exact full and permanent gates are not avoidable delays.

While CI ran, reconciled actual catalog foot/spring source,
SCPF's missed sheet-Hole regression tests, current consumer acceptance
and prepared S114 source/schema research. After permanent primary and
archive, start S114 without waiting for independent extended/Pages.
The S114 research pinned native source count >=1 and direct ordinary
parameter-edit suppression rule behavior; no unaccepted dependent
implementation was stacked. Improvements: batch static preflight,
review expected receiver names before native cases, move to full gate
and merge promptly, and use CI intervals for approved independent work
rather than status-only responses. Do not equate elapsed CI time with
continuous active work.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S112](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0112/manifest.json) | [S113](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0113/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 294.7 | 232.5 |
| CAD phase (s) | 168.3 | 130.1 |
| CAD cases | 488 | 492 |
| CAD workers | 3 | 3 |
| CLI launches | 752 | 760 |
| Tooling (s) | 57.2 | 45.5 |
| Unit (s) | 10.5 | 7.5 |
| Source integration (s) | 2.4 | 1.8 |

Qualification was 62.2 s shorter; CAD was 38.2 s shorter. The CAD inventory changes by 4 cases and 8 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (22.1 s) and `test_native_composed_seat_on_orthogonal_arms` (18.8 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 488 common cases: 452.3 → 351.6 summed case-seconds; 4 added identities (5.9 s), 0 removed (0.0 s). Median matched-case time ratio 0.79 across 480 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sheet_continuation` (4 cases, 5.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0112/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0113/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
