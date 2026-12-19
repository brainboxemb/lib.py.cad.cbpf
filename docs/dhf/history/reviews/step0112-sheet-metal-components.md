# Step0112 — Native sheet-metal components: completion review

Accepted 2026-12-06. [#413](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/413),
[Change 0260](../../changes/0260-sheet-metal-components.md),
[PR #580](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/580).
Times UTC. Elapsed time is not measured active labor.

## Delivered and accepted

Reuse the existing component/assembly/occurrence contracts for one
qualified linear native sheet history per definition. Preserve the active
definition and validate native body membership at creation and at the final
receiver. Allocate independent physical rule names for collisions in the
document-wide rule namespace; never rewrite another component's rule.
Retain existing standalone and mixed-root rejection contracts, direct
flat-stock cut/pattern/fold history, and linked occurrences and placement.
No public signatures or serialized IR changed. No synthetic solid sheet,
new manufacturing operation or changes to SCPF.

Native regression TEST-SC-SHEET-COMPONENT-EDIT proves two independently
owned sheets with distinct rules, three closed physical occurrences,
analytic volume and bounds, cut/pattern/fold history, count edits and
save/reopen. Pure planning, rule allocation and owner-response tests
retain the prior negative assertions.

Accepted dev source 33de6e39fa31696ad0fc1ae236025e3d97a11382; evidence
6b4ec672fc6428d3ff53919153c0321061dc9602 on build/dev. Immutable
snapshot/step0112 = 4bc0de06b12c03ae2c8dc15ee38dc4fbb94b1bd7.
Source and archive tree both 8b216f85d5c498b335907d66f64be741b4ef3b4e;
archive parents exact source and previous S111 archive 575ea086.
No main promotion claimed.

## Qualification

| Gate | Exact run | Outcome |
| --- | --- | --- |
| Focused cheap | 47690898156 / cc0786c5 | Passed |
| Focused native | 47691830212 / a0391f75 | 122 native, 64.9 s backend; feedback only |
| Full candidate | 47692256263 / a0391f75 | 1504 unit, 73 integration, 488 primary native, 164.1 s backend; docs passed |
| Permanent | 47693331559 / 33de6e39 | 1504 unit, 73 integration, 488 primary native, 168.3 s backend, 26 composition cases; docs/evidence passed |
| Extended | 47693936146 / 33de6e39 | Passed |
| Actual rail | catalog #84 / 47694150645 | Component and original STEP, native edits and reopen passed; max deviation 4.89e-10 mm |
| Actual keeper | catalog #85 / 47694164464 | Component and original STEP passed; max deviation 2.48e-10 mm |

The catalog-wide pin #87 and complete latch acceptance are separate gates.
S113 restores ordinary hole/counterbore and physical cut parity on sheet
receivers. Existing contour rolls are not a new primitive requirement.
The earlier S92/S95 parity audit missed relevant compositions despite
listing the latch. A symbol or isolated operation is not proof of
behavioral parity.

## Chronology and efficiency

| UTC | Event |
| --- | --- |
| 18:56:13 | Maintainer directs correct S112 issue after wrong workstream. |
| 19:12:18 | Implementation authorized again. |
| 19:16:42 | Draft PR #580 created. |
| 19:17:10 | First candidate CI fails Ruff formatting; avoidable. |
| 19:20–19:23 | Correct formatting, record S113 separation; cheap gates green at 19:23:13. |
| 19:30:13–19:33:45 | Focused native qualification, green. |
| 19:34:12–19:39:33 | Full candidate qualification, green. |
| 19:44:37 | Owner-authorized /merge requested after renewed maintainer direction. |
| 19:44:45 | Policy squash source commit. |
| 19:44:59–19:52:09 | Permanent qualification, publication, archive and agent workflow all succeeded. |
| 19:51:15 | Immutable archive commit; exact tree identity verified. |
| Before 19:59 | Consumer rail/keeper evidence and extended result reported. |

Restart to merge 48m32s; restart to immutable archive 55m02s; draft PR
to archive 34m33s. From full candidate success to merge request 5m04s.
The cheap green to native request interval was 7m00s. These are elapsed
intervals, not measured idle or labor. Full candidate workflow wall time
5m21s; permanent workflow 7m10s (includes publish/archive).
Active labor and overlap were not independently measured.

The original wrong issue, first formatting failure, repeated premature
interim responses requiring maintainer continuation, and delayed merge
after green qualification are preventable execution failures. The
required full and permanent native qualification are not avoidable
delays. During CI, reviewed component and rule ownership, prepared
consumer handoff and reconciled S113 source evidence and the two
remaining latch geometry gaps. Do not equate this preparation or CI
wall time with uninterrupted labor. The requested approximately
30-minute coherent active batch was not consistently achieved; earlier
reports interrupted the approved step even though work remained.

Improvements: verify assigned issue before edits; use formatting
feedback before native qualification; batch code/test/documentation
changes; move directly from focused green to full and from exact full
green to policy merge; use independent approved work during CI and
report one completed milestone or a genuine session constraint.
Expand the existing parity inventory to receiver/operation
combinations using production models/tests, not new audit tooling.
No frozen step changes, extra qualification bypass or unrelated
functional work.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S111](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0111/manifest.json) | [S112](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0112/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 260.0 | 294.7 |
| CAD phase (s) | 129.7 | 168.3 |
| CAD cases | 487 | 488 |
| CAD workers | 3 | 3 |
| CLI launches | 750 | 752 |
| Tooling (s) | 64.3 | 57.2 |
| Unit (s) | 7.8 | 10.5 |
| Source integration (s) | 1.9 | 2.4 |

Qualification was 34.6 s longer; CAD was 38.6 s longer. The CAD inventory changes by 1 cases and 2 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_composed_cut_pattern_saved_edits` (30.5 s) and `test_native_composed_seat_on_orthogonal_arms` (23.8 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 487 common cases: 370.3 → 449.5 summed case-seconds; 1 added identities (2.7 s), 0 removed (0.0 s). Median matched-case time ratio 1.18 across 486 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sheet_continuation` (1 cases, 2.7 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0111/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0112/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
