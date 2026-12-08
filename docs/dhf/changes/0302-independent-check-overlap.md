# Change 0302 — Separate check overlap from failure strategy

Refs #622, #623, maintainer priority 2026-12-08. Pause new modeling milestones while CI performance is investigated. Independent infrastructure correction on accepted S124; no product/API/test-inventory or archive changes.

## Defect

The four native workers already run for both failure policies. However, CheckRunner.run submits a background check only for continue-on-error. The runner also couples the clean environment/install order and modern aggregate tooling overlap to that same policy; the report repeats the coupling. Existing tests explicitly assert sequential fail-fast. S124 draft 48007958887 used fail-fast (215.9 s runner), permanent 48008933132 used continue-on-error (228.8 s); distinct hosted runner speeds and strategies make these unsuitable for a causal comparison.

## Approved behavior

Retain the existing foreground plus one background worker. Overlap eligibility is a property of the dependency graph and safe access to shared resources, not the failure strategy. Both policies use the same clean setup/install order and eligible modern tooling overlap. Never run two package builds of the same source concurrently. Before dispatching work, collect completed background outcomes and required prerequisites. Keep at most one submitted background check; do not queue later checks behind it. Fail-fast stops dispatching once a failure has been observed, including a failed background prerequisite; an already running independent command completes and records its real result. No process-killing layer, new executor, job or workflow. Continue-on-error still executes independent checks and blocks unmet dependencies. Native preparation and geometry still require every previous required source gate; no early runtime experiment.

## Ordered work and acceptance

1. Change the existing CheckRunner and plan/report conditions only; document the failure boundary. Test both strategies with deterministic event synchronization (successful overlap, background failure, prerequisite wait, foreground failure, no queued dispatch, pre-stopped graph), preserving original failure/blocked outcome contracts. Check clean setup ordering and tooling/native barriers in both policies.
2. Run cheap source/owner checks and full exact-head qualification; compare product test identities, evidence and artifact validation. Existing historical replay and focused selection remain valid. Keep frozen S124 source/evidence and tag unchanged via read-only tooling maintenance policy.
3. Separately run controlled read-only S123/S124 comparison on one runner with the same full layers, strategy, four workers, runtime digest, isolated checkouts/install environments, and warm-up conditions. Capture CPU availability/affinity/quota/pressure and actual command/session costs; measure repeated or counterbalanced order where feasible. Temporary diagnostic only; not qualification for merge. If runner telemetry or isolated timings are unavailable, report the limitation rather than infer an engine speedup.
4. Keep #623 permanent adoption as a separate provenance problem; no new publication format without reviewed design, no weakening of exact-source checks. Report fresh full PR elapsed target <=120 s separately from runner duration and reuse. No new modeling step until maintainer's performance priority is resolved.

The 120-second full target has not been demonstrated.

## Source gate and full fail-fast witness

Initial source run 48011591386 rejected two Ruff formatting hunks; exact correction 1a0918b0. Corrected source feedback 48011951348 passed in 30.7 s, independent build owner 220 passed / 2 skipped. The following temporary branch-local full request explicitly exercises fail-fast in the existing qualification workflow. Verify all setup/tooling overlaps and native gates in actual logs; restore the inherited build.yml before final integration and qualify the resulting exact head. No durable or product changes from the diagnostic request.

## Full fail-fast witness (2026-12-08)

Run 48012513390 passed, full primary, exact head 505fef67 / tested merge 5602b259, artifact 16145743444. Actual timestamps prove clean_env and dev_install start together (07:39:53); clean_install and types start together (07:40:07); tooling runs 07:40:23–07:40:50 while unit runs 07:40:25–07:40:36. Runtime health starts after successful tooling and all other prerequisites. Four native workers, all green. Independent exact JUnit comparison with accepted S124 artifact 16144579513: unit 1599, integration 149, native 525, static 6, API 1, docs 1, identical node sets and outcomes. Tooling 304 -> 310, two replaced old policy test identities and eight new cases, unchanged common outcomes. Verification report clean, 305 TEST IDs and 700 case links. Runtime digest equal, 821 sessions in both; summed CLI seconds 473.02 vs 478.64. Runner 234.6 s, backend 153.9 s, workflow elapsed 266 s; this proves overlap under fail-fast, not a measured wall-clock speedup or the 120 s target. Restore inherited build.yml byte-identically before exact-head final acceptance. The read-only CI payload does not change frozen S124 product/test files or qualification configuration; keep existing archive immutable.

## Accepted CI correction

