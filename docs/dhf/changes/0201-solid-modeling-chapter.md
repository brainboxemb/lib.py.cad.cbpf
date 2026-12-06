# Change 0201 — Hugo-native specification chapter and Pages architecture pilot

Maintainer approved 2026-12-05, following the cross-repository architecture
review in #479. REQ-005/018/021/023/025. This supersedes the earlier
Python family-renderer extension proposal. Do not extend generator.py with
another Python presentation engine.

## Reference and ownership

CAD exp 96aece2f uses native Hugo content adapters, module mounts and layouts.
Production Forge dev 912d0a44 uses a hybrid data/Markdown preparation pipeline
with native model layouts. Shared meta #1 and docs/hugo-pages-styling.md select
Hugo/Hextra and prohibit duplicated Python HTML generators. DEV retains
its separate current and history roots; Hextra is the shared shell.

- Documentation/verification modules: canonical structured contracts and
  observed evidence, including Markdown exports for non-website consumers.
- Pages Python: exact Git input selection, provenance validation, data staging,
  integrity checks and publication. No new HTML, Markdown table or shortcode
  string construction for migrated pages.
- Current Hugo content adapter: page creation, routes and chapter selection.
- Hugo templates/partials: chapter structure, examples, behavior, backends,
  verification and reader navigation. Author chapter ordering and introduction
  in site/current/data, not in the Python package. Preserve Hextra shell.
- History and shared PR evidence retain their qualified existing presentation
  in this bounded pilot. No migration of historical content or product source.

## Ordered implementation

1. Export existing enriched modeling/specification/verification data from
   current lanes and source-only/exact-evidence candidate previews into a
   staged JSON data directory. No duplicate semantic source and no CAD.
2. Stage repository-owned current content adapters and data with Hugo; do
   not modify source site files. Render one complete Solid Modeling chapter
   through a native content adapter and Hextra-compatible shortcode/partials.
   Seven S97 families: Box, round primitive dimensions, Tube, finite
   extrusion, Loft, Revolve, Boolean join-edge provenance.
3. First pilot retains existing family URLs, matrix, search and API
   presentation; chapter is an additional explicitly linked review page,
   excluded from search until compatibility routes are migrated. Older
   lanes lacking any pilot family do not get an invented chapter. Candidate
   is never accepted evidence; use existing diagnostic labels and exact links.
4. Test JSON handoff separately, actual Hugo build, all SPEC/BKS/VER
   identities and anchors, local links, exact source/evidence and unchanged
   history HTML. Review pilot before moving legacy routes/matrix/guide to
   the chapter or migrating other page types. No historical renderer change.
5. Subsequent slices migrate remaining current specification presentation,
   API/guide, landing and history data/presentation where justified. Remove
   superseded Python rendering only once equivalent routes and evidence
   are qualified. No broad rewrite or second frontend framework.

The initial pilot is a deliberate coexistence boundary, not the final
information architecture. Full primary and snapshot guard still required
before merging any executable change.

## First native current-only proof

Run 47544408625 job verify-current-templates passed at 103e5ac7. No history
fetch or CAD; initial checkout fetch 0.46 s, actual Hugo render 2.613 s.
Independent artifact 15942901769 CRC verified: 106 output files, chapter
has exactly 32 SPEC / 17 BKS / 55 VER anchors, zero duplicate HTML IDs,
59 distinct linked logical TEST declarations, source-only/diagnostic labels,
and its index link. Actual link audit passed. Search index contains no
candidate or pilot pages. This is a source-only proof, not permanent lane
qualification. Focused primary caught two isort issues before CAD; fix these
and prevent stale staged data on a repeated local generation. Synchronize
with #485 and observe the actual independent Pages-only module selection.

## Presentation review and correction

Exact head f51917e0 passed the full primary (47545111711, 191.0 s),
independent Pages and full render. Offline Chromium review of the actual
rendered HTML and CSS at desktop/mobile light/dark identified technical
backend identifiers in the right-hand contents, excessive initial
provenance text, an ambiguous qualified-source label for candidates and
verification summary styling inconsistent with the existing responsive
record grid. Keep the chapter's reader navigation and original anchors;
use existing disclosure and status styles, distinguish candidate source
from accepted release, and retain every qualification field inside the
source disclosure. Do not edit the shared history stylesheet. Extend the
render audit to reject technical IDs in headings or misleading provenance.
Repeat source-only Hugo and full preview checks at the corrected head.

Content comparison of the actual chapter with the existing qualified
family pages found two default examples selected in global operation order
instead of authored family API order (Tube and finite extrusion). Preserve
the canonical family order and guide override; independently audit the
actual rendered Python code against canonical inputs. Use readable record
titles with visible stable IDs in the detail panels, and show observed
case outcome counts rather than equating a mapping with passed tests.
This remains presentation only; existing family/API links stay available.

Source-only current-template run 47547548066 at 495bf09f passed the
anchor, canonical-code and local-link audit (Hugo 3.414 s). Artifact
15944281547 CRC verified. Offline Chromium at 1440 and 390 px, light and
dark, had no horizontal page overflow; each verification summary opened
successfully. No technical record headings remain in the right-hand TOC;
Tube and extrusion examples match canonical family order. Candidate badges
say not collected or unmapped, never passed. External assets and site JS
were excluded from this offline check. Restore compact human-readable
owner labels from the existing family view in Hugo data; retain the exact
owner ID inside each disclosure. Apply the exact Ruff diff before final
qualification. No shared stylesheet change.
