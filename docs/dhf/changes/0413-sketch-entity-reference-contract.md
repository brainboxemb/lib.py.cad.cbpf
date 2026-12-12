# Change 0413 — Sketch entity and reference contract (S147)

Status: accepted on DEV in the maintainer's 2026-12-12 S147–S153
modeling sequence. [Final review](../history/reviews/step0147-sketch-entity-references.md). Refs #947, #957, #138, #780.
Baseline DEV `a0f51d34dcae831960ced3666fe6c39255910781`; accepted S146 source
`a83d22e711fe6c396de14fe66989fc1622db099e`, permanent and Extended
qualification and exact archive verified.

## Objective

Define how an authored sketch relationship refers to a particular curve,
point or sketch datum. The current closed ContourIR stores ordered
vertices and line/three-point arc segments; OpenChainIR stores ordered
points and line/tangent-arc segments. SketchIR owns entity indices.
Existing VertexReference/SegmentReference handles are for named contour
boundary selection, including generated fillet names, and remain intact.

The new internal contract will resolve a semantic reference against the
same authored sketch, rather than a SolidCraft curve ID, displayed name
alone, coordinate coincidence or BRep edge. Reuse the existing tuples,
not a second point graph or runtime registry. It is preparation for
driving dimensions and constraints; no public Python modeling signature,
current sketch serialization, command sequence or geometry changes.

## Contract

| Reference kind | Source / member | Meaning |
| --- | --- | --- |
| curve | entity index + authored segment index; open chain + segment index | One original line or circular arc; indices exclude generated fillet boundaries. |
| vertex | entity index + vertex index; open chain + point index | One exact unrounded connected point. Closed wrap and adjacent endpoints share one point. |
| center | entity index + arc segment index; open chain + tangent arc segment index | The semantic center of that authored arc, not a computed coordinate or an assumed backend point ID. |
| curve / center | circle or ellipse entity index, no member | Entire authored curve or its center. |
| origin / axis_x / axis_y | no entity or member | Local sketch origin or local principal axis, not a world reference. |

The initial implementation deliberately covers closed contours, open
chains, circles and ellipses, plus local datums. Other primitives,
generated corners and pattern members require explicit semantics before
being exposed as selectable constraint targets. The theoretical vertex
of a rounded corner is not a physical solver endpoint; reject it in this
contract rather than silently substitute a trimmed point. Curve endpoint
references normalize to the existing shared vertex; no endpoint copies.
The three-point arc through coordinate is an input, not automatically a
selectable solver point.

Use a small immutable internal SketchReferenceIR with kind, entity index
and member index; the index is relative to the containing SketchIR, with
no entity index for the sole open chain or local datum. Bind exact source
object identity before encoding the local reference, reject foreign and
ambiguous duplicated sources, and validate kind/member against the
containing sketch. Named authored members may normalize to their exact
local index; never use the expanded boundary-name index. A neutral
relative reference is not a transferable frontend owner handle. Future
public authoring must check sketch ownership before encoding it. This
step does not choose public constraint syntax.

## Production comparison and impact

Pinned production Forge `bd9f4a4749c72be115eec78637ebf75667770cb1`
already has SketchPointIR, SketchLineIR and SketchRelationsIR with
sketch-local indices, plus SketchSegmentHandle and line orientation /
length / coordinate dimensions. Preserve this local-reference principle.
CBPF extends the internal vocabulary to its existing closed and open
contour topology, arc centers and local datums without replacing the
existing geometry representation. Public relation authoring, solver
binding and wider production compatibility remain deferred to later
steps; do not claim parity from this internal change. No migration
or production Forge change.

## Ordered acceptance

1. Record this contract and the approved execution order before code.
2. Add direct IR tests for exact member references, same-point endpoint
   identity, closed wrap, independent equal geometry, owner mismatch,
   name collision, open chain terminal point, center type validation,
   local datums, malformed indices, generated fillet exclusion and
   unchanged existing sketch serialization. Test source semantics only.
3. Implement the internal reference owner using existing IR. No public
   wrapper, solver or alternate geometry path. Keep the existing named
   solid-edge reference and pattern-source contracts unchanged.
4. Cheap static, unit, source and documentation checks; then normal
   full Ready qualification, owner-policy DEV integration, permanent
   primary publication and exact snapshot. Existing CAD cases remain
   unchanged; no new geometry case is necessary for a source-only
   reference contract.
5. Prepare S148 driving-dimension design independently during CI.
   Begin its implementation only after S147 archive and review of its
   public/IR contract. Record limits and evidence in final review.
