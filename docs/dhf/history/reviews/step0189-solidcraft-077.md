# S0189 — SolidCraft 0.77.0 compatibility

Existing models can retain or move either side of a split on SolidCraft
0.77.0 without changing their Python source. The upgrade from 0.74.0
uses Docker v0.3.20. No public signature, neutral geometry, tolerance
or saved-file compatibility guarantee changed.

[CR 0472](../../changes/0472-s189-solidcraft-077.md) ·
[Issue #1187](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1187) ·
[Implementation and diagnostics #1188](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1188)

## Why the same model needed a repair

A call such as `stock.split(plane, keep=Keep.POSITIVE)` selects material
by plane orientation. SolidCraft now gives the original name to the
largest piece initially. Assuming that name always meant positive caused
six retention and eight independent movement failures.

A fixed pick point also failed. After a 180° rotation and a section
edit to −3 mm, the test measured X from −3 to 10 mm and 936 mm³
instead of −10 to −3 mm and 504 mm³. One-sided trimming could not
supply both independently movable outputs.

SolidExecutor now evaluates the original owner-local plane. The result
validator classifies face picks on the two verified pieces against that
plane and rejects missing, crossed or ambiguous observations. The same
decision serves retention and independent roles. The engine retains the
roles through edits. One split, the existing owner checks, removal and
Move history suffice. Replay requires no new geometry lookup.

## Acceptance on 1 January 2027

| Evidence | Identity |
| --- | --- |
| Ready | `6fbec10348a867a446b87f04000ba0e981c2a735` |
| Permanent DEV | `026cba2b8629f5372096df6283deb4ef50bbff90` |
| [Published evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/1379cb1072834417e262dac9e030e8802e9346f0/step0189) | SolidCraft CLI 0.77.0, image SHA-256 `b6bd02a4cff087c9c0232efa3c120830ac580cbd53d1ccc973cab62c50947bd3` |
| [snapshot/step0189](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0189) | `e062dc4fc74a63790842d57aca37ffa83d65874e` |
| Identical DEV and snapshot trees | `769d54fd311d134d4bf4be2059d72e90bf2548d6` |

Comparing JUnit class and case names with S0188, including multiplicity,
found no removals. All 13 architecture, 2,797 unit, 518 integration and
990 backend checks passed. The two additions exercise either original
name assignment. The backend partitions passed 198, 221, 242 and 329
cases. API checks passed. The retained checks cover bounds, volume,
unrelated bodies, feature identity, occurrence placement, edit recovery
and reopening. MAIN promotion and package publication require a separate
decision.

**Open consumer regression.** [Issue #1191](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1191)
reports failures in Bathroom Gap Shelf and Simple MFT on S0189. The
qualification above does not establish compatibility of those assemblies.
Resolve the regression before adopting the upgrade in the catalog.

## Execution efficiency and improvement

The implementation changed 13 files, including two product files
(+101/−15 lines). S0188 needed no product repair. On 1 January UTC
the issue opened at 09:25:24, the PR at 09:26:09 and the baseline
failed at 09:31:51. The focused repair passed 23 backend cases by
09:45:52. The final draft passed at 09:57:05, Ready at 10:11:22
and module checks at 10:13:22. The owner command at 10:20:54
merged DEV at 10:21:32. Permanent checks finished at 10:29:20.
The snapshot commit at 10:34:35 puts delivery at 68 min 26 s from
PR opening, versus 36 min 44 s for S0188. Permanent backend time
rose from 221.9 to 330.5 s. Neither measure improved. Runner
variation and different investigation workloads prevent attributing
this difference to the engine.

### Interruption register

- Two intentional diagnostic failures after the baseline isolated the
  fixed-point error and checked default naming and trim alternatives.
- Three avoidable draft failures followed. The first selected an
  ineligible unit path. The second caught layer ownership, definition
  order and missing test descriptions. The third caught formatting.
  The selection was corrected, plane evaluation moved to the executor,
  and the descriptions and formatting were fixed. Check selection,
  architecture and formatting locally before requesting backend time.
- No unnecessary stop was directly observed in the resumed work.
  Activity in earlier gaps, including the 7 min 32 s from module success
  to the merge command, is unknown. Wall time cannot measure active work.
  Three required dependencies were permanent acceptance, exact archive
  and Extended completion. During delivery we repeated the independent
  S0190 probes, compared inventories and prepared the next contract.
  Archive and Extended ran concurrently.

## Actions run review

Extended passed all four selected cases in 57.51 s (1,004 deselected)
at 10:35:46 UTC. Agent and history publication use the accepted
evidence. The first Pages deployment was cancelled as a newer deployment
started. Issue-comment listeners also fired for housekeeping on other
PRs. The table retains these skipped events for completeness. They
executed no qualification. S0190 research #1189 and issue #1190 are
separate. No infrastructure repair PR was needed.

The table gives workflow event revisions, creation to last update in
UTC, and allocated job durations in seconds. PR runs use their candidate
head. Workflow dispatch and comment listeners can run trusted code from
another revision. The permanent source above identifies the product
under verification. A dash means no allocated runner was reported.
Concurrent job times must not be added to estimate delivery time.

| Run | Workflow / event | Revision | UTC (elapsed) | Outcome | Job, runner and elapsed |
| --- | --- | --- | --- | --- | --- |
| [53119142398](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53119142398) | Draft PR #1188 / pull_request | eae32c4e | 09:26:13–09:31:51 (338s) | failure | qualify-read-only GitHub Actions 1000122245 335s |
| [53119742133](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53119742133) | Pages: workflow_run / workflow_run | e0e84495 | 09:31:53–09:32:07 (14s) | success | reconcile-test-claim GitHub Actions 1000122253 11s |
| [53119742125](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53119742125) | PR follow-up trigger / workflow_run | e0e84495 | 09:31:53–09:31:54 (1s) | skipped | — |
| [53120021052](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120021052) | Draft PR #1188 / pull_request | 95e8cab6 | 09:34:29–09:35:30 (61s) | failure | qualify-read-only GitHub Actions 1000122259 57s |
| [53120021058](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120021058) | PR claim change / pull_request | 95e8cab6 | 09:34:29–09:34:30 (1s) | skipped | — |
| [53120025536](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120025536) | Pages: workflow_run / workflow_run | e0e84495 | 09:34:32–09:34:33 (1s) | skipped | — |
| [53120039007](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120039007) | Merge policy / issue_comment | e0e84495 | 09:34:40–09:34:41 (1s) | skipped | — |
| [53120039489](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120039489) | Branch cleanup / issue_comment | e0e84495 | 09:34:40–09:34:41 (1s) | skipped | — |
| [53120039063](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120039063) | Publish CBPF release / issue_comment | e0e84495 | 09:34:40–09:34:49 (9s) | skipped | — |
| [53120136204](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120136204) | Pages: workflow_run / workflow_run | e0e84495 | 09:35:32–09:35:43 (11s) | success | reconcile-test-claim GitHub Actions 1000122260 9s |
| [53120136214](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120136214) | PR follow-up trigger / workflow_run | e0e84495 | 09:35:32–09:35:32 (0s) | skipped | — |
| [53120359534](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120359534) | Draft PR #1188 / pull_request | a5c91884 | 09:37:38–09:38:37 (59s) | failure | qualify-read-only GitHub Actions 1000122266 56s |
| [53120359550](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120359550) | PR claim change / pull_request | a5c91884 | 09:37:38–09:37:39 (1s) | skipped | — |
| [53120364049](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120364049) | Pages: workflow_run / workflow_run | e0e84495 | 09:37:41–09:37:42 (1s) | skipped | — |
| [53120438774](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120438774) | Merge policy / issue_comment | e0e84495 | 09:38:24–09:38:25 (1s) | skipped | — |
| [53120438813](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120438813) | Publish CBPF release / issue_comment | e0e84495 | 09:38:24–09:38:25 (1s) | skipped | — |
| [53120439073](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120439073) | Branch cleanup / issue_comment | e0e84495 | 09:38:25–09:38:25 (0s) | skipped | — |
| [53120463171](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120463171) | Pages: workflow_run / workflow_run | e0e84495 | 09:38:39–09:38:49 (10s) | success | reconcile-test-claim GitHub Actions 1000122270 8s |
| [53120463113](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120463113) | PR follow-up trigger / workflow_run | e0e84495 | 09:38:39–09:38:40 (1s) | skipped | — |
| [53120828825](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120828825) | PR claim change / pull_request | 95b9ee23 | 09:42:12–09:42:16 (4s) | skipped | — |
| [53120828935](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120828935) | Draft PR #1188 / pull_request | 95b9ee23 | 09:42:12–09:42:32 (20s) | failure | qualify-read-only GitHub Actions 1000122271 17s |
| [53120839232](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120839232) | Pages: workflow_run / workflow_run | e0e84495 | 09:42:18–09:42:19 (1s) | skipped | — |
| [53120866389](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120866389) | Pages: workflow_run / workflow_run | e0e84495 | 09:42:34–09:42:44 (10s) | success | reconcile-test-claim GitHub Actions 1000122272 8s |
| [53120866571](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53120866571) | PR follow-up trigger / workflow_run | e0e84495 | 09:42:34–09:42:35 (1s) | skipped | — |
| [53121058039](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121058039) | Draft PR #1188 / pull_request | fa8defd7 | 09:44:29–09:45:52 (83s) | success | qualify-read-only GitHub Actions 1000122273 79s |
| [53121058037](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121058037) | PR claim change / pull_request | fa8defd7 | 09:44:29–09:44:30 (1s) | skipped | — |
| [53121062860](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121062860) | Pages: workflow_run / workflow_run | e0e84495 | 09:44:32–09:44:33 (1s) | skipped | — |
| [53121210858](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121210858) | Merge policy / issue_comment | e0e84495 | 09:45:50–09:46:01 (11s) | skipped | — |
| [53121210889](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121210889) | Publish CBPF release / issue_comment | e0e84495 | 09:45:50–09:46:01 (11s) | skipped | — |
| [53121211346](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121211346) | Branch cleanup / issue_comment | e0e84495 | 09:45:51–09:45:59 (8s) | skipped | — |
| [53121216346](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121216346) | Pages: workflow_run / workflow_run | e0e84495 | 09:45:53–09:46:03 (10s) | success | reconcile-test-claim GitHub Actions 1000122275 6s |
| [53121216299](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121216299) | PR follow-up trigger / workflow_run | e0e84495 | 09:45:53–09:46:17 (24s) | success | dispatch GitHub Actions 1000122274 10s |
| [53121326859](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121326859) | Draft PR #1188 / pull_request | 59432264 | 09:46:56–09:48:22 (86s) | failure | qualify-read-only GitHub Actions 1000122276 83s |
| [53121326861](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121326861) | PR claim change / pull_request | 59432264 | 09:46:56–09:46:56 (0s) | skipped | — |
| [53121331256](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121331256) | Pages: workflow_run / workflow_run | e0e84495 | 09:46:58–09:47:00 (2s) | skipped | — |
| [53121479898](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121479898) | Pages: workflow_run / workflow_run | e0e84495 | 09:48:23–09:48:36 (13s) | success | reconcile-test-claim GitHub Actions 1000122277 10s |
| [53121479929](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121479929) | PR follow-up trigger / workflow_run | e0e84495 | 09:48:23–09:48:24 (1s) | skipped | — |
| [53121615892](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121615892) | Draft PR #1188 / pull_request | 7bbf99d0 | 09:49:46–09:50:52 (66s) | failure | qualify-read-only GitHub Actions 1000122280 63s |
| [53121615887](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121615887) | PR claim change / pull_request | 7bbf99d0 | 09:49:46–09:49:47 (1s) | skipped | — |
| [53121620183](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121620183) | Pages: workflow_run / workflow_run | e0e84495 | 09:49:49–09:50:00 (11s) | skipped | — |
| [53121734155](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121734155) | PR follow-up trigger / workflow_run | e0e84495 | 09:50:54–09:51:01 (7s) | skipped | — |
| [53121734092](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121734092) | Pages: workflow_run / workflow_run | e0e84495 | 09:50:54–09:51:04 (10s) | success | reconcile-test-claim GitHub Actions 1000122283 7s |
| [53121784820](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121784820) | PR claim change / pull_request | 6fbec103 | 09:51:24–09:51:33 (9s) | skipped | — |
| [53121785094](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121785094) | Branch cleanup / issue_comment | e0e84495 | 09:51:24–09:51:25 (1s) | skipped | — |
| [53121784745](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121784745) | Merge policy / issue_comment | e0e84495 | 09:51:24–09:51:25 (1s) | skipped | — |
| [53121784741](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121784741) | Publish CBPF release / issue_comment | e0e84495 | 09:51:24–09:51:25 (1s) | skipped | — |
| [53121784818](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121784818) | Draft PR #1188 / pull_request | 6fbec103 | 09:51:24–09:57:05 (341s) | success | qualify-read-only GitHub Actions 1000122284 334s |
| [53121802097](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121802097) | Pages: workflow_run / workflow_run | e0e84495 | 09:51:35–09:51:36 (1s) | skipped | — |
| [53121937985](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121937985) | Branch cleanup / issue_comment | e0e84495 | 09:52:56–09:53:05 (9s) | skipped | — |
| [53121937652](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121937652) | Publish CBPF release / issue_comment | e0e84495 | 09:52:56–09:52:57 (1s) | skipped | — |
| [53121937663](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53121937663) | Merge policy / issue_comment | e0e84495 | 09:52:56–09:52:57 (1s) | skipped | — |
| [53122366590](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53122366590) | PR follow-up trigger / workflow_run | e0e84495 | 09:57:06–09:57:17 (11s) | success | dispatch GitHub Actions 1000122286 7s |
| [53122366626](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53122366626) | Pages: workflow_run / workflow_run | e0e84495 | 09:57:07–09:57:18 (11s) | success | reconcile-test-claim GitHub Actions 1000122287 8s |
| [53123062153](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123062153) | Publish CBPF release / issue_comment | e0e84495 | 10:03:44–10:03:51 (7s) | skipped | — |
| [53123062168](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123062168) | Merge policy / issue_comment | e0e84495 | 10:03:44–10:03:45 (1s) | skipped | — |
| [53123062494](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123062494) | Branch cleanup / issue_comment | e0e84495 | 10:03:44–10:03:45 (1s) | skipped | — |
| [53123062651](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123062651) | Ready PR #1188 / pull_request | 6fbec103 | 10:03:44–10:11:22 (458s) | success | qualify-read-only GitHub Actions 1000122290 454s |
| [53123273319](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123273319) | Publish CBPF release / issue_comment | e0e84495 | 10:05:41–10:05:51 (10s) | skipped | — |
| [53123273313](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123273313) | Merge policy / issue_comment | e0e84495 | 10:05:41–10:05:42 (1s) | skipped | — |
| [53123273548](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123273548) | Branch cleanup / issue_comment | e0e84495 | 10:05:41–10:05:42 (1s) | skipped | — |
| [53123279057](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123279057) | Publish CBPF release / issue_comment | e0e84495 | 10:05:45–10:05:55 (10s) | skipped | — |
| [53123279000](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123279000) | Merge policy / issue_comment | e0e84495 | 10:05:45–10:05:46 (1s) | skipped | — |
| [53123279166](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123279166) | Branch cleanup / issue_comment | e0e84495 | 10:05:45–10:05:45 (0s) | skipped | — |
| [53123287530](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123287530) | Publish CBPF release / issue_comment | e0e84495 | 10:05:49–10:05:50 (1s) | skipped | — |
| [53123287415](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123287415) | Merge policy / issue_comment | e0e84495 | 10:05:49–10:06:00 (11s) | skipped | — |
| [53123287883](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123287883) | Branch cleanup / issue_comment | e0e84495 | 10:05:49–10:05:59 (10s) | skipped | — |
| [53123294700](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123294700) | Branch cleanup / issue_comment | e0e84495 | 10:05:53–10:06:04 (11s) | skipped | — |
| [53123294086](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123294086) | Publish CBPF release / issue_comment | e0e84495 | 10:05:53–10:05:54 (1s) | skipped | — |
| [53123294107](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123294107) | Merge policy / issue_comment | e0e84495 | 10:05:53–10:05:54 (1s) | skipped | — |
| [53123301881](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123301881) | Merge policy / issue_comment | e0e84495 | 10:05:57–10:05:58 (1s) | skipped | — |
| [53123301908](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123301908) | Publish CBPF release / issue_comment | e0e84495 | 10:05:57–10:06:07 (10s) | skipped | — |
| [53123302220](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123302220) | Branch cleanup / issue_comment | e0e84495 | 10:05:58–10:05:59 (1s) | skipped | — |
| [53123308056](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123308056) | Branch cleanup / issue_comment | e0e84495 | 10:06:01–10:06:08 (7s) | skipped | — |
| [53123307681](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123307681) | Publish CBPF release / issue_comment | e0e84495 | 10:06:01–10:06:12 (11s) | skipped | — |
| [53123307678](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123307678) | Merge policy / issue_comment | e0e84495 | 10:06:01–10:06:07 (6s) | skipped | — |
| [53123315206](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123315206) | Publish CBPF release / issue_comment | e0e84495 | 10:06:05–10:06:15 (10s) | skipped | — |
| [53123315317](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123315317) | Merge policy / issue_comment | e0e84495 | 10:06:05–10:06:06 (1s) | skipped | — |
| [53123315573](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123315573) | Branch cleanup / issue_comment | e0e84495 | 10:06:05–10:06:06 (1s) | skipped | — |
| [53123331645](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123331645) | Branch cleanup / issue_comment | e0e84495 | 10:06:14–10:06:22 (8s) | skipped | — |
| [53123331355](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123331355) | Publish CBPF release / issue_comment | e0e84495 | 10:06:14–10:06:21 (7s) | skipped | — |
| [53123331349](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123331349) | Merge policy / issue_comment | e0e84495 | 10:06:14–10:06:18 (4s) | skipped | — |
| [53123338109](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123338109) | Merge policy / issue_comment | e0e84495 | 10:06:18–10:06:29 (11s) | skipped | — |
| [53123338082](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123338082) | Publish CBPF release / issue_comment | e0e84495 | 10:06:18–10:06:19 (1s) | skipped | — |
| [53123338372](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123338372) | Branch cleanup / issue_comment | e0e84495 | 10:06:18–10:06:18 (0s) | skipped | — |
| [53123345546](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123345546) | Publish CBPF release / issue_comment | e0e84495 | 10:06:22–10:06:33 (11s) | skipped | — |
| [53123345770](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123345770) | Branch cleanup / issue_comment | e0e84495 | 10:06:22–10:06:33 (11s) | skipped | — |
| [53123345503](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123345503) | Merge policy / issue_comment | e0e84495 | 10:06:22–10:06:23 (1s) | skipped | — |
| [53123350526](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123350526) | Publish CBPF release / issue_comment | e0e84495 | 10:06:25–10:06:26 (1s) | skipped | — |
| [53123350790](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123350790) | Branch cleanup / issue_comment | e0e84495 | 10:06:25–10:06:26 (1s) | skipped | — |
| [53123350517](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123350517) | Merge policy / issue_comment | e0e84495 | 10:06:25–10:06:26 (1s) | skipped | — |
| [53123454392](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123454392) | Branch cleanup / issue_comment | e0e84495 | 10:07:24–10:07:25 (1s) | skipped | — |
| [53123454030](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123454030) | Merge policy / issue_comment | e0e84495 | 10:07:24–10:07:25 (1s) | skipped | — |
| [53123454032](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123454032) | Publish CBPF release / issue_comment | e0e84495 | 10:07:24–10:07:32 (8s) | skipped | — |
| [53123456058](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123456058) | PR claim change / pull_request | d0659668 | 10:07:25–10:07:26 (1s) | skipped | — |
| [53123460528](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123460528) | Merge policy / issue_comment | e0e84495 | 10:07:28–10:07:39 (11s) | skipped | — |
| [53123460463](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123460463) | Publish CBPF release / issue_comment | e0e84495 | 10:07:28–10:07:38 (10s) | skipped | — |
| [53123460807](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123460807) | Pages: workflow_run / workflow_run | e0e84495 | 10:07:28–10:07:29 (1s) | skipped | — |
| [53123460821](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123460821) | Branch cleanup / issue_comment | e0e84495 | 10:07:28–10:07:29 (1s) | skipped | — |
| [53123462035](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123462035) | PR claim change / pull_request | 531c8b25 | 10:07:29–10:07:30 (1s) | skipped | — |
| [53123466096](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123466096) | Pages: workflow_run / workflow_run | e0e84495 | 10:07:31–10:07:32 (1s) | skipped | — |
| [53123468094](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123468094) | Publish CBPF release / issue_comment | e0e84495 | 10:07:32–10:07:39 (7s) | skipped | — |
| [53123468091](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123468091) | Merge policy / issue_comment | e0e84495 | 10:07:32–10:07:39 (7s) | skipped | — |
| [53123468408](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123468408) | Branch cleanup / issue_comment | e0e84495 | 10:07:32–10:07:33 (1s) | skipped | — |
| [53123468980](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123468980) | PR claim change / pull_request | 5d939cda | 10:07:33–10:07:34 (1s) | skipped | — |
| [53123473357](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123473357) | Pages: workflow_run / workflow_run | e0e84495 | 10:07:35–10:07:37 (2s) | skipped | — |
| [53123475797](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123475797) | Merge policy / issue_comment | e0e84495 | 10:07:37–10:07:46 (9s) | skipped | — |
| [53123475744](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123475744) | Publish CBPF release / issue_comment | e0e84495 | 10:07:37–10:07:37 (0s) | skipped | — |
| [53123476479](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123476479) | Branch cleanup / issue_comment | e0e84495 | 10:07:37–10:07:38 (1s) | skipped | — |
| [53123480885](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123480885) | Merge policy / issue_comment | e0e84495 | 10:07:40–10:07:47 (7s) | skipped | — |
| [53123480932](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123480932) | Publish CBPF release / issue_comment | e0e84495 | 10:07:40–10:07:41 (1s) | skipped | — |
| [53123481192](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123481192) | Branch cleanup / issue_comment | e0e84495 | 10:07:40–10:07:41 (1s) | skipped | — |
| [53123492543](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123492543) | Branch cleanup / issue_comment | e0e84495 | 10:07:46–10:07:47 (1s) | skipped | — |
| [53123492240](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123492240) | Merge policy / issue_comment | e0e84495 | 10:07:46–10:07:47 (1s) | skipped | — |
| [53123492251](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123492251) | Publish CBPF release / issue_comment | e0e84495 | 10:07:46–10:07:56 (10s) | skipped | — |
| [53123878346](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123878346) | PR follow-up trigger / workflow_run | e0e84495 | 10:11:23–10:11:44 (21s) | success | dispatch GitHub Actions 1000122304 17s |
| [53123878326](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123878326) | Pages: workflow_run / workflow_run | e0e84495 | 10:11:23–10:11:36 (13s) | success | reconcile-test-claim GitHub Actions 1000122305 9s |
| [53123908684](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53123908684) | Packages after 53123062651:1 / workflow_dispatch | e0e84495 | 10:11:41–10:13:22 (101s) | success | Select affected modules GitHub Actions 1000122306 17s, merge-policy GitHub Actions 1000122312 15s, pages GitHub Actions 1000122313 60s, archive GitHub Actions 1000122309 17s, verification GitHub Actions 1000122311 42s, common GitHub Actions 1000122307 19s, build GitHub Actions 1000122310 50s, documentation GitHub Actions 1000122308 25s |
| [53124899268](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53124899268) | Merge policy / issue_comment | e0e84495 | 10:20:57–10:21:49 (52s) | success | merge GitHub Actions 1000122314 40s, qualification GitHub Actions 1000122315 7s |
| [53124899860](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53124899860) | Branch cleanup / issue_comment | e0e84495 | 10:20:57–10:20:58 (1s) | skipped | — |
| [53124899282](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53124899282) | Publish CBPF release / issue_comment | e0e84495 | 10:20:57–10:21:04 (7s) | skipped | — |
| [53124987791](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53124987791) | dev integration / verification / workflow_dispatch | 026cba2b | 10:21:47–10:29:20 (453s) | success | qualify-read-only GitHub Actions 1000122316 429s, dispatch-next GitHub Actions 1000122325 7s |
| [53125760040](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125760040) | PR follow-up trigger / workflow_dispatch | e0e84495 | 10:29:18–10:29:35 (17s) | success | dispatch GitHub Actions 1000122326 14s |
| [53125784469](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125784469) | Packages after 53124987791:1 / workflow_dispatch | 026cba2b | 10:29:33–10:31:18 (105s) | success | Select affected modules GitHub Actions 1000122327 21s, common GitHub Actions 1000122331 18s, documentation GitHub Actions 1000122330 22s, archive GitHub Actions 1000122332 21s, pages GitHub Actions 1000122333 27s, verification GitHub Actions 1000122335 54s, build GitHub Actions 1000122334 40s, dispatch-next GitHub Actions 1000122336 4s |
| [53125980275](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53125980275) | PR follow-up trigger / workflow_dispatch | e0e84495 | 10:31:16–10:31:34 (18s) | success | dispatch GitHub Actions 1000122337 14s |
| [53126007530](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126007530) | Publish results after 53124987791:1 / workflow_dispatch | 026cba2b | 10:31:31–10:33:49 (138s) | success | publish-results GitHub Actions 1000122338 134s |
| [53126245064](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126245064) | Archive 026cba2b8629f5372096df6283deb4ef50bbff90 / workflow_dispatch | 026cba2b | 10:33:44–10:34:49 (65s) | success | archive-accepted GitHub Actions 1000122349 45s |
| [53126247701](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126247701) | Extended step0189 at 026cba2b8629f5372096df6283deb4ef50bbff90 / workflow_dispatch | 026cba2b | 10:33:45–10:35:46 (121s) | success | extended GitHub Actions 1000122350 118s |
| [53126343600](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126343600) | Independent History Update / workflow_dispatch | e0e84495 | 10:34:38–10:35:53 (75s) | success | prepare GitHub Actions 1000122351 24s, publish GitHub Actions 1000122353 27s |
| [53126354712](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126354712) | Publish agent after 53124987791:1 / workflow_dispatch | 026cba2b | 10:34:44–10:36:30 (106s) | success | publish-agent GitHub Actions 1000122352 103s |
| [53126474610](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126474610) | pages build and deployment / dynamic | f35cbd27 | 10:35:47–10:35:51 (4s) | cancelled | — |
| [53126544233](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126544233) | Pages: dev / workflow_dispatch | e0e84495 | 10:36:26–10:38:37 (131s) | success | generate-documents GitHub Actions 1000122358 60s, verify-publisher GitHub Actions 1000122359 16s, publish-documents GitHub Actions 1000122366 17s, render-lane GitHub Actions 1000122370 40s |

[Pages deployment 53126478061](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53126478061)
started at 10:35:49. Its build and status jobs passed. Deployment was
still pending at 10:38:53. The separate DEV Pages workflow passed.
This review changes only Markdown and leaves the snapshot intact.
