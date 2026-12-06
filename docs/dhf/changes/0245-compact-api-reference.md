# Change 0245 — Compact API Reference and Cheatsheet

Maintainer approved continuation 2026-12-06. Issue #563; follows #558/#561.
The current API landing duplicates all operation bodies, and Cheatsheet
duplicates runnable examples. The rendered Development landing has two H1s,
as do the category pages and Cheatsheet. The full API root is approximately
2.28 million HTML characters before this change.

## Scope and design impact

- Current Stable/Development reader and current candidate previews only.
  History retains the existing renderer behavior. Do not edit archive refs.
- Keep API Reference as the title and use a compact category/operation index
  with direct links to detailed category pages. Keep every existing root
  operation and geometry fragment as a visible compatibility index entry.
  Retain existing category-heading fragments and category routes.
- Cheatsheet retains syntax and summary tables, with links directly to the
  detail category (or geometry page). Examples, usage, signatures, parameters
  and evidence remain on the linked API pages; do not duplicate code blocks
  on the Cheatsheet. Retain the old Examples section anchor.
- Use one H1 from Hugo page metadata, keep original heading fragment IDs.
  Reuse existing validated presentation grouping, stable operation IDs and
  existing template/shortcode. No additional authoring format or link map
  maintained by hand. Preserve the legacy planar move compatibility link.
- No CAD semantics, tests of geometry, qualification gates, publication
  workflows, evidence data schema or historical artifact changes.

## Implementation and verification

1. Record approved change before implementation. Use the existing compact
   rendering path for current pages only; keep historical/default rendering.
2. Unit-test root compatibility anchors, direct category/geometry links,
   nested categories, the legacy planar move, retained detail and unchanged
   historical output.
3. Independently audit rendered current main/dev/candidate pages against the
   canonical operation IDs and categories: exact direct links, compatibility
   anchors, available detail pages and one H1. Use the existing reader audit
   and Pages preview; compare actual generated HTML sizes before/after.
4. Qualify through existing Pages owner and required merge policy. Check
   integration boundary with the modeling track. Verify published Development
   pages before declaring success. Desktop/mobile visual review remains
   separate from HTML validation.

Status: approved design, implementation not yet qualified.

## First candidate evidence

At `a43d2977`, independent modules run 47675357053 passed.
The complete rendered Pages run 47675357114 passed: main 158 destinations
and dev/candidate 166 destinations each, across 21 detailed pages; all
audited operation and geometry compatibility anchors and direct links
were retained. Both independent lane renders also passed. Primary run
47675357113 rejected two exact Ruff format differences; downstream native
evidence validation therefore did not have native results. Apply only
the reported formatter corrections and rerun required qualification.
Renumber this record to 0245 to avoid the parallel Shell test workstream's
0244 reservation (#564). No merge or publication yet.
