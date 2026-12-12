# Step0140 — Standalone extruded lettering (Draft)

[Change 0406](changes/0406-standalone-text-extrusion.md), issue #944.
S139 was accepted at fe15634f; its exact snapshot is 242fa0f5.

## Design

Keep Text2D and Sketch.extrude unchanged at the public signature level.
For one independent text entity, select its observed material regions and
extrude them together. Retain the editable sketch and each actual new
body identity. Do not select enclosed letter openings as material.
The ordinary single-body response requirement and owner ledger remain
in effect for other operations. Independent lettering is a terminal result.

## Production comparison

Pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1 does not
export Text2D. This is a CBPF capability extension, not a production
parity claim. Existing attached lettering remains unchanged and existing
models need no migration. Production Forge is unchanged.

## Limits and verification

One printable ASCII text entity, standard sketch plane, finite one-sided
extrusion, no mixed geometry, no single body name or subsequent single-body
operation. Preserve signed direction and editable height, baseline and depth.
No font conversion or new body collection interface. Focused run
48953521382 passed all 18 selected SolidCraft cases, including six new
standalone lettering cases. Full Ready verification and acceptance remain
pending.
