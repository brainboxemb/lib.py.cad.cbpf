# CBPF — S0137 MAIN promotion: execution retrospective

Date: 2026-12-10. All timestamps are UTC (CET = UTC+1). This report concerns release preparation and MAIN promotion, not unrelated parallel workstreams or the S0137 modeling feature review.

## Scope and outcome

Promoted S0137 from DEV to MAIN, previously S0125. The consumer-facing CHANGELOG (#908), API documentation (#846) and removal of the artificial developer workflow pilot (#916, Change 0399) were integrated before promotion. Repair PR #914 was closed without integration. The retained SolidCraft diagnostic route verifies real diagnostic artifacts without mutating product source. No new modeling step, package version change or snapshot rewrite.

The reviewed resolution #912 contained exactly the integrated DEV tree. Promotion #909 completed through the owner-authorized `/merge-resolved` policy at 20:40:26. MAIN and DEV were confirmed at `02e316728cc0a35bb02a12c6a527f342ea24436b`, tree `aaa0a8369584015d6712f8ad9927266068e87a13`, with both original permanent parents retained. S0137 immutable snapshot: `a85f37be275d3af4dd7a8292c718a80f94101e04`.

Historical CHANGELOG examples have not all been independently rerun. The maintainer accepted this documented limit in #908; no retrospective qualification campaign was required.

## Qualification and publication evidence

| Run | Outcome | Duration |
| --- | --- | ---: |
| [Initial #916](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48636098073) | Primary passed; one independent Pages test failed due to a stale pilot assertion | 229.9 s |
| [Final #916 Ready](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48638902828) | Primary and affected independent checks passed | 163.4 s |
| [Permanent DEV](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48639811851) | Fresh primary passed and published; current DEV documentation verified | 225.813 s (manifest) |
| [DEV Extended](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48640774988) | Passed | — |
| [Final resolution #912](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48641840871) | Exact-head/base primary and all affected modules passed | 163.1 s |
| Resolution history, maintenance and Pages/browser | Passed | — |
| [Permanent MAIN](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48642802972) | All five gates passed; exact promoted source evidence published | 186.855 s (manifest); 187.9 s (runner summary) |
| [MAIN Extended](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48643506373) | Passed | — |
| [MAIN History](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48643499998) | Passed | — |
| [Stable Pages](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48643494799) | Passed | — |

The first two #916 primary runs executed identical test counts. SolidCraft time fell from 151.2 s to 99.1 s, accounting for 52.1 s of the total 66.5 s difference. This indicates run-to-run performance variation, not a measured benefit from removing a separate pilot. The 120 s target was not demonstrated.

Permanent MAIN published `build/main:step0137/manifest.json` at `cd5c9e796b31cab05a45421e850eb122b8ada623`. The stable root HTML and S0137 history page were verified in `gh-pages` at `1a7d8f10b57cda04ed9a5f54438885c2d0ee61ca`, published at 20:46:44. The root reports source and qualified source `02e316728cc0a35bb02a12c6a527f342ea24436b`, latest source and qualification step0137, and the matching evidence revision. Hosting refresh was accepted at 20:46:46; the live CDN response was not independently checked. MAIN and DEV were rechecked at the identical promoted SHA.

## Execution efficiency and avoidable stops

The following are recoverable checkpoints, not invented measurements of assistant labor. A user message is not proof of when active work began, nor is the interval until the next message all CI wait. Earlier chat evidence is incomplete; the record cannot establish every stop across the entire day.

| UTC checkpoint | Work or dependency remaining | Assessment |
| --- | --- | --- |
| 17:54:54 | CHANGELOG converted; CI and historical verification remained | Early checkpoint; further maintainer guidance had interrupted the earlier request. Insufficient evidence to classify the entire stop as avoidable. |
| 17:59:43 | Historical audit started; a write was rejected | Technical obstruction to that write, not proof all independent work was blocked. |
| 18:13:12 | Reconstruction of 138 steps; exhaustive verification remained | Premature response relative to the 30-minute request; no full work duration established. |
| 18:28:56 | S0136 wording corrected; #908 not merged | Early response without a documented blocker or full work duration. |
| 18:38:09 | 45 examples over 43 steps; independent checks remained | Premature response to the 18:30 request, with no demonstrated dependency blocking all further work. |
| 19:20 | Maintainer-directed closeout of reconstructed changelog; #908 merged | Legitimate scope decision, not an avoidable stop. |
| 19:23–19:40 | Initial promotion qualification; artificial pilot failed | Unnecessary infrastructure caused rework; no product failure. The proposed #914 repair was superseded by removal. |
| 19:42 | Maintainer directed removal; only decision recorded | Avoidable: implementation could have started in the same response. |
| 20:07 | #916 opened and first Ready run started | Genuine merge gate, but reference review was incomplete. A stale Pages assertion was missed. |
| 20:11–20:20 | Initial primary completed; one Pages assertion had failed | No assistant execution between turns. Avoidable rework and delayed diagnosis; not continuous CI wait. |
| 20:21 | Pages assertion corrected; fresh qualification started | Necessary exact-head retest. Other promotion preparation could proceed independently. |
| 20:25 | #916 merged; permanent DEV qualification started | Necessary permanent evidence dependency. |
| ~20:27 | Updated resolution commit prepared but not attached | Premature response; read-only resolution qualification could have started concurrently without authorizing promotion before DEV evidence. |
| 20:29–20:35 | DEV primary and later Extended/documentation publication completed | No assistant execution between turns; next user message needed to refresh resolution. |
| 20:36–20:40 | Resolution refreshed, all checks reviewed, merge applied | No intermediate user prompt needed; actual qualification and merge policy dependencies were respected. |
| 20:40–20:46 | Permanent MAIN, History, Extended and stable Pages | Actual dependent jobs completed without another user request; verified final publication and recorded the retrospective on #909. |

Earlier infrastructure checkpoints at 16:20, 16:27 and 16:42 were also reported before the requested 30 minutes. Some awaited qualification or an explicit architecture decision, so their avoidability cannot be established from the available record. The user explicitly stopped CI-duration optimization at 16:43; this was not an avoidable stop.

Promotion #909 opened at 17:24:46 and merged at 20:40:26: 3 h 15 min 40 s elapsed. This is not active work time. The final completion request at 20:35:41 preceded verified merge by 4 min 45 s. Active work duration was not measured; no 30-minute active-work claim is made.

## Corrective actions

1. Do not introduce experimental test infrastructure without a demonstrated independent requirement. Prefer ordinary product tests and actual diagnostic evidence.
2. Before removal, inspect references across every affected module, including tests that assert workflow inventory. The missed Pages assertion caused a complete additional Ready qualification.
3. While a real gate runs, prepare independent read-only work in parallel. Do not defer implementation or evidence review merely to issue a progress response.
4. Distinguish required dependency waits, user-directed scope decisions and premature assistant turn boundaries. Record an explicit reason whenever work ends with an open approved task.
5. Keep final reports evidence-based; avoid new gates, extra qualification systems or historical rewrites for reporting. Do not attribute timing variation to a change without comparable evidence.

## Source records

- [Promotion #909 and final retrospective](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/909#issuecomment-7599968838), including the working stop log in the preceding discussion.
- [Reviewed resolution #912](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/912).
- [Pilot removal #916](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/916).
- [CHANGELOG #908](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/908).

This Markdown record consolidates the completed promotion report on DEV at the maintainer's request. It does not change the qualified source tree, historical snapshot, modeling milestone or stable source at the recorded promotion. It is an infrastructure retrospective, not a second S0137 product milestone review.
