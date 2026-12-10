# Change 0263 — Separate Sheet Metal and Plastic in the current API reader

Issue #585; maintainer request 2026-12-06. Reader-only improvement, independent of S114.

## Design impact

The contract source files remain under api/modeling/features with their existing IDs. They are used as stable keys by specifications, tests and revision-bound evidence. The current reader groups the seven sheet-metal operations and six plastic operations in their own top-level categories. Ordinary extrusion, fillet, shell, patterns and other shared features stay in Features. This is presentation only, not a new modeling contract or a material assignment mechanism.

Use one current Pages classification for the compact API, Cheatsheet, shape overview and current Hugo projection. Preserve legacy features-page anchors as links to the new details, without duplicate operation descriptions. Retain the root API anchors and all specification and example identities. Do not modify the historical renderer, archive, or product files.

## Work plan and acceptance

1. Introduce the bounded reader classification and render the two category pages.
2. Keep old deep links and direct cross-links from Examples and Workspace working; verify root and Cheatsheet links.
3. Test exact category membership, unchanged source data and historical rendering. Qualify through existing Pages source-only, real lane and browser checks, and independent module / primary qualification. No additional CAD execution by Pages.
4. Refresh against dev and merge only through the repository policy at a safe integration boundary. No step advancement, stable promotion or change to accepted snapshots.