PR #653 merged via Forge policy at 0309054d7b38b6d3f1d3857d19b9366d9ce94ad2. Full ready run [48013427763](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48013427763) (artifact 16146322558) and fail-fast witness [48012513390](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48012513390) have identical node IDs and outcomes: 1599 unit, 149 integration, 525 native, 6 static, 1 active API, 1 docs, 310 tooling. 305 TEST IDs, 700 links and runtime match. The ready runner took 230.9 s, native 149.1 s. The permanent read-only maintenance run [48014503109](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48014503109) passed (185.0 s runner, 117.4 s native), explicitly retained immutable evidence, skipped archive and published current agent view. Snapshot/step0124 remains 31622656edde7c02637c65ca9988c81b047f0419. This resolves the failure-policy coupling, not the 120-second performance target.

## Controlled S123/S124 comparison

Temporary draft #655, [run 48012337834](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48012337834), artifact 16147416256 (paired-ci-diagnostic). Four fresh full primary qualifications in A/B/B/A order on one hosted runner, same continue-on-error policy, four workers, pinned SolidCraft 0.57.0 digest, pre-pulled image and independent clean/dev installations. S123 source f87b889c14fe8f98e5a66ba80aebcc3498168190 (accepted S123 plus read-only #641 CI maintenance); S124 source be7e40e2573c721c8b01c52f374de479cc5ca1d0. Host and external distribution fingerprints match exactly; only expected cbpf source distribution differs. All 525 native nodes, 821 sessions and native outcomes match; S124 adds seven unit cases. First sample has extra I/O warm-up.

| Sample | Runner s | Native s | Sum CLI session s | Sum native reported ms / 1000 | Host CPU busy during native | CPU pressure some during native |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A1 S123 | 191.863 | 131.124 | 420.253 | 35.243 | 94.38% | 29.14% |
| B1 S124 | 189.380 | 131.390 | 419.880 | 35.063 | 94.27% | 29.74% |
| B2 S124 | 188.998 | 131.361 | 420.482 | 35.526 | 94.53% | 29.25% |
| A2 S123 | 188.785 | 131.239 | 420.141 | 35.246 | 94.47% | 28.72% |
| Mean S123 | 190.324 | 131.181 | 420.197 | 35.244 | 94.43% | 28.93% |
| Mean S124 | 189.189 | 131.376 | 420.181 | 35.295 | 94.40% | 29.50% |

**Interpretation:** S124 native duration differs by +0.195 s (+0.15%), summed session time by -0.016 s and reported native time by +0.051 s. These two samples per revision do not demonstrate a meaningful native performance change. Earlier cross-host timings confounded execution speed with code changes. The controlled full runner remains approximately 189–192 s; the 120 s fresh qualification target is not met. Native alone exceeds 120 s on this runner. Do not treat warm-image diagnostic runner time as full event-to-completion latency.

### Command and resource evidence

All 712 canonical JSON trace files per sample were examined; all tool requests paired with responses. Total tools/call 9162 -> 9141; execute commands with arguments.command 7208 -> 7187 (13 model.faces, 8 timeline.inspect fewer). 1102 responses per sample contain numeric native ms; remaining requests, including the removed reads and most parameter, measure and save operations, have no such field. The sum of those timings is not total CAD or CPU time. Example median reported solid.extrude durations A1/B1/B2/A2: 11.143/10.761/10.877/11.341 ms. Native session interval evidence is unchanged in aggregate; four-container startup sums average 1.039/0.972 s, not the cost of 821 CLI starts. Session records begin inside Docker exec before temporary home setup and end after CLI exit/cleanup; pure spawn, protocol negotiation, round-trip and shutdown cannot be inferred separately from them.

The hosted Intel Xeon Platinum 8573C exposes CPUs 0–3. One-second /proc/stat deltas give approximately 94.4% host CPU busy during native execution (exclude idle/iowait/steal), CPU pressure some approximately 29% of elapsed time, iowait 0.15–0.24%, no memory pressure and zero observed steal. Native phase bounds aligned to action log timestamps, nearest monotonic samples (approximately one-second resolution). Root cgroup cpu.max was unavailable and root throttle counters unchanged; these are not proof of actual service/container quotas. Four workers nearly saturate the available host; adding workers alone is not justified. No specific processor model is assumed for other runs.

### Next evidence and boundaries

The second diagnostic on the same temporary PR instruments existing MCP request, session open/close and process connector open/close boundaries externally in one native-only S123/S124 pair. It also reads the actual service cgroup when available. Diagnostic instrumentation cannot satisfy a qualification gate. No permanent profiler, workflow, scheduler, test removal or new milestone. Original S124 accepted evidence remains immutable. #623 is a separate opportunity to avoid duplicate permanent execution; fresh full PR performance still needs independent improvement.

## Native command and CLI lifecycle measurements

