# Change 0194 — Independent history site

Maintainer approved 2026-12-05, #467. Current qualified documentation and
development history are separate Hugo projects, with shared Hextra assets
and templates. Publish both in one atomic gh-pages tree. History has no
search; current search excludes PR previews. No historical source, archive
tag, CAD contract, or qualified evidence changes.

## Plan

1. Compose qualified #458 and focused/render-qualified #466 on an independent
   temporary branch; preserve both original branches. Generate current
   documentation and per-lane history Markdown separately from the same
   pinned Git refs. History uses each exact step's source/evidence and
   includes only known steps; do not fabricate acceptance for missing evidence.
2. Stage current and history Hugo roots using shared theme inputs. Render
   history at /history/ and /dev/history/, with a return to the corresponding
   current lane. Keep /pr/ separate from history and excluded from search.
   Retain old /steps/ deep routes via redirects preserving fragment/query.
3. Validate actual HTML route inventory, redirects, current search JSON
   and qualified provenance. Test both current and historical layouts,
   legacy latest-step fallback and unchanged historical source links.
4. Qualify cheaply first, then coordinate with the modeling owner for
   combined exact-head primary qualification and a compatible archive
   boundary. No standalone merge into frozen S95. No direct merge API.
5. Measure current/history build costs independently. The initial renderer
   may build both in one workflow; separately reusable output/cache is
   a subsequent measured optimization, not a claim of implemented caching.

This is a presentation and delivery change (REQ-005/008/021/025), not a
second history registry or new permanent branch. Use the existing archive
index, build evidence manifests and shared publication freshness guard.

## First actual split-site qualification and S96 synchronization

Candidate 0781baff passed focused run 47523724515 (65.6 s) and actual
Hugo run 47523724473. Compared JUnit with permanent S95: 25 added
tooling cases, zero lost/changed identities or outcomes. The actual
HTML ZIP 15934652466 has a 912,714-byte search index, 63 current pages,
zero historical/PR routes (previous 59,065,398 bytes / 2,492 pages).
All 2,377 old historical HTML routes resolve to the new exact paths,
including redirect query/fragment retention in the generated script.
Hugo: current 4.943 s, stable history 0.120 s, dev history 186.676 s.

The dev archive is still too large: 1,609 global mobile-sidebar links
are repeated in each page, while desktop navigation is already
step-local. The initial history HTML is ~5.05 GB uncompressed and RSS
~256 MB. Use Hextra's existing sidebar.exclude parameter only on
history step roots, retain the step-local desktop tree, add a small
history-only navigation partial for all viewport widths. Disable
generated RSS in the history project (archive browsing, not news
syndication); old HTML routes remain supported, old RSS feed URLs are
not part of this compatibility promise. Add the source milestone
heading to the overview, with an explicit unavailable fallback, never
infer scope from a later revision. Measure actual archive output again.

S96 #461 merged via shared squash policy at 4b84ba1b. Synchronize this
independent candidate with the exact source: move the nine new/changed
formal files into DHF byte-for-byte, preserve source/API/examples/tests
except the already qualified Configuration screenshot commands, preserve
the restored governance section and its history record, reconcile the
active plan and design-log links. Cheap qualification on S96 first;
do not replace its permanent snapshot or merge without the next
compatible acceptance boundary.

## Optimized actual History build and reuse design

Exact head 8c7a65f8 passed S96-focused qualification 47525304249 and
Hugo preview 47525304231 (artifact 15935168252, ZIP CRC clean).
Actual current search: 64 pages, 943,409 bytes, no history/PR entries.
Dev history HTML 524,467,869 bytes versus 5,053,906,176 bytes before
step-local navigation (89.62% smaller); actual Hugo render 61.518 s
versus 186.676 s. The previous 2,377 historical HTML routes all survive;
56 new routes for S96, total 2,433, all correct legacy redirect targets.
Every historical page has only three global mobile menu links; the 2,431
step pages each have their own compact local navigation (no foreign step
links). No historical source/evidence modifications. Dev overview has 96
rows; two source headings unavailable, explicitly left blank.

Implement optional whole-lane reuse from the already published immutable
gh-pages commit (resolved once from origin/gh-pages). Do not use shared
Actions caches or PR-generated content for a permanent publication. Key
by exact generated history content paths/bytes, staged history configuration,
shared theme inputs, pinned Hugo/Go versions and lane base URL. Include
the renderer source bytes; changes to current-only content need not
invalidate history. Reuse only a matching versioned manifest, with complete
expected HTML inventory; otherwise render the lane normally. Archive the
selected Git tree, not arbitrary local files or a moving ref. Preserve
publication freshness checks and regenerate compatibility redirects.
Add real local-Git tests for a hit, changed content/theme/tool/base,
missing/incomplete cache, and no-cache fallback. Measure cold build and
actual warm reuse separately; do not claim warm CI speed before observed.
A changed cumulative evidence commit can change the entire lane's links;
per-step reuse across new accepted milestones is outside this change.

S96 archive tag 224c361d is now present. Candidate synchronizes the
subsequent documentation-only dev commits through 970050d9, retaining the
new Forge-owned merge policy (#470), accepted S96 status, S97 split design
and updated authoring guide. The forward S97 proposal lives in notes/planning
with corrected links, not in the formal specification authority. No S97
implementation or merge-policy source edits are made by this workstream.

## Offline visual check of actual optimized HTML

Chromium at 1440 and 390 px, light/dark, showed no document overflow
on current, history overview, S95 overview and Configuration. Two
presentation defects remain: current landing repeats the H1 from its
front matter and the History table wraps step numbers. Remove the
redundant Markdown H1; give the archive overview first column a scoped
minimum width/no-wrap. Include explicitly parked steps (from the existing
archive policy constant) as non-linked rows, not invented snapshots.
The previous visual check is offline, without theme JavaScript navigation.
The first reuse implementation attempt failed only Ruff exception-tuple
formatting; apply the exact diff and rerun cheap tests.
