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
