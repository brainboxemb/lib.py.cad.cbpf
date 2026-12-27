# S187 — Geometry-independent applied operation composition

Accepted 27 December 2026.
[Change Request 0469](../../changes/0469-s187-applied-operation-composition.md) ·
[Implementation PR #1179](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1179) ·
[Issue #1178](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1178)

## Functional result

A designer can add a post or key to a plate, drill it and repeat
the selected operations together. Pattern and feature mirror
selection no longer depends on whether the post was made from a
cylinder, box or extrusion. A direct Loft can also be added or
subtracted and repeated in a centered row.

For example, the following modeling sequence uses the same public
calls as before:

~~~python
from cbpf import Anchor, Axis, Box, Loft, Rectangle2D, Sketch

copies_count = 2
pitch_mm = 20
plate = Box(100, 60, 10, anchor=Anchor.BOTTOM, name="Plate")

with Sketch("Foot", offset=10) as foot:
    Rectangle2D(8, 8)
with Sketch("Tip", offset=15) as tip:
    Rectangle2D(4, 4)
key = Loft([foot, tip])

plate = plate + key
plate = plate.linear_pattern(
    key, count=copies_count, spacing=pitch_mm,
    direction=Axis.X, alignment="center",
)
~~~

Before S187, group admission and some mirrors depended on the
geometry producer. This example now uses the same selection and
feature-span checks as a direct box or cylinder join, with no Loft
exception in either repeat planner.

The measured joined model is one closed plate with two keys. The
frustum volume is 5 × (64 + 32 + 16) / 3 mm³ per key. A centered
row retains the original: count two at pitch 20 puts the keys at
X = 0 and 20; count three puts them at −20, 0 and 20. Both join
and cut versions retain the exact SolidCraft feature through saved
count and pitch edits. The test checks volume and positions rather
than just successful command execution.

Additional measured cases cover dependent box and detached
extrusion groups, cut-then-join groups, a direct earlier join
selected after another cut, an immediate join mirror, and a
consuming extrusion cut mirrored together with its own linear row.
Public method signatures and neutral IR are unchanged.

## Implementation and architecture

| Owner | Accepted change |
| --- | --- |
| `pattern_sources.py` | Relation, receiver history and selected span determine admission, not concrete tool geometry. |
| `translators/plan.py` | Shared validation of already resolved SolidCraft commands, targets, tools and consuming-row relationships. |
| `patterns.py`, `transforms.py` | Delegate both source admission and command-span validation to the same functions. |
| `shape.py`, `booleans.py` | One selected-operation demand set; reuse existing receiver-bound extrusion lowering. |
| `primitives3d/primitive.py` | Own the existing bounded symbolic cylinder placement implementation. |
| `shell_faces.py` | Own the existing face correspondence restrictions independently of repeat admission. |

Eight production modules changed: 346 added and 329 removed lines.
Seven test files changed: 386 added and 28 removed lines. The
architecture dependency test now checks the separation of the
semantic source policy from concrete geometry imports. Existing
exact feature identity, material ownership, command emission and
SolidCraft response observation are reused; no second registry or
per-copy body reconstruction is introduced.

The old box-group rejection was replaced with the equivalent
positive plan and geometry assertions. The non-rectangular group,
incomplete earlier group, unrelated transform and unsupported
tool restrictions remain. The corrected Loft station assertion
uses the already published center-alignment contract; no
implementation change was required to satisfy the failed assertion.

## Acceptance and evidence

| Check | Result |
| --- | --- |
| Candidate source | `cb54566e82c9a2403b62f3612fd3549dea45cc50` |
| Ready and packages | [52061904531](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52061904531), [52062538968](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062538968) |
| Accepted DEV | `0df6ee6145f61aea67f1ab787bf5a50715fd8782` |
| Permanent qualification | [52062986419](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062986419) |
| Permanent package checks | [52063848897](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52063848897) |
| Published evidence | [52064007102](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064007102) |
| Archived evidence | [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/26fc7434b62de79a293826e421a708e3c244601c/step0187/manifest.json) |
| Immutable snapshot | [snapshot/step0187](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0187), `a5c396055e883740fb6073abb18e77065bd9ad01` |
| Archive job | [52064214825](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064214825) |
| Extended qualification | [52064216770](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064216770) — 4 models, 26 composition evidence cases |
| Agent documentation | [52064294849](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064294849) |

The permanent manifest identifies the exact DEV source, primary
SolidCraft scope and all five passed gates. The snapshot has no
file differences against that source. S185 and S186 remain at
`3177c3db` and `c24293ff`. SolidCraft 0.61.0 and the image digest
remain unchanged.

Permanent primary: 2,795 unit tests, 518 integration tests,
990 SolidCraft backend tests, 13 architecture tests, API and
documentation checks. All passed. Four backend partitions
passed 221, 198, 242 and 329 cases respectively. The 4,303
functional cases exclude static and extended checks.

## Remaining scope

The exact #988 double-dovetail clamp is not the measured Loft
frustum example. The existing symbolic cylinder placement was
relocated, not generalized to all primitives. Shell face
correspondence still has bounded geometry-dependent restrictions
within its own owner. Non-default consuming rows, other unmeasured
compositions and Boss patterns are not claimed. Keep #475 and
#988 open. Ordinary body-pattern Boolean tools (#483) have not
been expanded. No production Forge parity, catalog dependency
change or runtime upgrade is claimed.

S187 closes this approved change, not the entire composition
backlog. MAIN and v0.2.2 remain at S186. A separate maintainer
decision is required for promotion or release.

## Execution efficiency and improvement

### Timeline and comparison

All times below are UTC. The implementation PR opened on
26 December at 13:09:25. Detailed pseudocode was committed
before the first production implementation. Final candidate
qualification passed at 13:54:23. Ready execution started
27 December at 05:19:15; DEV merge completed at 05:29:28,
permanent qualification passed at 05:37:28 and the snapshot
tag was created at 05:42:29. Extended verification passed
at 05:44:11. The observed PR-open-to-archive interval was
16 h 33 min 4 s; it is not active working time.

Compared with the S186 completion review, S187 adds eight unit
and ten backend cases, with the same 518 integration cases.
Permanent primary execution took 433.3 s (S186: 289.2 s).
The backend layer took 362.9 s (S186: 237.5 s). The 180 s
objective was not reached. The Ready backend layer took
237.6 s, close to the previous permanent backend duration,
but that does not establish a runner-speed cause or improved
end-to-end productivity. S187 changes substantially more
implementation than the exact CR 0464 reapplication in S186.

Execution efficiency did not improve on the observed permanent
duration, and the previous interruption between candidate success
and Ready is avoidable in the normal authorized workflow.
Comparable hands-on labor measurements are unavailable.

### Interruption register

| Observation | Cause and correction |
| --- | --- |
| 1 unnecessary proposed gate | A separate feasibility phase was proposed and removed at the maintainer's direction; detailed pseudocode and normal qualification were sufficient. |
| 4 avoidable failed static-focused Draft attempts, 1 cancelled attempt | Import ordering, formatting, typing and exact dependency declarations were not checked together before submission; one final formatting-only failure also invalidated generated evidence. Consolidate static checks before costly backend runs. |
| 1 avoidable backend failure | Both new Loft assertions assumed symmetric even-row placement instead of original-fixed placement. Corrected the test expectation against the existing API. |
| 1 avoidable candidate-to-Ready interruption | The earlier response ended after Draft success despite ordinary DEV integration being authorized. Ready was not requested until the next session. The observed interval was about 15 h 25 min; actual unattended/idle time is unknown. |
| 1 premature status response after archive | The previous response left the mandatory completion review open even though qualification and archive had completed. This follow-up resolves the record; no software rebuild or new step is needed. |
| Required dependency boundaries | Ready → package checks → merge, DEV verification → package checks → evidence publication, and archive/extended completion. These cannot be waived. Archive and extended ran in parallel. |
| Reuse declined | Ready attempted validated reuse, but installed environments were not equivalent. Fresh execution passed. Do not weaken the environment check to save time. |

Five failed Draft runs in total, one cancelled. Four passing
full Draft/Ready executions followed the Loft correction;
the final two Draft executions differed only by documentation.
The extra history tests were added after an earlier passing
candidate, causing additional full runs. In future, group all
planned assertions and contract edits in one coherent candidate
and use the existing static checks before the full suite.
Useful work during the earlier CI intervals included source
review, the extra history witnesses and documentation
reconciliation. Several later intervals were spent polling
required dependencies rather than preparing an independent
approved design. No active/idle duration can be established.

### Actions run review

The following log start/end timestamps and elapsed times are
observed **job log** times, rounded to seconds, not workflow
queue-inclusive durations. A dash or unknown means the connector
does not expose that measurement. The main qualification job is
`qualify-read-only`, one GitHub Actions job with four backend
partitions in its software execution; the separate
`dispatch-next` job is skipped for Draft and Ready. The design-only
checks do not execute CAD tests. Dates are December 2026.

| Run | Source | Job log interval (UTC) | Elapsed | Outcome |
| --- | --- | --- | ---: | --- |
| [51952290598](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51952290598) | `1491cfbb` | Dec 26 13:09:35–13:09:39 | 3 s | success — design only |
| [51953016624](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953016624) | `c8178261` | Dec 26 13:15:56–13:16:00 | 4 s | success — pseudocode only |
| [51953125732](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953125732) | `586ec48a` | Dec 26 13:16:55–13:17:09 | 13 s | failed lint |
| [51953312695](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953312695) | `e26d4fa9` | Dec 26 13:18:34–13:19:32 | 58 s | failed lint, format, typing, dependency tests |
| [51953671402](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953671402) | `5b7d150b` | Dec 26 13:21:39–13:22:16 | 38 s | cancelled; lint and format already failed |
| [51953726583](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953726583) | `d35c12bb` | Dec 26 13:22:26–13:23:28 | 62 s | failed format |
| [51953970462](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953970462) | `3a80b3b9` | Dec 26 13:24:19–13:30:23 | 365 s | failed two Loft station assertions; backend 283.2 s |
| [51954861267](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51954861267) | `4a21a4d0` | Dec 26 13:32:19–13:37:56 | 337 s | passed; backend 257.4 s, 986 cases |
| [51955704267](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955704267) | `99d2c278` | Dec 26 13:39:54–13:40:41 | 47 s | failed format; generated API lacked new evidence |
| [51956003443](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956003443) | `1d8698df` | Dec 26 13:42:32–13:47:50 | 318 s | passed; backend 244.8 s, 990 cases |
| [51956727756](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956727756) | `cb54566e` | Dec 26 13:49:13–13:54:31 | 318 s | passed; backend 239.4 s, 990 cases |
| [52061904531](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52061904531) | `cb54566e` | Dec 27 05:19:15–05:24:41 | 326 s | Ready passed; fresh execution, backend 237.6 s |
| [52062986419](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062986419) | `0df6ee61` | Dec 27 05:29:55–05:37:39 | 464 s | permanent DEV passed; backend 362.9 s |

The following successful jobs form the acceptance/publication
chain. For the package jobs, the workflow uses the trusted MAIN
checkout on PR follow-up and accepted DEV on permanent execution;
the package selection is bound to the named parent run. Times are
job log intervals on December 27.

| Run | Job and source binding | UTC interval | Elapsed |
| --- | --- | --- | ---: |
| [52062500963](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062500963) | dispatch; MAIN `824feb8d`, parent 52061904531:1 | 05:24:52–05:25:06 | 15 s |
| [52062538968](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062538968) | PR packages; exact Ready parent | 05:25:15–05:26:56 | 101 s observed span |
| [52062500801](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062500801) | Pages; reconcile-test-claim, remaining jobs skipped | 05:24:50–05:24:54 | 4 s |
| [52062913638](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062913638) | merge; MAIN `824feb8d`; qualification dispatch also passed | 05:29:04–05:29:32 | 28 s merge |
| [52063848897](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52063848897) | permanent packages; DEV `0df6ee61` | 05:38:16–05:39:28 | 72 s observed span |
| [52064007102](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064007102) | publish-results; exact DEV | 05:39:56–05:41:52 | 117 s |
| [52064214825](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064214825) | archive-accepted; exact DEV and evidence | 05:41:59–05:42:40 | 41 s |
| [52064216770](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064216770) | extended; exact DEV | 05:42:11–05:44:14 | 123 s |
| [52064294849](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52064294849) | publish-agent; exact DEV | 05:42:47–05:44:10 | 83 s |

PR packages ran the module selector (11 s), then pages (80 s),
merge-policy (13 s), common (17 s), documentation (22 s),
build (39 s), archive (19 s) and verification (36 s) in parallel.
The final dispatch job was skipped. Permanent packages ran the
selector (12 s), then verification (41 s), archive (18 s),
pages (23 s), documentation (18 s), common (16 s), build (40 s)
in parallel, followed by dispatch-next (2 s). Each named
package job is a separate Actions job; runner host allocation
and queue times were not exposed. Extended ran four model
cases in 76.6 s backend-layer time, plus 26-case composition
evidence collection.

#### Ancillary trigger inventory

These are the associated automatic trigger and preview runs
observed against the stable base during the S187 PR. They
are not additional software qualification results. Parent
run timing, per-job runner allocations and queue duration
for these ancillary runs are not available in the summarized
connector response. Individual run links retain their details.

| Type and outcome | Run IDs |
| --- | --- |
| PR claim change — skipped | [51953016639](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953016639), [51953125756](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953125756), [51953312832](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953312832), [51953671404](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953671404), [51953726603](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953726603), [51953970481](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953970481), [51954861211](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51954861211), [51955704265](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955704265), [51956003420](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956003420), [51956727755](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956727755) |
| PR follow-up trigger — success | [51952317364](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51952317364), [51953046375](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953046375), [51955515349](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955515349), [51956611166](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956611166), [51957352679](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51957352679) |
| PR follow-up trigger — skipped | [51953174058](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953174058), [51953442237](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953442237), [51953764511](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953764511), [51953901503](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953901503), [51954655771](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51954655771), [51955814337](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955814337) |
| Pages workflow_run — success | [51952317395](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51952317395), [51953046377](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953046377), [51953174070](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953174070), [51953442130](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953442130), [51953764464](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953764464), [51953901527](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953901527), [51954655693](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51954655693), [51955515391](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955515391), [51955814428](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955814428), [51956611206](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956611206), [51957352632](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51957352632) |
| Pages workflow_run — skipped | [51953021220](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953021220), [51953130655](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953130655), [51953317887](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953317887), [51953676906](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953676906), [51953749387](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953749387), [51953975380](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51953975380), [51954866147](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51954866147), [51955708820](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51955708820), [51956007684](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956007684), [51956731627](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51956731627) |
| Owner-command listeners — skipped | [52062913628](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062913628), [52062913888](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062913888), [52062911774](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062911774), [52062911932](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52062911932) |

No manual CAD test workflow or infrastructure PR was required
for the accepted S187 software. Historical S186 promotion
and publication runs are unrelated to S187 acceptance.
The documentation-only completion PR follows this review
and is not part of the immutable functional snapshot.
Its own conversation retains its classification and merge
evidence. The inventory above records observed associated
runs; exhaustive per-job timing for ancillary triggers remains
a reporting limitation, not a missing software acceptance gate.
