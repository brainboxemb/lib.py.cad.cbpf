# Step0148 — Sketch driving dimensions (Draft)

[Change 0414](changes/0414-sketch-driving-dimensions.md), #947 and #957.
S147 permanent primary, Extended and exact archive verified.

## Design

Use typed length and angle driving expressions and existing sketch-local
curve/point addresses. Explicitly opt in numeric seed geometry and fixed
point anchors. No new public modeling API; existing sketches and command
wire data remain unchanged. Bind actual returned curve identities using
the existing sketch executor, require driving dimension evidence and a
fully constrained result. Patterned, projected and mixed seed/coordinate
sources are deferred.

Production Forge `bd9f4a4749c72be115eec78637ebf75667770cb1` has scoped
segment selection and length/orientation relations. Reuse its ownership
principle; circular size and sweep are extensions, not assumed parity.
Public selection and seed authoring syntax remain for review.

## Verification

Neutral dimension/seed validation, exact controlled binding, and measured
line, circle and closed arc/chord witnesses with edited reopen.
Execution evidence pending.