Temporary #655 second run [48015088974](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48015088974), artifact 16148090226, diagnostic-only native-command-timing-diagnostic. Fresh isolated S123/S124 backend-only runs on one different host (Intel Xeon 6975P-C, four CPUs), four workers, same runtime digest. All 525 native nodes and outcomes match the full A/B/B/A runs; all 821 session open/close pairs were instrumented and no wrapped method raised. This is a timing experiment, not full PR acceptance. Host service cpu.max was max 100000 and cpuset 0–3; zero service throttling. Approximate CPU busy during instrumented intervals 95.97% / 95.34%; CPU pressure some 35.34% / 30.84%. Container-specific quota not measured. One A/B pair on a different host and first-run warm-up prevent attributing elapsed differences to S124.

| Observation | S123 | S124 |
| --- | ---: | ---: |
| Focused runner wall s | 114.036 | 106.284 |
| Native wall s | 97.776 | 92.797 |
| CLI session count | 821 | 821 |
| Actual tool requests, excluding initialize | 10043 | 10022 |
| Tool request round-trip sum s | 290.511 | 278.681 |
| Session open sum s | 58.788 | 53.995 |
| Session open median ms | 66.159 | 64.509 |
| Initialize sum s (within session open) | 56.764 | 52.120 |
| Process open initiation sum s (within session open) | 1.905 | 1.764 |
| Session close sum s | 14.326 | 13.470 |
| Session close median ms | 16.101 | 16.085 |
| Four-container startup sum s | 0.545 | 0.564 |

Session startup and shutdown together cost 73.114/67.465 summed seconds (approximately 89.1/82.2 ms per session on average). Open measures host-side transport startup plus native MCP initialize/notification, close measures shutdown. Initialize and connector timings overlap these totals: never add them again. Process.open measures Popen initiation, not the complete native process start. Timings are summed across concurrent workers, not wall time or isolated CPU time. The existing session-in-container intervals omit part of transport startup/shutdown; they cannot be used to subtract exact overhead.

| Most expensive command round trips | Calls S123/S124 | Sum S123 s | Sum S124 s |
| --- | ---: | ---: | ---: |
| save | 633/633 | 83.625 | 81.986 |
| parameters.change | 603/603 | 77.512 | 72.756 |
| measure | 1265/1265 | 35.064 | 32.988 |
| screenshot | 200/200 | 17.782 | 17.585 |
| solid.extrude | 255/255 | 10.711 | 10.511 |
| inspect.compare | 1/1 | 7.314 | 7.287 |
| model.faces | 526/513 | 7.109 | 6.653 |
| timeline.inspect | 185/177 | 0.244 | 0.237 |

The full live request inventory (including commands without a persisted canonical trace) confirms exactly 13 fewer model.faces and 8 fewer timeline.inspect, no other operation count changes. Those operations are not the principal cost. Native geometry response ms remains useful but covers only a subset. Prioritize save/parameter edit/measurement and session lifecycle, not another broad topology-cache layer. The accepted test contracts must determine whether an operation is necessary: sequential edits with intermediate geometry assertions stay sequential; #651 demonstrates safe batching only for complete states and remains parked for a compatible milestone. Conservative audit of S124 diagnostic canonical traces finds 126 identical read responses without an intervening non-read request (51 faces, 30 component lists, 19 edges, 12 sketch inspections, 9 timeline inspections, 4 measure, 1 parameter list), only one consecutive save pair, with distinct drawing-export and model output paths. This does not justify removing saves or independent geometry witnesses globally. Measure the actual cost of specific replacements before changing tests. Fresh full PR <=120 s remains unmet; 106.284 s is backend-only and must not be reported as full acceptance.

## Permanent reuse boundary (#623)

The S123 original ready run and retained artifact can be traced to the exact accepted squash tree, but live GitHub metadata after branch cleanup now returns empty pull_requests arrays for both original 47924660777 and reused ready 47925738238. The closed PR #644 still exposes exact head/base and merge_commit_sha; associated-PR lookup also returns unrelated open PRs, so require a unique merged exact-source match. The existing primary_run selector requires the live run-to-PR association and cannot simply be reused after merge. Preserve a minimal trusted pre-merge binding of exact PR/base/head, tested merge/tree and run identity before branch cleanup, or establish equally strong service proof; do not infer acceptance from artifact claims alone. The permanent push can start before the existing post-merge report, so any relied-on binding must be available before the merge. No change to merge policy, evidence publication or readers in this report; #623 remains open. Existing trusted default-branch policy must be coordinated with MAIN if changed. A complete implementation must preserve original observation bytes and explicit provenance through the existing publication/verification/extended/archive paths, validate installed environment and workflow tree, and fall back to fresh qualification when unavailable.
