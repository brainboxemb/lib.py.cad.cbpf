# Change Request 0463 — Reduce the stable documentation sitemap

## Objective
Submit only the current documentation entry points to search engines. The published MAIN sitemap contains 388 URLs; the approved route selection retains 38 on this inventory.

## Design and scope
Add a Hugo `site/current/layouts/sitemap.xml` template based on the pinned Hugo default. For the stable public base URL, keep the homepage, every API route, and the overview routes for examples, guide and specifications, plus cheatsheet, model-authoring and modeling-guide. Preserve the default sitemap metadata and page-level disable setting. Other publication bases retain the default selection. Leave history templates unchanged.

This is separate from Change 0458: do not modify any HTML template, robots directive, canonical link, navigation, local search, CAD API or CI architecture. No new milestone or dependency.

## Acceptance and rollout
1. Add the sitemap template and a focused fixture to the existing Pages tests.
2. Render the stable and development fixture. Verify exact expected sitemap URL membership and preserve page HTML; development selection is unchanged.
3. Run existing checks at the exact PR head and integrate through DEV merge policy. Stable promotion and live validation follow the existing release process.
4. Verify the live MAIN sitemap against the approved route rules; counts may vary with content changes.

Status: proposed implementation, verification pending. Issue #1163. Base: `65940a99031c01b5792153838997848739eaa6a1`.
