# S0190 — Sweep, Pipe and Coil

Designers can now carry a closed section along a sketch, create
solid or hollow stock on the same kind of guide and wind a section
about Z. Existing models need no source changes.

[CR 0473](../../changes/0473-s190-profile-path.md) ·
[Issue #1190](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1190) ·
[Implementation #1192](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1192)

## Modeling result

A straight Tube needs a length and axis. A Pipe takes its centerline
from a completed sketch. The same diameter and inward wall convention
applies along a bend.

```python
from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.chain(start=(0, 0)).line_to((0, -20)).tangent_arc_to((30, -50)).finish()
tube = guide.pipe(d=2, wall=0.5)
```

This tube has a 1 mm bore. Its volume is the annular area
0.75π mm² times the length 20 + 15π mm. Omit wall for solid stock.
A closed sketch can instead supply a section to
`section.sweep(path=guide)`. The straight
[scaled example](../../../../examples/profile_sweep/model.py)
doubles both dimensions of a 4 by 2 mm rectangle over 20 mm. Integrating
the changing area gives 8 × 20 × (1 + 2 + 4) / 3 mm³.

```python
from cbpf import Coil

spring = Coil(d=40, section_d=2, pitch=8, turns=3)
```

The centerline rises 24 mm and the solid spans −1 to 25 mm in Z.
For a [custom section](../../../../examples/profile_section_coil/model.py),
a 20 mm rise at 8 mm pitch produces 2.5 turns. Both section modes
also accept height with turns. Only the two supplied quantities remain
independent. Changing either recomputes the third in the saved model.

## Ownership and limits

The public methods consume completed Sketch inputs through create_solid.
SweepIR, PipeIR and CoilIR retain the operands in Shape3DOperationIR.
The section planner binds the actual closed profiles. Pipe and round
wire require none. SolidExecutor uses the existing ordered curve
observation for guide references. The SolidCraft translator maps the
authored inputs to command fields. The existing result ledger tracks
Move without additional Pattern or Mirror rules.

The tested guides are a straight line and a line with a tangent arc.
Scale changes were measured on a straight guide. The bend is fixed.
This step makes no claim for rails, twist, arbitrary spatial paths,
other helix axes, all downstream operations, or MitCAD support.
The independent assembly regression [#1191](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1191)
remains outside the qualification of these operations.

## Acceptance

| Check | Result |
| --- | --- |
| [Direct command study #1189](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1189) | 19/19 repeated on SolidCraft 0.77.0, research branch retained separately |
| [Ready](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128124289) | `4a792449b6a63777c885606244373e99199568cf` on DEV base `1bf138bf` |
| [Permanent DEV](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128578596) | `c1e590265af5b2f2f5f32b8c838a6f507339fac3` |
| [Published evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6d0e4d8351d5aa96026d747a94eca1330f26f425/step0190) | 13 architecture, 2,799 unit, 518 integration and 1,010 SolidCraft checks passed, API validated |
| [Snapshot](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0190) | `92a397a5f3ab81240dd4ac4d8486436110cb2049` |
| Ready, DEV and archive tree | `a6073f782d58ed920dfd46c18d75f6485895797f`, zero file differences |

JUnit class and test names with multiplicities retain every S0189 case.
Two new unit tests verify invalid authoring, independent quantities and
command binding. The four backend partitions passed 245, 273, 285 and
207 cases. The 20 additions cover seven guide cases, six Coil cases,
four examples and three moved solids. Replay checks include independent
edits, restoration, an unchanged witness, curve and feature identity
and analytic volume. The four documented operations have observed
SolidCraft evidence in the published API.

[Extended](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129781526)
passed 4/4 in 56.42 s at 11:09:17 UTC. The Simple MFT fixture in
that run is not proof of the complete catalog build in #1191.

## Execution efficiency and improvement

S0190 changed 40 files, including 12 product files (+471/−8 lines).
S0189 changed 13 files and repaired two product files. The two
deliveries differ in scope. All times below are UTC on 1 January 2027.

| Time | Phase |
| --- | --- |
| 10:28:38–10:30:05 | Reverified the historical study during S0189 publication |
| 10:31:15–10:31:49 | Opened #1190 and committed the proposed contract |
| 10:33 | Recorded maintainer approval before implementing the public operations |
| 10:38:34–10:38:36 | Submitted product code and opened #1192 |
| 10:39:19 | API inventory failure, corrected before the next focused run |
| 10:41:16 and 10:43:36 | Focused runs passed 13 and then 20 public CAD cases |
| 10:44:05–10:51:22 | Full Draft, 437 s |
| 10:51:48–10:52:51 | Ready validated the complete matching evidence in 63 s |
| 10:53:08–10:54:52 | Independent module checks passed |
| 10:55:10–10:56:00 | Owner command to DEV merge |
| 10:56:16–11:03:32 | Permanent DEV, 436 s |
| 11:07:57 | Immutable archive commit |

PR opening to archive took 29 min 21 s against 68 min 26 s for
S0189. Issue creation to archive took 36 min 42 s. Elapsed delivery
improved. Earlier research and overlapping preparation helped, and
Ready reused the full draft. Permanent backend execution took 334.4 s
versus 330.5 s on S0189. This shows no engine speedup. Active work
and idle durations are unavailable.

### Interruption register

One avoidable 40 s failure occurred. The ordered public operation
inventory still described S0189. Synchronizing the four new entries
and checking the symbolic axis default locally corrected the contract.
Run the active API check before the first CAD request next time.
The second focused run added reference, example and Move coverage.
The permanent rerun was required because the merge workflow could
only bind a fresh Ready execution and Ready had reused Draft.
No qualification rule was bypassed.

There were no observed unnecessary stops. The public contract decision
overlapped the S0189 review. During focused CI we checked the production
API and worked on test coverage and the design log. During full CI we
checked the local suite and reviewed the source delta. Four delivery
dependencies remained after focused testing. These were full acceptance,
Ready and module verification, permanent DEV evidence, and archive with
Extended. Time spent waiting for these results includes runner queues.
No separate infrastructure repair was needed.

## Actions run review

Run links retain the workflow event revision, UTC creation and update
times, outcome and allocated job durations in seconds. A dash indicates
no reported runner. PR checks use the candidate head. Trusted dispatch
and listener revisions can differ from the qualified product source.
Some listener events overlap the S0189 Markdown review. The separate
S0189 verification and unrelated pattern issue activity do not count as
S0190 qualification. Skipped listeners did not qualify software.

History and agent publication ran alongside Extended. Two Pages
deployments started together, and the first was cancelled. This
Markdown review does not change the qualified source or snapshot.

| Run | Workflow / event | Revision | UTC (elapsed) | Outcome | Job, runner and elapsed |
| --- | --- | --- | --- | --- | --- |
| [53125694854](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125694854) | Draft PR #1189 / pull_request | d2942312 | 10:28:38–10:30:05 (87s) | success | qualify-read-only GitHub Actions 1000122324 84s |
| [53125842659](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125842659) | Pages: workflow_run / workflow_run | e0e84495 | 10:30:07–10:30:16 (9s) | success | reconcile-test-claim GitHub Actions 1000122329 6s |
| [53125842621](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125842621) | PR follow-up trigger / workflow_run | e0e84495 | 10:30:07–10:30:20 (13s) | success | dispatch GitHub Actions 1000122328 10s |
| [53125885173](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125885173) | Publish CBPF release / issue_comment | e0e84495 | 10:30:27–10:30:28 (1s) | skipped | — |
| [53125885706](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125885706) | Branch cleanup / issue_comment | e0e84495 | 10:30:27–10:30:28 (1s) | skipped | — |
| [53125885151](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125885151) | Merge policy / issue_comment | e0e84495 | 10:30:27–10:30:34 (7s) | skipped | — |
| [53125884646](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125884646) | PR claim change / pull_request | d2942312 | 10:30:27–10:30:28 (1s) | skipped | — |
| [53125889387](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125889387) | Pages: workflow_run / workflow_run | e0e84495 | 10:30:29–10:30:31 (2s) | skipped | — |
| [53126199267](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126199267) | Publish CBPF release / issue_comment | e0e84495 | 10:33:18–10:33:19 (1s) | skipped | — |
| [53126199258](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126199258) | Merge policy / issue_comment | e0e84495 | 10:33:18–10:33:19 (1s) | skipped | — |
| [53126199502](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126199502) | Branch cleanup / issue_comment | e0e84495 | 10:33:18–10:33:19 (1s) | skipped | — |
| [53126767669](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126767669) | Draft PR #1192 / pull_request | 45ce98a7 | 10:38:39–10:39:19 (40s) | failure | qualify-read-only GitHub Actions 1000122375 37s |
| [53126833873](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126833873) | Pages: workflow_run / workflow_run | e0e84495 | 10:39:20–10:39:32 (12s) | success | reconcile-test-claim GitHub Actions 1000122379 8s |
| [53126833871](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126833871) | PR follow-up trigger / workflow_run | e0e84495 | 10:39:20–10:39:22 (2s) | skipped | — |
| [53126835255](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126835255) | PR follow-up trigger / workflow_run | e0e84495 | 10:39:21–10:39:34 (13s) | success | dispatch GitHub Actions 1000122380 9s |
| [53126835282](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126835282) | Pages: workflow_run / workflow_run | e0e84495 | 10:39:21–10:39:42 (21s) | success | reconcile-test-claim GitHub Actions 1000122382 8s |
| [53126919109](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126919109) | Draft PR #1192 / pull_request | f9e38bcb | 10:40:11–10:41:16 (65s) | success | qualify-read-only GitHub Actions 1000122386 62s |
| [53126918986](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126918986) | PR claim change / pull_request | f9e38bcb | 10:40:11–10:40:11 (0s) | skipped | — |
| [53126923408](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126923408) | Pages: workflow_run / workflow_run | e0e84495 | 10:40:13–10:40:14 (1s) | skipped | — |
| [53126935270](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126935270) | PR follow-up trigger / workflow_dispatch | e0e84495 | 10:40:19–10:40:32 (13s) | success | dispatch GitHub Actions 1000122388 9s |
| [53127038244](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127038244) | Pages: workflow_run / workflow_run | e0e84495 | 10:41:17–10:41:36 (19s) | success | reconcile-test-claim GitHub Actions 1000122394 11s |
| [53127038211](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127038211) | PR follow-up trigger / workflow_run | e0e84495 | 10:41:17–10:41:27 (10s) | success | dispatch GitHub Actions 1000122393 7s |
| [53127132384](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127132384) | Pages: dev / workflow_dispatch | e0e84495 | 10:42:13–10:44:13 (120s) | success | generate-documents GitHub Actions 1000122399 62s, verify-publisher GitHub Actions 1000122400 12s, publish-documents GitHub Actions 1000122403 15s, render-lane GitHub Actions 1000122404 36s |
| [53127154981](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127154981) | Branch cleanup / issue_comment | e0e84495 | 10:42:26–10:42:27 (1s) | skipped | — |
| [53127154571](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127154571) | Publish CBPF release / issue_comment | e0e84495 | 10:42:26–10:42:27 (1s) | skipped | — |
| [53127154609](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127154609) | Merge policy / issue_comment | e0e84495 | 10:42:26–10:42:27 (1s) | skipped | — |
| [53127157660](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127157660) | Draft PR #1192 / pull_request | 65aaad00 | 10:42:28–10:43:36 (68s) | success | qualify-read-only GitHub Actions 1000122402 65s |
| [53127157656](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127157656) | PR claim change / pull_request | 65aaad00 | 10:42:28–10:42:29 (1s) | skipped | — |
| [53127161932](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127161932) | Pages: workflow_run / workflow_run | e0e84495 | 10:42:30–10:42:32 (2s) | skipped | — |
| [53127278075](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127278075) | PR follow-up trigger / workflow_run | e0e84495 | 10:43:38–10:43:53 (15s) | success | dispatch GitHub Actions 1000122406 12s |
| [53127277988](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127277988) | Pages: workflow_run / workflow_run | e0e84495 | 10:43:38–10:43:59 (21s) | success | reconcile-test-claim GitHub Actions 1000122405 11s |
| [53127322041](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127322041) | Publish CBPF release / issue_comment | e0e84495 | 10:44:04–10:44:15 (11s) | skipped | — |
| [53127321901](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127321901) | Merge policy / issue_comment | e0e84495 | 10:44:04–10:44:05 (1s) | skipped | — |
| [53127322355](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127322355) | Branch cleanup / issue_comment | e0e84495 | 10:44:04–10:44:05 (1s) | skipped | — |
| [53127324000](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127324000) | Draft PR #1192 / pull_request | 4a792449 | 10:44:05–10:51:22 (437s) | success | qualify-read-only GitHub Actions 1000122407 434s |
| [53127323853](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127323853) | PR claim change / pull_request | 4a792449 | 10:44:05–10:44:06 (1s) | skipped | — |
| [53127327691](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53127327691) | Pages: workflow_run / workflow_run | e0e84495 | 10:44:07–10:44:09 (2s) | skipped | — |
| [53128082651](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128082651) | PR follow-up trigger / workflow_run | e0e84495 | 10:51:23–10:51:37 (14s) | success | dispatch GitHub Actions 1000122413 11s |
| [53128082699](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128082699) | Pages: workflow_run / workflow_run | e0e84495 | 10:51:23–10:51:32 (9s) | success | reconcile-test-claim GitHub Actions 1000122414 7s |
| [53128124514](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128124514) | Merge policy / issue_comment | e0e84495 | 10:51:48–10:51:49 (1s) | skipped | — |
| [53128124447](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128124447) | Publish CBPF release / issue_comment | e0e84495 | 10:51:48–10:51:49 (1s) | skipped | — |
| [53128124289](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128124289) | Ready PR #1192 / pull_request | 4a792449 | 10:51:48–10:52:51 (63s) | success | qualify-read-only GitHub Actions 1000122417 60s |
| [53128125054](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128125054) | Branch cleanup / issue_comment | e0e84495 | 10:51:48–10:51:49 (1s) | skipped | — |
| [53128235925](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128235925) | Pages: workflow_run / workflow_run | e0e84495 | 10:52:53–10:53:25 (32s) | success | reconcile-test-claim GitHub Actions 1000122421 10s |
| [53128235916](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128235916) | PR follow-up trigger / workflow_run | e0e84495 | 10:52:53–10:53:10 (17s) | success | dispatch GitHub Actions 1000122420 15s |
| [53128262420](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128262420) | Packages after 53128124289:1 / workflow_dispatch | 1bf138bf | 10:53:08–10:54:52 (104s) | success | Select affected modules GitHub Actions 1000122422 15s, archive GitHub Actions 1000122429 21s, build GitHub Actions 1000122426 34s, pages GitHub Actions 1000122428 82s, documentation GitHub Actions 1000122425 24s, common GitHub Actions 1000122427 17s, verification GitHub Actions 1000122430 37s, merge-policy GitHub Actions 1000122431 22s |
| [53128468906](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128468906) | Merge policy / issue_comment | e0e84495 | 10:55:10–10:56:19 (69s) | success | merge GitHub Actions 1000122434 39s, qualification GitHub Actions 1000122435 10s |
| [53128469346](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128469346) | Branch cleanup / issue_comment | e0e84495 | 10:55:10–10:55:18 (8s) | skipped | — |
| [53128469064](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128469064) | Publish CBPF release / issue_comment | e0e84495 | 10:55:10–10:55:11 (1s) | skipped | — |
| [53128578596](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53128578596) | dev integration / verification / workflow_dispatch | c1e59026 | 10:56:16–11:03:32 (436s) | success | qualify-read-only GitHub Actions 1000122436 427s, dispatch-next GitHub Actions 1000122437 4s |
| [53129352622](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129352622) | PR follow-up trigger / workflow_dispatch | e0e84495 | 11:03:30–11:04:00 (30s) | success | dispatch GitHub Actions 1000122438 14s |
| [53129398859](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129398859) | Packages after 53128578596:1 / workflow_dispatch | c1e59026 | 11:03:57–11:05:15 (78s) | success | Select affected modules GitHub Actions 1000122439 12s, documentation GitHub Actions 1000122441 24s, common GitHub Actions 1000122440 20s, pages GitHub Actions 1000122442 28s, archive GitHub Actions 1000122444 18s, verification GitHub Actions 1000122445 55s, build GitHub Actions 1000122443 43s, dispatch-next GitHub Actions 1000122446 3s |
| [53129535982](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129535982) | PR follow-up trigger / workflow_dispatch | e0e84495 | 11:05:13–11:05:35 (22s) | success | dispatch GitHub Actions 1000122447 18s |
| [53129571856](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129571856) | Publish results after 53128578596:1 / workflow_dispatch | c1e59026 | 11:05:32–11:07:30 (118s) | success | publish-results GitHub Actions 1000122448 115s |
| [53129779214](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129779214) | Archive c1e590265af5b2f2f5f32b8c838a6f507339fac3 / workflow_dispatch | c1e59026 | 11:07:26–11:08:12 (46s) | success | archive-accepted GitHub Actions 1000122449 41s |
| [53129781526](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129781526) | Extended step0190 at c1e590265af5b2f2f5f32b8c838a6f507339fac3 / workflow_dispatch | c1e59026 | 11:07:27–11:09:17 (110s) | success | extended GitHub Actions 1000122450 106s |
| [53129837505](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129837505) | Independent History Update / workflow_dispatch | e0e84495 | 11:08:00–11:08:50 (50s) | success | prepare GitHub Actions 1000122451 25s, publish GitHub Actions 1000122453 20s |
| [53129853282](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129853282) | Publish agent after 53128578596:1 / workflow_dispatch | c1e59026 | 11:08:09–11:09:58 (109s) | success | publish-agent GitHub Actions 1000122452 106s |
| [53129923754](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129923754) | pages build and deployment / dynamic | e1fef7cf | 11:08:47–11:12:09 (202s) | success | build GitHub Actions 1000122455 84s, report-build-status GitHub Actions 1000122458 5s, deploy GitHub Actions 1000122459 109s |
| [53129923442](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53129923442) | pages build and deployment / dynamic | e1fef7cf | 11:08:47–11:08:50 (3s) | cancelled | — |
| [53130044983](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53130044983) | Pages: dev / workflow_dispatch | e0e84495 | 11:09:55–11:11:49 (114s) | success | generate-documents GitHub Actions 1000122457 47s, verify-publisher GitHub Actions 1000122456 13s, publish-documents GitHub Actions 1000122460 17s, render-lane GitHub Actions 1000122461 41s |
