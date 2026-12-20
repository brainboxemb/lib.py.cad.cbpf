# S185 — Why full qualification no longer meets the time budget

Date: 2026-12-19. Change 0454, PR #1128. This review follows the
maintainer's request to reconstruct the historical performance loss
rather than optimize inexpensive tests without a baseline.

## Objective and comparison boundaries

Change 0296 originally specified 120 seconds for fresh full ordinary
PR qualification. The maintainer now asks to recover approximately
180 seconds, a practical intermediate target. Neither a source-only
Draft nor reuse of an already qualified tree proves this target.
Preserve all primary verification obligations, independent geometry
and exact-head acceptance. Report qualification execution separately
from queue, workflow setup, publication and independent module jobs.

The S155 candidate is a particularly useful historical baseline:
189.8 seconds (CAD 129.9 seconds), with the same four-worker batch
configuration, 539 tooling cases and exact SolidCraft 0.61.0 image
as S185. The S125 combined candidate was faster still (131.16 seconds
total, 81.09 CAD, 525 CAD cases), but used an earlier inventory.
The earlier records are [Change 0296](../../dhf/changes/0296-pr-qualification-budget.md),
[S125 performance review](combined-test-performance.md) and
[S155 acceptance](../../dhf/history/reviews/step0155-selected-face-draft.md).

## Historical observations

All phase figures below are CI summary seconds, not event-to-completion
latency. Where indicated, the archived batch duration is a slightly
different boundary. These are separate hosted runners, not a controlled
benchmark.

| Step / evidence | CAD cases | CLI launches | CAD s | Total s |
| --- | ---: | ---: | ---: | ---: |
| S155 Draft [49074989560](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49074989560) | 698 | 1,013 | 129.9 | 189.8 |
| S155 permanent [49081606742](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49081606742) | 698 | 1,013 | 219.5 | 302.6 |
| S159 permanent [49100675450](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49100675450) | 725 | 1,027 | 172.0 (batch) | 231.8 |
| S164 permanent [49332358945](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49332358945) | 796 | 1,049 | 308.1 | 396.2 |
| S168 permanent [49375899140](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49375899140) | 844 | 1,053 | 217.5 | — |
| S173 permanent [49536349318](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49536349318) | 886 | 1,057 | 232.8 | — |
| S176 permanent [49557430414](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49557430414) | 894 | 1,057 | 242.3 | — |
| S183 permanent [49806091904](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49806091904) | 955 | 1,061 | 245.0 | 314.6 |
| S184 permanent [50003789148](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50003789148) | 964 | 1,061 | 292.4 | 369.8 |
| S185 initial [50328604425](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50328604425) | 972 | 1,061 | 422.4 | 503.4 |
| S185 cleaned [50351986561](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50351986561) | 971 | 1,061 | 246.6 | 309.2 |
| S185 latest pass [50366395370](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50366395370) | 971 | 1,061 | 378.7 | 470.4 |

Accepted JUnit and batch files can be inspected on
[build/dev](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/build/dev).
The S174 review already documented a 30–32% increase in all worker
durations with unchanged CAD inventory and launch count. It did not
establish a single code regression. The permanent reuse refusal in
S155–S184 also means a second fresh execution often occurred; this
is a workflow duplication cost, not the cause of one fresh CAD phase
taking longer.

## 1. The amount of CAD test work increased

Read the actual retained ZIP artifacts (not just summary figures):
S155 Draft 16659529290, S185 initial 17239634890,
S185 cleaned 17250094315 and S185 latest pass 17258636646.
The manifests identify the executed merge revisions
f3bccbd2, e7dec7a8, 3d5f6abc and 50d59178 respectively.
The first, cleaned and latest pass have the same runtime digest
b2944dbb19f8e9d3348c6b664dcead983648f993e193dcb15472ed51633f8947.
Each used four workers. No image upgrade explains the S155–S185
comparison.

Parse the combined tests/backend.xml with one row per exact
classname::name. Sum testcase durations only as a diagnostic of
worker work; do not treat them as elapsed wall time.

| Exact case group | S155 Draft | S185 cleaned |
| --- | ---: | ---: |
| Common identities | 696 | 696 |
| Common-case summed JUnit seconds | 474.575 | 478.936 |
| Cases exclusive to that revision | 2 | 275 |
| Exclusive-case summed JUnit seconds | 0.446 | 406.088 |
| Total CAD cases | 698 | 971 |
| Total summed JUnit seconds | 475.021 | 885.024 |
| Modules | 117 | 152 |

The 671 common cases exceeding 0.1 s in both runs have median
duration ratio 0.987. Thus the fast-to-fast comparison establishes
that growth in the test inventory, not a general slowdown of the
unchanged test identities, accounts for almost all the extra
summed case time. This is not a same-host causal experiment.

