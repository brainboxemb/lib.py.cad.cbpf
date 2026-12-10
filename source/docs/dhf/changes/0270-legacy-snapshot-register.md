# Change 0270 — Move legacy migration data to owning modules

Status: maintainer-directed candidate, #549; no merge until deployment
compatibility is established. The original draft number 0237 conflicts with
an accepted change; use 0270 instead. S114 is already frozen.

Objective: keep technical migration metadata out of the product DHF.
Move the 83-entry legacy archive register byte-identically to
modules/archive/data/legacy-snapshots.json, and the two equivalence proofs
to modules/build/data/migrations. No data regeneration, no new snapshot
scheme, no product source/API/test edits.

Implementation: archive verifier accepts exactly one current/legacy path;
both Pages Git readers use the same path selection and reject ambiguous
indices. Preserve historical source compatibility for the two former
documentation paths. Reuse existing real-Git archive and shallow Pages
fixtures across all three layouts, including duplicate-path rejection.

Acceptance: identical blob IDs for all three moved records; archive
verification and actual Pages history source resolution retain original
commit/tree identities; current qualification gates remain intact.
No accepted evidence or tag update. The trusted Pages projection producer
on main currently reads the old index paths. Coordinate compatibility with
#525 before merging this relocation into dev; no unreviewed main promotion
or competing publication workflow. Independent module CI is supplementary.

## Synchronization with independent history

Rebased the relocation onto accepted S114 plus #593 (0fcb603f). The current-only reader and full maintenance reader now share the same exact legacy index selection as the generator. Preserve all blobless evidence fetch behavior, resolve only the required legacy comparison step in current mode and reject duplicate indices. Real shallow-origin fixtures exercise all three paths for both modes, including a legacy snapshot without its tag. All three relocated JSON blobs have the identical Git object IDs; no accepted snapshot or evidence change. The trusted-main #599 delivery and history activation must settle before merging the relocation. No concurrent integration with S115.
