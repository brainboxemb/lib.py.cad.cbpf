# Step0108 — Native drawing parity

Candidate #522 / Change 0227. Accepted S107 archive:
`snapshot/step0107` dc18a8448bc26abc7b377490ef59a676cc71464c.
Production reference: brainboxemb/lib.py.solidcraft.forge
`538faa7e999b5b40c111d1a7c105bbceb15c7ce5`.

The final model owns neutral drawing declarations targeting exact root
occurrences. Component definitions and placement semantics remain unchanged.
Production drawing values, four standard views, paper layout, properties,
title block, revisions, dimensions and notes are being restored. Standalone
with_drawing returns the same component, not a synthetic assembly. Explicit
create_drawing/create_drawings, inspect_drawing and unified export are the
approved execution interface; geometry execution does not create drawings.
Native IDs remain adapter-private. The current result owns the current
design; STEP/STL export represents the active design rather than a subset.

Unqualified candidate: native output behavior, symbolic pick initial-value
compatibility, export quality options and source documentation coverage need
verification. Host-owned external document changes outside the embedded
connector cannot be observed by session generation alone. Custom templates,
new dimension types, flat pattern DXF and unfold/refold remain deferred.
Consumer adoption, publication and test-infrastructure audit are separate.