The largest additional module costs in the cleaned run include:

| Module added since S155 | Cases | Summed s |
| --- | ---: | ---: |
| test_adapter_primitive_scale.py | 28 | 45.82 |
| test_adapter_symbolic_pattern_tool.py | 8 | 32.06 |
| test_adapter_ordinary_pattern_tool.py | 8 | 29.11 |
| test_adapter_rectangular_distances.py | 10 | 22.29 |
| test_adapter_attached_pattern_tool.py | 4 | 22.22 |
| test_public_revolved_edges.py | 7 | 18.20 |
| test_adapter_occurrence_pattern.py | 33 | 17.25 |
| test_adapter_associative_scale_corner.py | 8 | 15.51 |
| test_adapter_joint_cut_replay.py | 14 | 15.09 |
| test_adapter_split_retention_replay.py | 10 | 13.81 |

The accepted S168 review explicitly records sixteen curved affine
and twelve additional oriented primitive tests. Such new feature
matrices must prove distinct geometric contracts, but repeating the
same persistence and identity checks after every scalar edit is not
automatically necessary.

### Actual retained command evidence

Count request records in JSON lists under the canonical
examples tree of each ZIP, restricting the filename to *session.json.
Use arguments.command, else params.name, else the JSON-RPC method.
Exclude duplicate worker-directory copies. These are retained
trace-record counts, not a claim that every trace represents a
distinct physical process or that the trace inventory is exhaustive.

| Recorded requests | S155 Draft | S185 initial | S185 cleaned | S185 latest pass |
| --- | ---: | ---: | ---: | ---: |
| All | 17,596 | 49,012 | 47,514 | 47,370 |
| timeline.inspect | 416 | 7,831 | 7,624 | 7,598 |
| measure | 2,162 | 7,466 | 7,236 | 7,206 |
| component.list | 484 | 4,290 | 4,094 | 4,094 |
| parameters.change | 1,092 | 3,301 | 3,292 | 3,292 |
| save | 794 | 3,179 | 2,987 | 2,957 |
| doc.open | 473 | 2,876 | 2,688 | 2,658 |

The 1,017 common trace paths contain 17,378 versus 17,368 requests;
521 new paths contain 30,146 requests, and 20 removed paths contained
218. All 7,208 additional timeline.inspect records in the cleaned
run belong to the newly present trace paths. Examples: each of the
four repeated-pivot traces contains 248 timeline inspections, 15
save/open pairs and 14 edits; the oriented Split-role replay traces
contain 135 inspections and 13 save/open pairs. Review those
specific repeated observations before further low-cost unit cleanup.
The latest reduction of 30 persistence rounds is independently
visible in all three save/open/measure request counts.

## 2. Hosted execution speed varies independently of the test inventory

The two S185 cleaned runs have exactly the same 971 CAD identities,
1,061 CLI launches and four identical worker module partitions.
The later run actually contains 144 fewer retained requests.
Nevertheless every worker slows down.

| Measure | 50351986561 | 50366395370 |
| --- | ---: | ---: |
| Worker 1 elapsed s | 211.88 | 325.91 |
| Worker 2 elapsed s | 242.39 | 371.94 |
| Worker 3 elapsed s | 240.18 | 367.13 |
| Worker 4 elapsed s | 197.42 | 305.84 |
| Sum JUnit case s | 885.024 | 1,359.644 |
| Median ordinary CLI lifetime s (1,053 per run) | 0.189 | 0.290 |
| Tooling s (539 cases) | 28.8 | 46.1 |
| Unit s | 10.1 | 17.0 |
| CAD phase s | 246.6 | 378.7 |

For 948 common CAD cases above 0.1 s, the median duration ratio
is 1.516. The same broad effect is visible in S155 Draft/permanent
(129.9/219.5 s). This evidence is consistent with differences in
runner performance or shared resource contention. It does not
identify CPU model, throttling or host load as the precise cause.
Total batch container startup was 0.57/0.89 s, so container starts
are not the principal critical path. Persistent session lifetimes
overlap and must not be added as elapsed CAD time.

## 3. Scheduling estimates are obsolete

The current modules/build/native-test-weights.json was last
substantially refreshed from S122 (SolidCraft 0.57.0, 523 cases),
with two split modules measured at S136. By S184, 49 of 151
active modules used the fallback of one second per case. Those
49 modules account for 624.029 of 1,055.496 summed JUnit seconds.
For instance test_direct_hole_pattern_native.py has a stored
weight 1.303 s but S185 observed module durations 44.30/74.26 s.
This is a concrete maintenance defect in the existing scheduler
input, not a reason to create a scheduler.

