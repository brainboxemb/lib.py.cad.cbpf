# Change 0265 — Independent incremental history publication

Issue #590. Maintainer direction 2026-12-06: history is a separate process, not part of baseline current documentation; accepted historic step data is immutable and only new steps should add data.

## Design and migration

The current combined permanent publication still requires history-content in the doc projection and replaces the whole main/dev static lane. Simply disabling history generation would erase historic routes. Migrate in independently qualified slices, preserving existing public URLs and immutable evidence.

1. Establish scoped static publication. A current-only main/dev artifact owns neither history/ nor steps/. Reject overlapping inputs; retain these two exact existing Git trees without downloading their files. Scope the concurrency guard to current content so a concurrently updated history tree is retained on retry, while concurrent current writes still fail closed. Require an existing complete history pair, otherwise explicit bootstrap is required. Existing whole-lane publication stays the default until the migration is complete.
2. Establish independent history append publication. Persist exact per-step source/evidence and output identity, not tag dates or a mutable build ref. Append new accepted step trees; update the overview and compatibility aliases only as needed. Existing step trees must retain their Git identity. No-op on unchanged archive. Treat a conflicting existing step as an error, not an overwrite; explicit history rebuild/migration is separate. Stable promotion can add already accepted steps to stable visibility. History renderer assets must remain available at the old URLs.
3. Decouple current document projection, input fetch and rendering from history. Introduce a versioned scope marker; keep producer/publisher/compose validation aligned. Retain history trees when publishing current artifacts. Use separate history triggers for accepted archive additions and explicit maintenance; do not make current publication wait for history. Introduce trusted workflow dispatch and concurrency/lease checks without weakening existing freshness guards.
4. Qualify bootstrap, two consecutive appends, unchanged historic trees, no-op, current/history concurrent update, current search isolation, stale/malformed input rejection and old deep URLs. Measure current and history separately. Do not edit historical tags or evidence, do not mix with S114, and do not activate partial publication until trusted main supports the new scope.

No model/API changes. No full-history regeneration on ordinary PRs (#588). 
