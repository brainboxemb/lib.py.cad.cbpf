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
