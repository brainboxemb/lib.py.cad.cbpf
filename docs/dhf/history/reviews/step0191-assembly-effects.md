# S0191 — Assembly compatibility and SolidCraft 0.79.0

The adjustable Bathroom Gap Shelf and Simple MFT assemblies can again be
built without changing their modeling source. Both failed when SolidCraft
reported an earlier component's unchanged body as changed while applying
a feature in the current component. CBPF now confirms the actual effects
of the evaluated feature before accepting the response.

[CR 0474](../../changes/0474-s191-assembly-effects.md) ·
[Issue #1191](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1191) ·
[PR #1195](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1195).

## Modeling result and limits

The existing applied rectangular pattern and sheet-base commands work in
these assemblies with original geometry, placement and saved edits. No
source migration is required. The correction does not change public
signatures or neutral IR. It does not declare arbitrary extra changes safe.

On 0.79.0, feature 114's creating response reported Bolt, Sleeve, Washer,
Locknut and Body22 as changed; its evaluated feature reported only Body22.
Feature 28's reply created Body2 and reported Box and Body1 as changed;
its evaluated feature reported only the creation. Earlier before/after
observations confirmed unchanged measurements, history and occurrence poses.
[Uncorrected 0.79 consumer run](https://github.com/brainboxemb/catalog.cad.cbpf/actions/runs/53137332011)
and [upstream #46242](https://github.com/tangency-labs/solidcraft/issues/46242).

SolidExecutor checks the two measured operation kinds and completed foreign
body names, then reads timeline.inspect for the exact feature. results.py
checks feature identity, active component, evaluation status, body inventory
and exact local effects. It retains the original response and reconciles only
omissions of already completed foreign bodies from the changed list. Existing
transition validation still applies. The earlier more complex 0.77
measurement/history approach and runtime-version handshake change were
removed. No public authoring difference compared with the pre-upgrade
SCPF modeling calls is introduced; production SCPF is not used as a
replacement for CBPF's execution path.

## Acceptance

| Check | Result |
| --- | --- |
| [Full tagged candidate](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570069) and [Ready](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142541447) | Passed, exact head `9c7686880bfd7f860c99946119afbd2904e028d2` |
| [DEV permanent](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143123315) | `f4637acbbc44f036f464c97236fd5f8be5cd607a`, 13 architecture, 2,816 unit, 518 source integration, 1,018 backend (240/256/281/241), API checks passed |
| [Archive](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144152154) | `a83e4ca6f822621cd4f6f1822def143cdcf9b485`, verified common DEV/archive tree `7d191333c0f3bf34238303275b92d15b2e799043` |
| [Extended](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144154179) | 4/4 passed, backend 44.3 s, total 69.8 s |
| [Actual assembly consumers](https://github.com/brainboxemb/catalog.cad.cbpf/actions/runs/53137981063) | Both passed on same production code and main-built 0.79 image; three shelf edits and five MFT edits |
| [Runtime release](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/53141227158) | v0.3.21, tagged digest verified by full CBPF run |

Catalog diagnostics on main-built 0.79 passed 90 of 93 unchanged variants.
Three drawing exports passed only with direct explicit ISO 7200 selection:
[#1197](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1197) remains open. The clevis
group mirror remains [#475](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/475).
No MAIN promotion or package release of CBPF is claimed.

## Execution efficiency and improvement

S0191 changed 11 files including two production files (+113 lines total,
no deleted production lines), 17 additional unit tests and eight additional
backend tests versus S0190. Final code uses the existing executor, feature
inspection and strict result validator rather than a new geometry comparison path.

| UTC 2027-01-01 | Phase |
| --- | --- |
| 11:28:40 | Define correction; S0190 accepted |
| 11:29:46–11:37:18 | Small direct probes; actual catalog observations collected in parallel |
| 11:42:19–11:46:19 | Initial 0.77 implementation and negative tests; original consumers pass |
| 11:43–11:52 | Three failed library attempts: unsupported focused selector, static/format and historical fixture checks |
| 12:03–12:23 | Owner requests newest runtime; Docker build and uncorrected 0.79 comparison. Both original failures persist, but timeline read now provides exact effects |
| 12:23:27 | Replace first approach with evaluated-feature correction |
| 12:34–12:45 | 0.79 diagnostic: separate tag/digest parser mismatch corrected; complete five-layer run passes |
| 12:56:35–13:06 | Released-tag pin, complete Draft and Ready checks |
| 13:09:57–13:15:56 | Governed merge and permanent verification |
| 13:19–13:22 | Archive, Extended and publication pass |

Elapsed from the first change commit to archive was approximately 1 h 52 min
wall time; active engineering time and idle intervals are not measured.
Permanent backend execution was 223.1 s; case count increased by eight.
S0190 introduced four modeling entry points; S0191 corrected existing
behavior and moved the runtime two versions. Longer wall time does not
establish improved delivery efficiency. The smaller final correction is
a measured design improvement over the discarded approach.

Avoidable repeats: three earlier failed library checks and one candidate
runtime parser failure; the first two required checking selection and local
format/type rules before submitting full CI, the historical fixture exposed
an avoidable compatibility cost of the first design, and the diagnostic
image required the documented separate tag/digest fields. The first merge
comment mixed explanatory text and the command, and did not trigger a merge;
a standalone /merge corrected this. Required waits included Docker image
publication and exact acceptance gates. The owner redirected runtime
upgrade and CBF work; those are scope decisions rather than CI failures.
Earlier intermediate reports required user continuation requests; exact
counts/durations of avoidable idle work are unavailable and not invented.
Useful parallel work included catalog coverage, reference capture and
SCPF tests. Improve by checking the newest runtime contract before
adding compatibility machinery, using supported focused test selectors
and carrying the next permitted consumer diagnostic through CI.

## Actions run review

Complete CBPF Actions time-window inventory returned for 11:28–13:32 UTC.
It includes comment-triggered no-ops and Pages events; those are listed
rather than counted as functional test runs. Timestamps are run start
to last update (wall time, not runner CPU time). External consumer and
infrastructure evidence is linked above. Separate CBF repair and SCPF
adoption are not S0191 tests.

| Run | Workflow / trigger | Head | UTC start–end (wall) | Outcome |
| --- | --- | --- | --- | --- |
| [53132052915](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132052915) | Branch cleanup / issue_comment | e0e84495 | 11:28:37–11:28:45 (8s) | skipped |
| [53132052730](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132052730) | Merge policy / issue_comment | e0e84495 | 11:28:37–11:28:44 (7s) | skipped |
| [53132052729](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132052729) | Publish CBPF release / issue_comment | e0e84495 | 11:28:37–11:28:38 (1s) | skipped |
| [53132181653](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132181653) | Draft PR #1195 / pull_request | b2901944 | 11:29:54–11:30:49 (55s) | success |
| [53132300713](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132300713) | PR follow-up trigger / workflow_run | e0e84495 | 11:30:50–11:31:02 (12s) | success |
| [53132300723](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132300723) | Pages: workflow_run / workflow_run | e0e84495 | 11:30:50–11:31:03 (13s) | success |
| [53133022022](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133022022) | PR claim change / pull_request | 7af9c916 | 11:37:25–11:37:26 (1s) | skipped |
| [53133022021](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133022021) | Draft PR #1195 / pull_request | 7af9c916 | 11:37:25–11:38:24 (59s) | success |
| [53133026741](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133026741) | Pages: workflow_run / workflow_run | e0e84495 | 11:37:28–11:37:29 (1s) | skipped |
| [53133125645](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133125645) | PR follow-up trigger / workflow_run | e0e84495 | 11:38:26–11:38:36 (10s) | success |
| [53133125949](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133125949) | Pages: workflow_run / workflow_run | e0e84495 | 11:38:26–11:38:37 (11s) | success |
| [53133540984](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133540984) | PR claim change / pull_request | f4b19177 | 11:42:26–11:42:27 (1s) | skipped |
| [53133541020](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133541020) | Draft PR #1195 / pull_request | f4b19177 | 11:42:26–11:43:18 (52s) | success |
| [53133545382](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133545382) | Pages: workflow_run / workflow_run | e0e84495 | 11:42:29–11:42:30 (1s) | skipped |
| [53133634488](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133634488) | PR follow-up trigger / workflow_run | e0e84495 | 11:43:20–11:43:31 (11s) | success |
| [53133634471](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133634471) | Pages: workflow_run / workflow_run | e0e84495 | 11:43:20–11:43:50 (30s) | success |
| [53133653508](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133653508) | PR claim change / pull_request | 785566ab | 11:43:31–11:43:32 (1s) | skipped |
| [53133653483](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133653483) | Draft PR #1195 / pull_request | 785566ab | 11:43:31–11:44:11 (40s) | failure |
| [53133657423](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133657423) | Pages: workflow_run / workflow_run | e0e84495 | 11:43:33–11:43:56 (23s) | skipped |
| [53133724458](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133724458) | Pages: workflow_run / workflow_run | e0e84495 | 11:44:12–11:44:24 (12s) | success |
| [53133724477](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133724477) | PR follow-up trigger / workflow_run | e0e84495 | 11:44:12–11:44:13 (1s) | skipped |
| [53133969867](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133969867) | PR claim change / pull_request | 48fa1a20 | 11:46:26–11:46:27 (1s) | skipped |
| [53133969886](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133969886) | Draft PR #1195 / pull_request | 48fa1a20 | 11:46:26–11:47:23 (57s) | failure |
| [53133974199](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133974199) | Pages: workflow_run / workflow_run | e0e84495 | 11:46:29–11:46:30 (1s) | skipped |
| [53134002595](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134002595) | Branch cleanup / issue_comment | e0e84495 | 11:46:45–11:46:46 (1s) | skipped |
| [53134002071](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134002071) | Publish CBPF release / issue_comment | e0e84495 | 11:46:45–11:46:46 (1s) | skipped |
| [53134002672](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134002672) | Merge policy / issue_comment | e0e84495 | 11:46:45–11:46:54 (9s) | skipped |
| [53134072201](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134072201) | PR follow-up trigger / workflow_run | e0e84495 | 11:47:24–11:47:25 (1s) | skipped |
| [53134072257](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134072257) | Pages: workflow_run / workflow_run | e0e84495 | 11:47:24–11:47:34 (10s) | success |
| [53134125922](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134125922) | Merge policy / issue_comment | e0e84495 | 11:47:55–11:47:56 (1s) | skipped |
| [53134125956](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134125956) | Publish CBPF release / issue_comment | e0e84495 | 11:47:55–11:47:56 (1s) | skipped |
| [53134126272](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134126272) | Branch cleanup / issue_comment | e0e84495 | 11:47:56–11:48:03 (7s) | skipped |
| [53134484106](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134484106) | PR claim change / pull_request | 6c3a4f71 | 11:51:22–11:51:23 (1s) | skipped |
| [53134484108](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134484108) | Draft PR #1195 / pull_request | 6c3a4f71 | 11:51:22–11:52:37 (75s) | failure |
| [53134488630](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134488630) | Pages: workflow_run / workflow_run | e0e84495 | 11:51:24–11:51:26 (2s) | skipped |
| [53134615508](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134615508) | Pages: workflow_run / workflow_run | e0e84495 | 11:52:38–11:53:07 (29s) | success |
| [53134615559](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134615559) | PR follow-up trigger / workflow_run | e0e84495 | 11:52:39–11:52:45 (6s) | skipped |
| [53135786797](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53135786797) | Branch cleanup / issue_comment | e0e84495 | 12:03:47–12:03:48 (1s) | skipped |
| [53135786449](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53135786449) | Merge policy / issue_comment | e0e84495 | 12:03:47–12:03:48 (1s) | skipped |
| [53135786455](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53135786455) | Publish CBPF release / issue_comment | e0e84495 | 12:03:47–12:03:48 (1s) | skipped |
| [53137586574](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137586574) | Merge policy / issue_comment | e0e84495 | 12:20:21–12:20:31 (10s) | skipped |
| [53137586506](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137586506) | Publish CBPF release / issue_comment | e0e84495 | 12:20:21–12:20:23 (2s) | skipped |
| [53137586786](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137586786) | Branch cleanup / issue_comment | e0e84495 | 12:20:22–12:20:22 (0s) | skipped |
| [53137591177](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137591177) | Branch cleanup / issue_comment | e0e84495 | 12:20:24–12:20:25 (1s) | skipped |
| [53137590812](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137590812) | Merge policy / issue_comment | e0e84495 | 12:20:24–12:20:25 (1s) | skipped |
| [53137590898](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137590898) | Publish CBPF release / issue_comment | e0e84495 | 12:20:24–12:20:34 (10s) | skipped |
| [53137938824](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137938824) | PR claim change / pull_request | e6ec309d | 12:23:33–12:23:34 (1s) | skipped |
| [53137938851](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137938851) | Draft PR #1195 / pull_request | e6ec309d | 12:23:34–12:30:47 (433s) | success |
| [53137943153](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137943153) | Pages: workflow_run / workflow_run | e0e84495 | 12:23:36–12:23:37 (1s) | skipped |
| [53138722961](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53138722961) | PR follow-up trigger / workflow_run | e0e84495 | 12:30:49–12:31:01 (12s) | success |
| [53138722987](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53138722987) | Pages: workflow_run / workflow_run | e0e84495 | 12:30:49–12:30:59 (10s) | success |
| [53139183137](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139183137) | Draft PR #1196 / pull_request | 803c41cb | 12:34:55–12:36:20 (85s) | failure |
| [53139348700](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139348700) | Pages: workflow_run / workflow_run | e0e84495 | 12:36:21–12:36:30 (9s) | success |
| [53139348682](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139348682) | PR follow-up trigger / workflow_run | e0e84495 | 12:36:21–12:36:31 (10s) | skipped |
| [53139834320](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139834320) | PR claim change / pull_request | 904d574e | 12:40:41–12:40:42 (1s) | skipped |
| [53139834219](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139834219) | Draft PR #1196 / pull_request | 904d574e | 12:40:41–12:45:38 (297s) | success |
| [53139839420](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139839420) | Pages: workflow_run / workflow_run | e0e84495 | 12:40:44–12:40:45 (1s) | skipped |
| [53140384831](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140384831) | PR follow-up trigger / workflow_run | e0e84495 | 12:45:39–12:45:48 (9s) | success |
| [53140384596](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140384596) | Pages: workflow_run / workflow_run | e0e84495 | 12:45:39–12:46:04 (25s) | success |
| [53140497305](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140497305) | Branch cleanup / issue_comment | e0e84495 | 12:46:40–12:46:41 (1s) | skipped |
| [53140496966](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140496966) | Merge policy / issue_comment | e0e84495 | 12:46:40–12:46:41 (1s) | skipped |
| [53140497074](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140497074) | Publish CBPF release / issue_comment | e0e84495 | 12:46:40–12:46:41 (1s) | skipped |
| [53141371507](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141371507) | Merge policy / issue_comment | e0e84495 | 12:54:50–12:54:52 (2s) | skipped |
| [53141371469](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141371469) | Publish CBPF release / issue_comment | e0e84495 | 12:54:50–12:54:51 (1s) | skipped |
| [53141371797](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141371797) | Branch cleanup / issue_comment | e0e84495 | 12:54:50–12:54:51 (1s) | skipped |
| [53141570359](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570359) | Branch cleanup / issue_comment | e0e84495 | 12:56:42–12:56:50 (8s) | skipped |
| [53141570069](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570069) | Draft PR #1195 / pull_request | 9c768688 | 12:56:42–13:03:39 (417s) | success |
| [53141570043](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570043) | Merge policy / issue_comment | e0e84495 | 12:56:42–12:56:44 (2s) | skipped |
| [53141570040](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570040) | Publish CBPF release / issue_comment | e0e84495 | 12:56:42–12:56:43 (1s) | skipped |
| [53141570046](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570046) | PR claim change / pull_request | 9c768688 | 12:56:42–12:56:43 (1s) | skipped |
| [53141574026](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141574026) | Pages: workflow_run / workflow_run | e0e84495 | 12:56:45–12:56:53 (8s) | skipped |
| [53142340646](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142340646) | PR follow-up trigger / workflow_run | e0e84495 | 13:03:41–13:03:54 (13s) | success |
| [53142340627](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142340627) | Pages: workflow_run / workflow_run | e0e84495 | 13:03:41–13:03:54 (13s) | success |
| [53142541447](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142541447) | Ready PR #1195 / pull_request | 9c768688 | 13:05:26–13:06:17 (51s) | success |
| [53142641041](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142641041) | Pages: workflow_run / workflow_run | e0e84495 | 13:06:18–13:06:31 (13s) | success |
| [53142640935](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142640935) | PR follow-up trigger / workflow_run | e0e84495 | 13:06:18–13:06:38 (20s) | success |
| [53142670923](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142670923) | Packages after 53142541447:1 / workflow_dispatch | 8fcc1af1 | 13:06:35–13:08:09 (94s) | success |
| [53142712044](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142712044) | Branch cleanup / issue_comment | e0e84495 | 13:06:58–13:07:06 (8s) | skipped |
| [53142711915](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142711915) | Publish CBPF release / issue_comment | e0e84495 | 13:06:58–13:07:07 (9s) | skipped |
| [53142711687](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142711687) | Merge policy / issue_comment | e0e84495 | 13:06:58–13:06:59 (1s) | skipped |
| [53142784725](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142784725) | Publish CBPF release / issue_comment | e0e84495 | 13:07:35–13:07:37 (2s) | skipped |
| [53142785017](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142785017) | Merge policy / issue_comment | e0e84495 | 13:07:36–13:07:37 (1s) | skipped |
| [53142785231](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142785231) | Branch cleanup / issue_comment | e0e84495 | 13:07:36–13:07:46 (10s) | skipped |
| [53142835446](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142835446) | Publish CBPF release / issue_comment | e0e84495 | 13:08:04–13:08:04 (0s) | skipped |
| [53142835821](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142835821) | Branch cleanup / issue_comment | e0e84495 | 13:08:04–13:08:13 (9s) | skipped |
| [53142835580](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142835580) | Merge policy / issue_comment | e0e84495 | 13:08:04–13:08:14 (10s) | skipped |
| [53142837950](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142837950) | PR claim change / pull_request | 904d574e | 13:08:05–13:08:11 (6s) | skipped |
| [53142853460](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142853460) | Pages: workflow_run / workflow_run | e0e84495 | 13:08:13–13:08:15 (2s) | skipped |
| [53143041417](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143041417) | Branch cleanup / issue_comment | e0e84495 | 13:09:57–13:09:58 (1s) | skipped |
| [53143041039](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143041039) | Publish CBPF release / issue_comment | e0e84495 | 13:09:57–13:09:58 (1s) | skipped |
| [53143041353](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143041353) | Merge policy / issue_comment | e0e84495 | 13:09:57–13:10:40 (43s) | success |
| [53143123315](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143123315) | dev integration / verification / workflow_dispatch | f4637acb | 13:10:38–13:16:08 (330s) | success |
| [53143746379](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143746379) | PR follow-up trigger / workflow_dispatch | e0e84495 | 13:16:05–13:16:27 (22s) | success |
| [53143781931](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143781931) | Packages after 53143123315:1 / workflow_dispatch | f4637acb | 13:16:24–13:17:35 (71s) | success |
| [53143904546](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143904546) | PR follow-up trigger / workflow_dispatch | e0e84495 | 13:17:32–13:17:56 (24s) | success |
| [53143940054](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143940054) | Publish results after 53143123315:1 / workflow_dispatch | f4637acb | 13:17:53–13:19:55 (122s) | success |
| [53144152154](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144152154) | Archive f4637acbbc44f036f464c97236fd5f8be5cd607a / workflow_dispatch | f4637acb | 13:19:51–13:20:30 (39s) | success |
| [53144154179](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144154179) | Extended step0191 at f4637acbbc44f036f464c97236fd5f8be5cd607a / workflow_dispatch | f4637acb | 13:19:52–13:21:25 (93s) | success |
| [53144215836](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144215836) | Independent History Update / workflow_dispatch | e0e84495 | 13:20:22–13:21:23 (61s) | success |
| [53144227892](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144227892) | Publish agent after 53143123315:1 / workflow_dispatch | f4637acb | 13:20:27–13:22:09 (102s) | success |
| [53144326701](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144326701) | pages build and deployment / dynamic | 73385a83 | 13:21:19–13:21:22 (3s) | cancelled |
| [53144326962](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144326962) | pages build and deployment / dynamic | 73385a83 | 13:21:19–13:24:40 (201s) | success |
| [53144412800](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144412800) | Pages: dev / workflow_dispatch | e0e84495 | 13:22:06–13:24:20 (134s) | success |

### Allocated jobs

| Run | Job, runner, elapsed, result |
| --- | --- |
| [53132181653](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132181653) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53132300713](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132300713) | dispatch — runner not reported, not available, success |
| [53132300723](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53132300723) | reconcile-test-claim — runner not reported, not available, success; preview-context — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped |
| [53133022021](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133022021) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53133125645](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133125645) | dispatch — runner not reported, not available, success |
| [53133125949](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133125949) | reconcile-test-claim — runner not reported, not available, success; generate-documents — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped |
| [53133541020](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133541020) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53133634488](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133634488) | dispatch — runner not reported, not available, success |
| [53133634471](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133634471) | reconcile-test-claim — runner not reported, not available, success; generate-documents — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped |
| [53133653483](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133653483) | qualify-read-only — runner not reported, not available, failure; dispatch-next — runner not reported, not available, skipped |
| [53133724458](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133724458) | reconcile-test-claim — runner not reported, not available, success; verify-publisher — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped |
| [53133969886](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53133969886) | qualify-read-only — runner not reported, not available, failure; dispatch-next — runner not reported, not available, skipped |
| [53134072257](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134072257) | reconcile-test-claim — runner not reported, not available, success; preview-context — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped |
| [53134484108](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134484108) | qualify-read-only — runner not reported, not available, failure; dispatch-next — runner not reported, not available, skipped |
| [53134615508](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53134615508) | reconcile-test-claim — runner not reported, not available, success; prepare-test — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped |
| [53137938851](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53137938851) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53138722961](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53138722961) | dispatch — runner not reported, not available, success |
| [53138722987](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53138722987) | reconcile-test-claim — runner not reported, not available, success; preview-context — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped |
| [53139183137](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139183137) | qualify-read-only — runner not reported, not available, failure; dispatch-next — runner not reported, not available, skipped |
| [53139348700](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139348700) | reconcile-test-claim — runner not reported, not available, success; prepare-test — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped |
| [53139834219](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53139834219) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53140384831](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140384831) | dispatch — runner not reported, not available, success |
| [53140384596](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53140384596) | reconcile-test-claim — runner not reported, not available, success; render-test — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; generate-documents — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped |
| [53141570069](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53141570069) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53142340646](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142340646) | dispatch — runner not reported, not available, success |
| [53142340627](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142340627) | reconcile-test-claim — runner not reported, not available, success; generate-documents — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped |
| [53142541447](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142541447) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53142641041](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142641041) | reconcile-test-claim — runner not reported, not available, success; generate-documents — runner not reported, not available, skipped; verify-current-templates — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; verify-publisher — runner not reported, not available, skipped; render-lane — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; publish-documents — runner not reported, not available, skipped; publish-lane — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped |
| [53142640935](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142640935) | dispatch — runner not reported, not available, success |
| [53142670923](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53142670923) | Select affected modules — runner not reported, not available, success; build — runner not reported, not available, success; documentation — runner not reported, not available, success; archive — runner not reported, not available, success; merge-policy — runner not reported, not available, success; pages — runner not reported, not available, success; verification — runner not reported, not available, success; common — runner not reported, not available, success; dispatch-next — runner not reported, not available, skipped |
| [53143041353](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143041353) | merge — runner not reported, not available, success; parse-dispatch — runner not reported, not available, skipped; dispatch — runner not reported, not available, skipped; qualification — runner not reported, not available, success |
| [53143123315](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143123315) | qualify-read-only — runner not reported, not available, success; dispatch-next — runner not reported, not available, success |
| [53143746379](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143746379) | dispatch — runner not reported, not available, success |
| [53143781931](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143781931) | Select affected modules — runner not reported, not available, success; build — runner not reported, not available, success; common — runner not reported, not available, success; documentation — runner not reported, not available, success; verification — runner not reported, not available, success; pages — runner not reported, not available, success; archive — runner not reported, not available, success; dispatch-next — runner not reported, not available, success |
| [53143904546](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143904546) | dispatch — runner not reported, not available, success |
| [53143940054](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53143940054) | publish-results — runner not reported, not available, success |
| [53144152154](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144152154) | archive-accepted — runner not reported, not available, success |
| [53144154179](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144154179) | extended — runner not reported, not available, success |
| [53144215836](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144215836) | prepare — runner not reported, not available, success; bootstrap — runner not reported, not available, skipped; verify-history — runner not reported, not available, skipped; publish — runner not reported, not available, success |
| [53144227892](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144227892) | publish-agent — runner not reported, not available, success |
| [53144326962](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144326962) | build — runner not reported, not available, success; deploy — runner not reported, not available, success; report-build-status — runner not reported, not available, success |
| [53144412800](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53144412800) | generate-documents — runner not reported, not available, success; verify-publisher — runner not reported, not available, success; verify-current-templates — runner not reported, not available, skipped; preview-context — runner not reported, not available, skipped; prepare-test — runner not reported, not available, skipped; render-test — runner not reported, not available, skipped; reconcile-test-claim — runner not reported, not available, skipped; render-preview — runner not reported, not available, skipped; verify-workspace-browser — runner not reported, not available, skipped; publish-test — runner not reported, not available, skipped; publish-documents — runner not reported, not available, success; render-lane — runner not reported, not available, success; publish-lane — runner not reported, not available, skipped |
