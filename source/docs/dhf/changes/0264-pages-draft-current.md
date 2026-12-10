# Change 0264 — Current-only Pages draft feedback

Issue #588, maintainer-approved 2026-12-06. Independent reader infrastructure; no modeling step advancement.

## Baseline and design

PR #586 Pages run 47701484248 generated Markdown for about 125 seconds. The combined dev history Hugo render took about 80 seconds; the independent dev history proof rendered it again in about 79 seconds. The API change did not change historical sources. Repeating all of this after formatting-only corrections is avoidable.

Draft PRs retain current stable, dev and candidate rendering, source-only template and publisher tests, chapter/reader/link audits and actual Chromium workspace tests. Explicitly omit historical Markdown generation, historical Hugo rendering and the independent full-lane proofs only in draft previews. These artifacts are not publishable and cannot establish final acceptance. The preview scope is logged; current pages retain their canonical navigation even when historical destinations are not included in this temporary artifact.

On ready_for_review, trigger a fresh full Pages run; ordinary ready-PR updates retain full qualification. Full generation, history and independent lane proofs remain the default. Do not modify the publication path, claim routing, merge policy, historical sources or CAD gates. Keep source fetch behavior unchanged in this first optimization to preserve exact inputs.

## Ordered work and evidence

1. Add explicit current-only generation to the existing Pages CLI, keeping defaults and independent publishing unchanged.
2. Select current-only only for draft PRs in the existing workflow/composite. Keep current reader and browser assertions; retain full-ready and publication paths.
3. Prove draft scope and default full behavior with regression tests, then measure actual CI runtime. Do not claim a full qualification from a draft result.
4. Qualify the ready PR with full history and browser checks, coordinate the integration boundary with S114, and merge by existing policy. No changes to snapshots or stable promotion.

## Measured draft result and full-generation diagnosis

Run 47703085483 completed the current-only Pages and Chromium jobs successfully. Its Markdown generation started at 21:19:24.579 UTC and the candidate stage started at 21:19:26.216 UTC (about 1.64 seconds including action transition). In full run 47701484248 the Markdown action itself reported 123.117 seconds; the candidate generation was a separate 1.830 seconds. The initial 125-second estimate included both. This isolates the cost to the additional historical projection workload, not ordinary current-page Markdown formatting. It does not yet establish the dominant operation inside that workload. The reader invokes separate Git subprocesses for individual blobs and trees, and the historical model renderer loops over model evidence and test reports. These are hypotheses, not a measured attribution.

Add a cumulative standard-library cProfile report to the full preview generation action, leaving the exploratory fast path and permanent publication path unchanged. Use the resulting function call counts and cumulative timings to select the next optimization rather than changing evidence semantics or introducing a speculative cache. The profiling run may have measurement overhead; compare non-profiled wall times before claiming a full-build speedup. The first primary check failed only Ruff formatting; apply its exact diff and rerun.

## Superseding maintainer decision — 2026-12-06

History is not part of baseline current qualification, even for ready PRs. All PRs render current-only; ready PRs retain the separate lane-local navigation/search/chapter/reader proofs using current-only lane renders. No historical generation or rendering is required for these checks. Remove the proposed full-generation profiler from the normal workflow. Preserve full CLI behavior for existing publication until the independent migration in #590 is qualified. #590 requires incremental history publication by new accepted step, retaining immutable historic trees rather than walking every tag. Current publication must eventually preserve history byte-for-byte; existing publication must not be switched to partial artifacts before that protection is implemented.

Current-only input bootstrap now avoids listing/fetching all snapshot tags and the published history tree. It fetches the latest passing qualification source per lane and, if necessary, only that step's indexed comparison snapshot (or a single legacy tag). Shared candidate resolution remains exact. Full publication and explicit historical input bootstrap keep existing behavior until #590.
