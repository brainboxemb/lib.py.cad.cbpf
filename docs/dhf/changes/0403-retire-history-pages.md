# Change 0403 — Retire historical website publication

Issue #936; maintainer approved 2026-12-11. Baseline DEV
`3f6aeae2196501c79bfe29f46eea8006ca330cd1`. Supersedes the
compression investigation in draft #937; none of those experimental
renderers, loaders or migration tools will be merged.

## Decision and scope

Publish only the current Stable, Development and TEST documentation.
Retire the historical website, including the main/dev history and
steps compatibility routes. TEST steps belong to the current claim and
remain unchanged. Historical snapshots, source, release tags, build
evidence, maintenance qualification and archive publication remain
unchanged. Historical source and evidence remain available through
their GitHub revisions. No modeling step or primary gate change.

The complete published Git-tree inventory at
`5381a4d97b6bdd6a0be1fe1add53cdd045091ad9` (parent
`c9ec232c3eee0614511ff69d94254007057861a7`) contains
2,110,242,005 bytes and 17,263 paths. The four obsolete route trees
account for 1,844,897,274 bytes and 15,604 paths. The exact retained
inventory is 265,344,731 bytes and 1,659 paths. This is a measurement
of existing paths, not a deployed candidate or a new render.

## Ordered implementation and acceptance

1. Remove independent History scheduling, dispatch, producer and
   publication entrypoints. Retain the archive and qualification jobs.
2. Ordinary trusted current lane publication replaces its own old
   history and steps trees under existing source and Pages leases.
   No bootstrap is required. Reject attempts to publish new History
   content in either current lane. TEST step paths remain valid.
3. Remove obsolete history projections, rendering, tests and active
   documentation. Keep unrelated tests and historic change records.
   Current pages link to the retained qualification and source
   revisions rather than removed website routes. Coordinate trusted
   default-branch workflow promotion; preserve existing interfaces
   needed by selected historical or candidate source checkouts until
   their compatibility is established.
4. Verify both lane replacements, unrelated tree retention, rejection
   of stale/concurrent writes, fresh publication, all affected module
   gates and real current-reader browser checks. Re-measure complete
   generated output, then verify actual GitHub Pages deployment at the
   accepted published revision following authorized promotion.
   No direct generated-ref modifications. Retain the former commit as
   historical data, not a supported deployment rollback.

Dependencies: Pages, CI, existing owner command workflow and exact
Git publication helpers. No new workflows, external packages or
browser loaders.
