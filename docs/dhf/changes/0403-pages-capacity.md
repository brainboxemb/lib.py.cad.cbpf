# Change 0403 — Pages capacity recovery

Issue #936; maintainer continuation approved 2026-12-11. Baseline DEV
`ce6a2b6ea9dc87e1b901057a7c6910fc013dd49e`. Independent infrastructure work;
no modeling milestone, runtime change or qualification policy change.

## Problem and measured baseline

The failing Pages revision `53902f9ac29aa15ee273dde5bcf99bc1c06b5b98`
contains 2,092,624,396 uncompressed bytes and 17,120 files.
GitHub documents a 1 GB site limit and a ten-minute deployment timeout.
The compressed upload succeeded; hosting synchronization timed out.
Server-side causation is not exposed.

History contains 1,823,421,368 bytes. API roots alone account for
306,715,005 bytes; API category/type pages account for 530,106,833 bytes.
The milestone landing pages account for 434,915,798 bytes.
Of 137 common milestone records, 22 have equal explicit snapshot,
source and evidence identities; 115 are legacy tree-bound records.
The matching DEV step trees contain 310,795,343 bytes, before redirects.
Matching routes or qualification totals are not identity proof.

## Ordered work and acceptance

1. Measure the complete published Git tree at the existing trusted hosting
   refresh command, using GitHub tree metadata, not compressed artifact
   size or a single lane. Report path-based totals and the measured tree
   identity. Count identical blobs once per published path. Report a warning
   above 900,000,000 bytes; do not request the optional hosting refresh
   above 1,000,000,000 bytes or with incomplete inventory. Preserve the
   optional refresh failure behavior and distinguish request acceptance
   from actual deployment success. This cannot prevent GitHub-managed
   automatic deployments or establish a hosting result.
2. Compact only the API landing page of newly projected accepted History
   steps. Keep the existing category/type pages, provenance, API root
   operation and category fragments, and cheatsheet routes. The root
   index links to existing detailed pages rather than duplicating examples,
   parameter tables and support evidence. Do not apply current reader
   recategorization to old records. Compare full and compact output
   inventories; exercise real Hugo fragment links. Preserve current and
   TEST presentation. Use the existing history producer and tests.
3. Investigate compact milestone overviews and cross-lane reuse with exact
   identity proof; keep the original historical source and evidence
   available. Resolve legacy records individually before any consolidation.
   No existing historical tree replacement in the initial slices.
4. Compose a complete candidate, including the other lane and TEST. Require
   at most 900,000,000 bytes, retained milestone inventory and exact
   source/evidence access, preserved routes/fragments and browser checks.
   Review the migration design before activation; do not rewrite accepted
   snapshots or generated refs directly. Verify the actual hosting deployment
   for the candidate commit. The current published site stays intact until
   the candidate passes the relevant checks.

Dependencies: existing Pages and documentation modules, trusted MAIN
publication entrypoints and GitHub tree metadata. No new workflow,
permission, external dependency or CAD execution. Preserve existing
qualification and merge gates. Promotion and historical migration are
separate from initial implementation.
