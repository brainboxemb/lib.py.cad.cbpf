# I011–I013 — Combined frontend test ownership

Accepted on DEV on 2026-12-09. Issues #723, #726, #728; integration [PR #724](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/724), independent witnesses #727 and #729. Changes 0336–0339, parent #374 T09. No modeling step advancement.

## Result and engineering significance

Three disjoint migrations were combined into one full acceptance cycle, retaining the existing cases and their contracts. The 228.27 s Ready and 34.18 s validation prove evidence reuse, not acceleration of a fresh test suite. No counterfactual duration for the two avoided cycles was measured.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

| Change | Functions moved | Existing cases moved | VER owner corrections |
| --- | ---: | ---: | ---: |
| I011 parameter authoring | 11 | 11 | 0 |
| I012 pattern validation | 15 | 38 | 13 |
| I013 Hole and presentation | 9 | 27 | 15 |
| Total | 35 | 76 | 28 |

All original function blocks, decorators, parameter values and assertions compare exactly after the new descriptions and formatting. Retained mixed source/translator functions remain in their original files. All TEST/VER identities, criteria and relationships are unchanged. Of the 28 owner-only corrections from unit.legacy to unit.frontend, six reconcile the already accepted I010 component presentation tests. No production, functional specification, test selection, runtime, workflow or historical changes.

The independent payloads were 10, 8 and 7 physical paths, plus Change 0339. Their whole-tree union was verified (1776 entries, zero unexpected changes). After permanent S131 acceptance and its retrospective, exact DEV 1ea797df was refreshed: 26 candidate paths disjoint from all 64 intervening S131 paths; all retained, final tree 850e472b3d21ef5b45240644d572ab75fdd52761, 1781 entries. S131's new 12 unit cases and one new primary CAD case are part of the accepted comparison, not treated as migration differences.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| I011 independent draft | 48251035276 | Passed, 19.44 s |
| I012 independent draft | 48253944118 | Passed, 17.15 s; affected modules green |
| I013 independent draft | 48255074348 | Passed, 23.97 s; affected modules green |
| Combined draft before S131 | 48255812701 | Passed, 22.19 s; affected modules green |
| Refreshed combined draft | 48259113466 | Passed, 18.86 s; affected modules green |
| Exact full Ready | 48259351690 | Passed all five layers, 228.27 s |
| Permanent DEV and agent | 48260295882 | Adoption passed, 34.18 s validation; zero repeated tests |
| Extended | 48260581140 | Three cases passed, 558 omitted, 82.27 s |
| DEV Pages | 48260738503 | Documents, renderer audit and publication passed |

Original draft artifacts 16258940707, 16259682424, 16260742356 and combined 16260138115 preserved. Refreshed draft artifact 16262595955 compared against actual permanent S131 artifact 16261229274. Full Ready 16261768121 and permanent 16263340476 compared separately against that accepted S131. S131 Ready and permanent JUnit sets also match; no older S130 evidence substituted.

Ready head b703f19a3fc7a5177c39b0e80339e0dacb689b49, tested merge 46bccf00516fe877c3775dc8cd910cf4dbc206ca, owner-policy squash 60572962901f700b1a7559ec618496e09c523464. Both execution and accepted source have tree 850e472b3d21ef5b45240644d572ab75fdd52761.

| Measure | Accepted S131 | Accepted combined |
| --- | ---: | ---: |
| Unit passed | 1668 | 1668 |
| Source integration passed | 164 | 164 |
| SolidCraft integration passed | 544 | 544 |
| Tooling passed | 392 | 392 |
| Tooling skipped | 2 | 2 |
| Review functions | 1051 | 1051 |
| Documented | 523 | 558 |
| Legacy-pending | 528 | 493 |
| Source legacy-pending | 415 | 380 |
| Primary CAD legacy-pending | 113 | 113 |

All eight JUnit reports match after exactly the 76 declared unit path mappings. Six static, one API, one source documentation contract and one documentation evidence test unchanged. All 355 logical TEST declarations and VER relationships, 811 observed passing case/status/artifact records, and 255 diagnostic records match. Complete selection and composition evidence identical except the composition source SHA. Primary 544 / collected 561 / Extended 3 / retired 14; no silent reduction. Complete generated specifications match after precisely 28 owner fields; API and modeling JSON byte-identical. All retained review records match ignoring source line shifts; only the 35 planned owner/description changes occur.

## Publication and performance

Permanent archive adds only adoption.json to the Ready artifact; every other file is byte-identical, verified from the downloaded archives. Receipt binds accepted SHA 60572962 to execution 46bccf00, validates 23 checks and 819 CAD sessions, and records zero repeated test executions. Ready 228.27 s (SolidCraft backend 152.02 s); adoption validation 34.18 s, a measured difference of 194.09 s, not a speedup caused by test ownership. The preceding S131 permanent full run was 188.84 s (backend 116.94 s); hosted runner variance prevents attributing that difference to the migration. Consolidation replaced three planned full Ready/permanent qualification cycles with one; no estimated wall-clock saving reported.

Durable build/dev 5e0bc5f1acf6ef5e7e3eda28d17563a07dadc149 and doc/dev 9f9e1842ccf93367eeb8015906179d497b05e353 bind to accepted combined source without stale status. Pages renderer confirmed 317 VER rows, 184 API destinations, 25 detailed pages, 153 examples, 59 with exact VER links. All 129 historical build step trees match the pre-combined listing at 703af3a31ff616ec1edd18710f612d0060ca995f. Snapshot/step0131 remains 69989ce02db80aaf03249e7c80962f5a69887b2e; archive acceptance correctly skipped. No MAIN promotion.

## Iteration account and follow-up

I011 preparation started during I010; I012 and I013 were independently implemented and source-qualified in the following approximately 30-minute continuation. Combined draft succeeded; waited for the actual S131 acceptance boundary, not for the unrelated backlog. In the 2026-12-09 08:10:51 UTC continuation, verified S131 permanent evidence and retrospective, refreshed once, ran one full Ready and accepted the exact combined tree. Permanent publication and Extended/Pages verified before this review. Approximately 18 minutes elapsed in that continuation when this review was prepared; this is elapsed time, not measured continuous productive duration. No new failed combined qualification or repeat full run. During CI implemented independent I014 #731/#732 selection-scope correctness fix under existing #201 fail-closed contract, confirmed 5/14 old isolated scenarios failed the intended expectations, 14/14 corrected; source draft and module tests passed. One avoidable formatter failure in I014 fixed before full qualification. Also prepared I015 #733/#735 three-module integration test ownership migration, all nine original function/helper blocks compare exactly after fixture substitutions and descriptions; SolidCraft execution still pending. The 30-minute overall continuation was not yet achieved at review preparation. Record later acceptance separately.

Decision: consolidate disjoint witnessed migrations and correct owner labels while retaining criteria, rather than running three complete qualification cycles. No mandatory mapping enforcement, changes to smoke policy, retired Tube/ellipse scope or unapproved selection architecture. I014 remains a separate correction and I015 a separate migration; complete their own evidence and coordinate next integration.
