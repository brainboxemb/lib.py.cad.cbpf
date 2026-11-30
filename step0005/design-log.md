# Step0005 design log — Common Shape and composite execution

Retrospective record based on this snapshot's README and repository design decisions. Added during S6; no historical implementation change.

## Accepted decisions

One immutable ShapeIR stores geometry and local placement. BooleanIR retains operands. Forge coordinates execution; the real backend and session run with a native or scripted connector.

## Limitations at this step

Connected primitive unions must succeed in traversal order with one native body. Geometric moves are not separate native history features. Components, anchors and faces are not yet modeled.

## Follow-up / supersession

Mixed ordered operations in S6; multi-body and empty results are reviewed under #44. Anchor/face/component and history proofs remain deferred. See changes 0016–0018 and 0021.
