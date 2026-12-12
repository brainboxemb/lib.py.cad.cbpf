# Step0149 — Sketch geometric constraints (Draft)

[Change 0415](changes/0415-sketch-geometric-constraints.md), #947 and #957.
S148 permanent primary and exact archive verified.

## Design

Extend the existing internal sketch relation contract with typed geometric
operands and exact observed reference binding. Preserve old serialization,
coordinate-driven sketches and the public API. Qualify explicit constraint
creation; point merge replies remain outside the first implementation.

## Verification

Direct neutral IR, controlled command and response tests, and measured
closed and open sketch geometry with parameter changes and reopen.
Execution evidence pending.
