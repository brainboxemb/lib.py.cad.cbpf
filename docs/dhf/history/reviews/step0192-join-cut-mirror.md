# S0192 — Complete join/cut feature mirror

## Objective and previous behavior

Mirror the complete first ear of the Inclined Clevis Bracket, including its
two joins and communicating bore cut, without drawing a second independent ear.
Before this change CBPF refused the selected group; SolidCraft itself
could execute the same three applied features in one mirror.

[CR 0475](../../changes/0475-s192-join-cut-mirror.md) ·
[Issue #475](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/475) ·
[PR #1199](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1199).

## Implemented change

The shared repeat-source selection now recognizes a complete consecutive
join/cut suffix across YZ. The existing span validator checks every selected
command against the consecutive receiver chain and permits validated Combine
tools to be consumed. No geometry-class whitelist, new executor path, public
signature change or duplicate body construction was added. Other repeat
selection restrictions remain in place.

## Verification and acceptance

The independent model expectation remains one closed body, 62 × 46 × 37 mm,
19707.97378265769 mm³. Full catalog candidate
[53147390061](https://github.com/brainboxemb/catalog.cad.cbpf/actions/runs/53147390061)
passed nominal geometry, appearance and five parameter edits on the unchanged
public source. The direct SolidCraft probe
[53146123095](https://github.com/brainboxemb/catalog.cad.cbpf/actions/runs/53146123095)
was diagnostic only and was closed unmerged.

Full library verification passed with 2819 unit, 518 source integration,
1019 backend and 13 architecture tests, plus API checks. The permanent
backend ran in 340.0 s; the draft backend ran in 213.7 s. Extended passed.
Accepted DEV `0448a6f533ddb8c2750bd98ca1b0e667121e96b8`, snapshot `346da141bf210348d6b4018fa948bd257efb4113`,
common tree `1bc141c59640721596bb18937ad97ace865aa699`.
No MAIN promotion or catalog activation is claimed. Catalog adoption still
requires the separate ISO 7200 drawing correction S0193.

## Execution efficiency and improvement

Focused implementation passed before the full checks. One full candidate
failed a Ruff formatting line and was corrected without a production
change. The first owner merge request was issued before its independent
package workflow finished and was rejected; the subsequent request
succeeded after that workflow passed. For future changes check both the
Ready and package workflow conclusions before issuing /merge.

The first focused run began at 13:48:34 UTC and the archive finished at
14:28:10 UTC: 39 min 36 s of elapsed CI/engineering window, not measured
active labor. The full permanent backend took longer than the draft;
the evidence does not establish a performance regression or acceleration.
The independent S0193 preparation proceeded during permanent verification.
Do not infer unattended work or reconstruct unknown idle durations.

## Actions run review

Associated substantive workflows (UTC 2027-01-01). Wall time is from
workflow start to last update, including coordination. Branch claim,
comment-triggered skipped workflows and unrelated Pages events are not
functional checks.

| Run | Workflow | Start–end | Wall | Result |
| --- | --- | --- | --- | --- |
| [53147341014](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53147341014) | Draft PR #1199 | 13:48:34–13:49:37 | 63 s | success |
| [53147777212](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53147777212) | Draft PR #1199 | 13:52:29–13:53:29 | 60 s | failure |
| [53148170448](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53148170448) | Draft PR #1199 | 13:56:10–14:00:58 | 288 s | success |
| [53149366780](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53149366780) | Ready PR #1199 | 14:06:48–14:12:17 | 329 s | success |
| [53150037026](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53150037026) | Packages after 53149366780:1 | 14:12:37–14:14:34 | 117 s | success |
| [53150137032](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53150137032) | Merge policy | 14:13:29–14:13:57 | 28 s | failure |
| [53150270014](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53150270014) | Merge policy | 14:14:40–14:15:25 | 45 s | success |
| [53150358432](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53150358432) | dev integration / verification | 14:15:23–14:23:08 | 465 s | success |
| [53151259648](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151259648) | PR follow-up trigger | 14:23:06–14:23:29 | 23 s | success |
| [53151299147](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151299147) | Packages after 53150358432:1 | 14:23:27–14:25:10 | 103 s | success |
| [53151492560](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151492560) | PR follow-up trigger | 14:25:08–14:25:27 | 19 s | success |
| [53151525782](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151525782) | Publish results after 53150358432:1 | 14:25:25–14:27:28 | 123 s | success |
| [53151749967](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151749967) | Archive 0448a6f533ddb8c2750bd98ca1b0e667121e96b8 | 14:27:24–14:28:10 | 46 s | success |
| [53151752260](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151752260) | Extended step0192 at 0448a6f533ddb8c2750bd98ca1b0e667121e96b8 | 14:27:25–14:28:39 | 74 s | success |
| [53151813495](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/53151813495) | Independent History Update | 14:27:58–14:28:50 | 52 s | success |

The source-level run includes the formatting failure above; the first
merge-policy failure is the incomplete package result, not a CAD failure.
All required final verification and archive runs passed.