Current S185 estimates for each of the four partitions are about
210 seconds. Actual summed case durations on the faster run are
210.21, 240.68, 238.41, 195.73. On the slower run they are
323.14, 369.16, 364.29, 303.05. Replay the existing longest-first
whole-module algorithm using the arithmetic mean of the per-module
sums in the two complete 971-case reports (152 common module names).
Preserve historical-only entries. Round to milliseconds and record
source artifacts, no algorithm or qualification inventory change.
Projected maximum summed module load on the existing two samples:

| Sample | Existing partition | Mean-weight replay |
| --- | ---: | ---: |
| Faster | 240.68 | 224.67 |
| Slower | 369.16 | 343.17 |

Cross-check with weights from the other run alone: 224.81 s
on the faster sample and 343.43 s on the slower sample.
The projected improvement is only 16.0–26.0 summed worker seconds.
Actual elapsed improvement still requires full qualification.

## 4. Remaining budget and bounded correction

For the faster S185 pass, non-CAD elapsed is 62.6 seconds
(309.2 minus 246.6). To reach 180 seconds with the same four
workers, the CAD phase must be about 117.4 seconds. Even perfectly
balanced execution of the observed 885.024 case seconds would
take about 221.3 seconds before scheduling overhead. That is a
workload reduction of roughly 47% from this fast sample if all
other conditions remain equal. Scheduler tuning alone cannot close
the budget. Do not promise this duration from case count reduction.

Apply the measured weight refresh and, as a separate test-only
correction, reduce repeated saved/reopened observations in the
28-case primitive-scale matrix. Keep the 8 direct, 8 oblique and
12 oriented geometry cases, every distinct live edit, exact
bounds, volume, witness, feature identities and original VER/TEST
markers. Each case still saves and reopens its initial state.
Choose four further persisted checkpoints per case:

- Direct: after the initial combined displacement/size/factor edits,
  the reduced-size/downscale state, the factor-one/restored-size
  state, and final restored values (edit indices 3, 5, 7, 9).
- Oblique: after first angle and size edit, combined positive-angle
  pose, negative first angle with reduced factor, and final angle
  restoration (2, 5, 7, 9).
- Oriented: after combined height/size/position/factor edit, the
  downscaled state, restored dimensions, and final restoration
  (4, 6, 8, 10).

All live measurements and identity checks remain unchanged. This
removes 8*5 + 8*5 + 12*6 = 152 repeat save/open/verification
rounds. It does not waive persistence for any primitive, factor
mode or axis. Measure actual command counts and qualification
before claiming an elapsed saving.

Next review the repeated-pivot and Split-role matrices, then
the expensive direct-hole and modifier patterns. For each,
separate initial geometry, parameter transitions, ownership and
persistence; identify independent obligations and redundant
queries before changing the cases. Continue the legacy owner
review where it removes real work. Examine actual runner
allocation, module weights, source/tooling overlap and exact
evidence reuse separately; do not introduce new infrastructure
or silently change the acceptance policy.

The previous response ended after roughly eight minutes according
to the maintainer; no technical blocker was recorded for stopping.
The latest failed run 50368116326 has passing unit/source checks
but one Ruff formatting diff in component authoring. CAD was
blocked and final API evidence was incomplete. Apply the reported
formatting change before qualifying the next batch. Record actual
observed results rather than attributing that failure to CAD.

## 5. Final bounded test correction and architecture handoff

The exact `de5c962a` Draft [50455620710](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50455620710) passed all layers: 4,714 cases, CAD 369.7 s and full qualification 464.6 s. The measured weight refresh and primitive-scale checkpoint change are present in the qualified source. Four workers executed 1,061 CLI launches; their reported test execution durations were 353.02, 353.94, 354.70 and 362.09 s. The more even worker allocation does not establish a controlled elapsed-time improvement. The historical review repair is separately accepted at `24f83b73`. Finish the 92 redundant persistence rounds specified in Change 0454 while preserving all live measurements and primary criteria. Resume the R6 architecture work rather than continue unbounded suite-wide optimization. The approximately 180 s objective remains a measured open performance problem; no gate or coverage reduction is authorized.

Full Draft [50465618647](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50465618647) at `9548584f` passed all primary layers: 2,690 unit, 516 source integration, 539 tooling, ten architecture and 971 CAD cases (4,726), plus API evidence. CAD elapsed 228.4 s, full qualification 296.0 s, four workers and 1,061 observed CLI launches. This verifies the bounded corner/pivot persistence correction (92 fewer repeated rounds), following the earlier verified 152-round primitive correction, and the placement, observed-effect and material ownership changes. The elapsed difference from 464.6 s is observed, not a controlled attribution to these changes; the 180 s objective remains open. The next sketch relationship binding correction is implemented on this successor and awaits exact-head qualification.
