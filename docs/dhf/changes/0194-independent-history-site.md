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
