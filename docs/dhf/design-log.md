# Step0147 — Sketch entity and reference contract (Accepted)

[Change 0413](changes/0413-sketch-entity-reference-contract.md), #947 and #957.
S146 permanent primary, Extended and exact archive verified.

## Design

Resolve semantic references relative to the existing immutable SketchIR
and its original authored geometry. Closed and open connected curves
share existing endpoint indices; arc centers, whole round curves and
local datums have explicit kinds. Reject foreign, ambiguous, generated
or unsupported references. No second geometry graph or runtime registry.

Production Forge `bd9f4a4749c72be115eec78637ebf75667770cb1` uses
SketchPointIR, SketchLineIR and SketchRelationsIR with sketch-local
indices. Preserve the principle while using CBPF's existing contour and
open-chain members. Public line relation authoring and solver binding are
not yet restored. No change to public API or existing serialized sketches.

## Verification

Source-level identity, connectivity, datums, malformed addresses and
existing wire compatibility. Existing CAD cases remain unchanged.
Focused 48986837871 and Ready 48986966494 passed. Permanent primary
48987547239 passed with 1605 unit, 479 source integration, 539 tooling and
651 CAD cases. Accepted source `4fbaef3e`, evidence `3d5ff11e`, and
`snapshot/step0147` at `5f94f6a5` verified. Extended 48988217324 is separate.
See [final review](history/reviews/step0147-sketch-entity-references.md).
