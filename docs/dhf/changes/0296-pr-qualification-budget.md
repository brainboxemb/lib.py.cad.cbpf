# Change 0296 — Understandable PR qualification within a 120-second budget

Refs #622, #623; maintainer direction 2026-12-07. Ordinary PR qualification must finish within 120 seconds. Treat this as a measurable elapsed-time acceptance criterion, not permission to drop tests, use a timeout as a green gate, or hide work in other jobs. Record runner and actual workflow elapsed separately, including queue/setup where observable. Explicit all-history maintenance, extraordinary focused diagnostics and permanent publication are separate operations. Full ready PR acceptance remains mandatory.

## Observed baseline

S122 full draft 47896867678: runner 269.1 s, 523 native cases (131.9 s, three workers), aggregate tooling 543 cases (65.8 s), unit 1582 (7.9 s), integration 149 (2.2 s), runtime health 16.2 s, development install 17.0 s. The aggregate tooling suite tests six infrastructure owners; four also ran independently. Native alone exceeds the target. Existing source-only draft 47846188540: 29.6 s runner, no native; exact same-head reuse 47889561322: 37.54 s. Do not equate either with a fresh full acceptance. S122 head synchronization changed ancestry but not the tree; current reuse correctly refuses changed identity under Change 0295. Same-tree durable/rebased reuse requires separately proven identity and must not be bypassed.

## Work plan

1. Document existing CI routing and job responsibilities in ci.yml, preserve exact job names, conditions, permissions and command behavior. Restore the full Summary on reuse, identifying original execution duration separately from current validation. No new job/workflow or orchestrator.
2. Use existing tooling JUnit and isolated module reports to measure duplicate identities and slow cases; document the purpose of each suite and whether a cross-owner or installed-package assertion genuinely needs its execution context. Inventory native module/case timings and current worker distribution. No new scheduler.
3. Prove a safe smaller ordinary qualification critical path: remove only redundant execution with exact coverage and dependency evidence; retain required acceptance inventory, artifact readers, fail-closed provenance, and explicit full fallback. Benchmark existing native worker options and eliminate proven unnecessary native work with the owning modeling/test track. Do not claim that removing tooling alone reaches 120 seconds.
4. Use cheap draft feedback and representative exact full PR witness; compare result identities, duration, runner work, and Summary. Acceptance is ordinary fresh full PR qualification <=120 seconds under measured normal runner conditions, not just a fast reused run. Publish observed limits and remaining blocker if not met. No weakening required checks, forced merge or snapshot changes.
5. Coordinate integration after current S122 permanent acceptance/archive. Reconcile change number and base before final qualification. No product/API changes or mutation of accepted evidence in this workstream.

## Initial scope

First candidate is reporting/documentation only: annotate workflow jobs and reuse the original full summary renderer with explicit execution/reuse provenance. Subsequent performance changes need measured evidence and tests. The 120-second target is not yet demonstrated.

## Separate Pages validation from product qualification

Maintainer clarification: product qualification generates and verifies its API/evidence documents, but does not render or publish the website. The Pages module owns website, history rendering and publication checks. Its 232 tests consumed about 36 seconds in the S122 aggregate tooling suite and also ran in the independent Pages module job. Exclude these tests from the modern product runner's aggregate pytest command; leave the independently selected Pages module suite and Pages workflow unchanged. Keep existing static lint/type coverage and installation closure initially, until a separate dependency audit proves safe reduction. Preserve legacy snapshot layout behavior. The remaining tooling JUnit report still covers qualification-related suites and existing evidence validation. Verify actual primary and Pages results independently before acceptance; do not claim a measured speedup until qualified.
