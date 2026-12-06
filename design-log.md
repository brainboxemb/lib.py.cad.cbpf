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

First green primary candidate eed5aa40 proved file/memory output and saved
face-dimension association (run 47656985434); the final candidate adds known
linear/radial dimensions, metadata checks and existing catalog STL options.
Use explicit num() for initial drawing picks instead of production's implicit
expression evaluation; native association survives subsequent edits. The
standalone SC memory export can change the active document filename; embedded
export is host-owned and unsupported in the guest. Host-owned external
document changes outside the embedded connector cannot be observed by
session generation alone. Final candidate qualification and artifact visual
review remain outstanding. Custom templates,
new dimension types, flat pattern DXF and unfold/refold remain deferred.
Consumer adoption, publication and test-infrastructure audit are separate.
