# S74 — individual sketch entity transformations (proposal)

Status: priority approved 2026-12-03, #303. Public syntax to review.
Consumer motivation: HUB75 couplers, especially Center Coupler #180.
Existing S70 Shape2D supports move and planar Booleans; Sketch already
supports native mirror and linear/rectangular/circular patterns. These
are retained; the gap is individual entity authoring and composition.

## Scope

Prioritize independent copy and mirror of Polygon2D and Path2D in the
same sketch. Review rotate and absolute at for consistency with 3D
Shape, without assuming that sketch entities have the same origin or
ownership semantics as solid bodies. Use real coupler cases to choose
the minimal useful contract. Proposed spelling for discussion only:

    polygon.copy().mirror(Axis.Y)
    polygon.copy().rotate(180).move(x=...)

An independent copy must not consume or move the original. Establish
whether mirror/rotate replace the receiver or create a new entity;
prefer consistency with existing Shape2D move and explicit copy.
Preserve symbolic coordinates, named vertices and segments, arc
orientation, corner radii and native editable history. Review exact
axis versus reflection-line convention, pivot, local coordinate frame,
and whether native sketch copy/mirror operations provide the required
association. Do not silently use evaluated coordinates or approximate
arcs. Keep neutral IR and existing native patterns separate.

## Acceptance

Use real HUB75 geometry from the pinned consumer source (#180), including
diagonal symmetry, asymmetry and exact source/copy ownership. Qualify
both sketch geometry and downstream extrusion/cut volumes, symbolic edits,
save/reopen, unchanged original and native curve lineage. Verify cross-
sketch ownership errors and unsupported cases fail closed. No blanket
API parity claim or new sketch offset/post-construction fillet/chamfer
in this step. Those are separately deferred #304.

S75–S79 retain Tube family, Pipe, Revolve, Loft, Sweep in order.
