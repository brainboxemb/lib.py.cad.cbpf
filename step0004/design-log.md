# Step0004 design log — Typed Boolean and placement intent

Retrospective record based on this snapshot's README and repository design decisions. Added during S6; no historical implementation change.

## Accepted decisions

Ordered BooleanIR and TranslationIR preserve the authored tree. + and | mean union. Relative move records intent only.

## Limitations at this step

Both inherited backends reject new join and move intent. Parallel frontend and IR classes are historical.

## Follow-up / supersession

Execution and common immutable ShapeIR are introduced in S5 (change 0016, #33); cut/intersect follow in S6.
