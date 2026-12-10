# Change 0273 — Trusted Pages reader compatibility for legacy register relocation

Issue #549, Change 0270. Maintainer-approved relocation of frozen technical
migration metadata; integration window approved 2026-12-07. Deliver the
already-qualified reader compatibility portion of #550 to trusted main
before moving the register on dev. No stable CAD promotion, change to
qualification configuration, data relocation on main, or snapshot rewrite.

The Pages input fetcher and generator share one exact index-path selector:
`modules/archive/data/legacy-snapshots.json`, `docs/history/snapshots.json`,
or `docs/dhf/history/snapshots.json`. Reject simultaneous layouts. Keep
current-only selection restricted to the required comparison source; retain
full explicit maintenance, pinned tree validation, shallow input fetch and
legacy sources lacking a snapshot tag.

## Plan and acceptance

1. Confirm all four pre-change Pages implementation/test blobs on stable
   main match the approved dev candidate's base. Reuse the four exact
   reviewed #550 replacement blobs; no separate fork of reader logic.
2. Run independent Pages tests, actual current-only preview and exact
   full stable primary qualification. Real Git fixtures cover all three
   index paths, mixed-index rejection and a legacy tag-less comparison.
3. Merge only through owner policy. Verify permanent stable qualification,
   current-only Pages and unchanged history trees/evidence provenance.
4. Proceed with #550 on dev only after compatibility is established.
   Preserve all 83 register entries and both equivalence blobs byte-for-byte.
   No historical rendering or active step acceptance is triggered by moving
   this metadata alone.

The original migration and archive-verification logic on each historical
source remains authoritative. This change only extends the trusted Pages
reader's supported source layouts.
