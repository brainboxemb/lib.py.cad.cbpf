# S76 — individual sketch entity transformations (proposal)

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

S75 urgent #317 repair precedes S76 transformations; S77 Tube family, S78 Revolve, S79 Loft, S80 HUB75 qualification, S81 Sweep. Native Pipe deferred without a reserved step.

## Concrete consumer evidence and distinction

Production Forge #678 and catalog #321 already request associative mirror-of-mirror with a single closed XZ guide as source. Current catalog `scpf/center_family.py` blob 6daa068b0182cbe94a2c6b49b50fd154a3d1aff9 `_author_center_guides` duplicates four profiles, each six center/end arcs and four lines. Current DEV Sketch.mirror accepts Shape2D or a prior SketchPattern, but qualified native examples use attached circle holes. First qualify the existing associative operation on the actual curved source and mirror-of-mirror; do not reimplement it. For independent copy, preserve immutable authored dimensions and names; a cloned handle must have a distinct sketch entity index, with move updating only that index. Proposed fluent mirror/rotate/at on that independent entity are separate from associative `sketch.mirror` and must have reviewed pivot/axis semantics. Do not silently duplicate numerical vertices. Join disconnected guide regions onto the base in one native feature rather than relying on unsupported standalone multi-body extrusion. The guide is closed; general open paths are not a dependency. If the existing exact symbolic three-point arc representation is insufficient, qualify only the bounded center/end arc contract within this step, subject to API review.


Roadmap clarification 2026-12-03: reserve S76 after S75 edge provenance repair; no preceding standalone open-path step. Filename retained to preserve links.
