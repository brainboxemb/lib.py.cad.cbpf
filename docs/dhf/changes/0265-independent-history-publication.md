# Change 0265 — Independent incremental history publication

Issue #590. Maintainer direction 2026-12-06: history is a separate process, not part of baseline current documentation; accepted historic step data is immutable and only new steps should add data.

## Design and migration

The current combined permanent publication still requires history-content in the doc projection and replaces the whole main/dev static lane. Simply disabling history generation would erase historic routes. Migrate in independently qualified slices, preserving existing public URLs and immutable evidence.

1. Establish scoped static publication. A current-only main/dev artifact owns neither history/ nor steps/. Reject overlapping inputs; retain these two exact existing Git trees without downloading their files. Scope the concurrency guard to current content so a concurrently updated history tree is retained on retry, while concurrent current writes still fail closed. Require an existing complete history pair, otherwise explicit bootstrap is required. Existing whole-lane publication stays the default until the migration is complete.
2. Establish independent history append publication. Persist exact per-step source/evidence and output identity, not tag dates or a mutable build ref. Append new accepted step trees; update the overview and compatibility aliases only as needed. Existing step trees must retain their Git identity. No-op on unchanged archive. Treat a conflicting existing step as an error, not an overwrite; explicit history rebuild/migration is separate. Stable promotion can add already accepted steps to stable visibility. History renderer assets must remain available at the old URLs.
3. Decouple current document projection, input fetch and rendering from history. Introduce a versioned scope marker; keep producer/publisher/compose validation aligned. Retain history trees when publishing current artifacts. Use separate history triggers for accepted archive additions and explicit maintenance; do not make current publication wait for history. Introduce trusted workflow dispatch and concurrency/lease checks without weakening existing freshness guards.
4. Qualify bootstrap, two consecutive appends, unchanged historic trees, no-op, current/history concurrent update, current search isolation, stale/malformed input rejection and old deep URLs. Measure current and history separately. Do not edit historical tags or evidence, do not mix with S114, and do not activate partial publication until trusted main supports the new scope.

No model/API changes. No full-history regeneration on ordinary PRs (#588). 

## Implemented primitives (not yet activated)

- Scoped current static publication preserves exact history/steps tree entries and can retry a concurrent history-only update.
- Accepted-step projection binds one snapshot tag, archived source and exact qualified evidence from the archive commit. Only that step's content is emitted.
- History append renderer stages one step plus a compact record-index overview, and generates its legacy redirects. It does not stage old step Markdown.
- History tree composer appends the new HTML and redirect trees, retains old step and asset identities, merges sitemap URLs, and rejects replacement of existing asset blobs. The trusted append publisher checks the captured history tree lease and immutable snapshot tag, and retries disjoint current publication.

The published history currently has 84 stable and 113 development step directories but no record index. Explicit bootstrap/migration is still required; no normal workflow has been switched to these primitives. Actual Hugo output validation, source/ref authority, independent dispatch, projection scope migration and promotion behavior remain integration work.

## Current publication scope

PR #593 integrates the qualified #589 dependency without overlapping files. The independent current document producer emits an explicit scope=current manifest and no history-content. Trusted acceptance and composition check that scope and reject historical route overlap, missing full-history output, or a scope mismatch. The same explicit current-only switch is passed through input preparation, projection, acceptance, composition, rendering and static publication. Legacy full-lane operation remains available for migration. The workflow switch CBPF_INDEPENDENT_HISTORY is opt-in; do not enable it until both lane tools and trusted main support the scope and the independent history index/update path has been qualified and bootstrapped. Test-lane publication remains unchanged.
