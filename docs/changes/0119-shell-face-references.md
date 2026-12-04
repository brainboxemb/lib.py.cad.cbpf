# Change 0119 — Step0087 shell face references

Approved continuation 2026-12-04; #327. Accepted S86 remains frozen.
Consumer: Basic Plastic Enclosure Pi, CAD #376/#377; native Boss family
is a separate S88 change (#326).

## Ordered design and acceptance

1. Observe exact native topology before/after an inward shell on the actual
   consumer-shaped rounded box. Establish whether original exterior face
   names survive and whether generated interior offset faces have exact
   history identity. Prove native attached sketch links and finite cuts
   across saved thickness, height, width, depth and corner-radius edits.
2. Select explicit shell-relative face identity by original source cardinal
   and inner/outer intent, not largest area or world-coordinate guesses.
   Proposed public spelling: `enclosure.face(Faces.INNER_BOTTOM)`,
   `Faces.OUTER_FRONT`, etc. Keep existing cardinal selectors unchanged;
   review all cardinal-only consumers before extending the enum. Native
   face names stay session-local. Removed/ambiguous/split faces fail closed.
3. Reuse shell execution's pre-shell observation and existing face resolver
   / exact native attachment. Qualify public attached text engraving and
   one-sided connector cuts, exterior underside, missing openings and
   existing selector regressions; use exact outer rim adjacency if supported.
4. Full exact-head qualification, permanent dev evidence and immutable
   snapshot. Actual Pi STEP comparison is consumer-owned; do not claim
   full Pi or Boss support from the isolated shell case.

No alternate shell geometry, hardcoded face picks in production, new
backend IDs in neutral IR, or modifications to earlier snapshots.
The initial probe is in the implementation PR and will be replaced by
public contract regression coverage before acceptance.
