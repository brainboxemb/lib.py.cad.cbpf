# Topology references and attached sketch preparation (#121)

Status: Faces vocabulary and Shape-only receiver approved. Selection policy and detailed S25 contract proposed for review; see [change 0048](../changes/0048-shape-face-selection.md) and [change 0049](../changes/0049-sketch-support-through-cut.md).

The existing Shape cardinal references are construction datums, not
native topology. For the MFT use case we need a real face on the
completed solid, followed by a native sketch and through cut. Do not
change the meaning of existing shape.top.

## Native reference evidence (SolidCraft 0.50.0)

The versioned command reference in brainboxemb/tool.cad.reference
contains model.faces(body) with observed face index, name, exact
history indicator, area, centroid, plane_normal, point and optional
cylinder information. Index can change after rebuild. The centroid
is not necessarily on the face; the returned pick point is the native
selection coordinate. A semantic query should fail on no result or
ambiguity rather than picking the first result.

sketch.create accepts plane={face:[x,y,z], body, index, path?, fixed?}.
Its result includes attachment (exact_face, internal_legacy_face, or
fixed), the sketch feature ID and projected-edge link if present.
Do not use fixed=true to simulate an associative sketch. Turn automatic
edge projection off explicitly if the intended profile consists solely
of authored entities. Verify frame origin, normal, tangent axes and
component ownership from actual native geometry.

## Proposed review sequence

S24 (provisional): select a unique planar native face on a realized
box, moved box and Boolean result. Decide the public selector
separately. Neutral intent references its source and semantic
criteria; backend resolves observed identities. Do not expose a
guessed backend index or cache face indices across rebuilds. Prove
missing, ambiguous and nonplanar diagnostics and actual pick position.

S25 (provisional): native face-attached sketch of a circle, then native
through cut in the source body, without re-creating the source or
converting to a fixed world plane. Prove actual placement, volume,
history, save/reopen and correct attachment after a suitable
upstream edit. Review native extrusion target/through extent contract
and preserve independent profile semantics from S12. Shape copy
dependency work (#122) may inform ordered scheduling; do not make a
general query engine until the concrete dependency requires one.

Then review sketch patterns and explicit profile selection together
(#103): one seed circle, 9 by 7 grid at 76 mm, include/exclude indices,
native associative pattern and exact hole count/positions. Separate
selection and constraint/parameter design reviews as needed. The Shape.face(Faces.TOP) vocabulary and receiver are approved; other public method contracts require review.

## Approved selector vocabulary; detailed policy for review

Reuse the production cardinal Faces vocabulary (TOP/BOTTOM, LEFT/RIGHT,
FRONT/BACK) for actual planar surface selection. A possible authoring
form is:

~~~python
plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8)
# Through-cut syntax still to be reviewed separately.
~~~

This extends the existing Sketch(plane=Plane.XY) entry point rather
than inventing an additional sketch placement API. Shape.face returns
neutral selection intent, not a resolved native index. The frontend
must not query a CAD runtime. Distinguish Faces from existing Anchor
and shape.top construction references. Review whether cardinal matching
means owner-local axes or shape-local orientation; propose owner axes
for the first proof, with rotated/noncardinal faces deferred. Production
Forge chooses the largest matching planar face; do not silently inherit
that policy. Propose explicit ambiguity failure for multiple candidates
and review a deliberate selector refinement when a real case needs it.

## Smallest useful dependency proof

S24 can validate the typed selector, native query and exact observed
binding in an isolated test before exposing another execution API. Avoid
an independent public Forge.resolve_face API until a consumer requires
one. S25 makes the first user-facing native attachment consumer. The
current planner tracks observed body results within one solid group;
a face query must be ordered after its exact source realization and
before sketch.create. Never realize the source twice. Keep that binding
scoped to the execution/session, not an IR index or native name embedded
in authoring code. Reuse S21 identity tests where relevant (#122).

SolidCraft solid.extrude supports through_all=true (or extent=through_all),
operation=cut, targets=[observed body], sketch=[observed id or name] and
profiles. A cut from an attached face should target its source explicitly,
not all intersected bodies. Check negative direction into the material
from the observed outward normal. Existing standalone extrusion length
semantics remain unchanged. Review how to express the native through cut
and target in the public API without a direct Hole shortcut. Do not select
a fixed numerical distance just to pass the MFT example.

Acceptance includes a moved asymmetric body, an upstream Boolean that
changes the top surface, two matching planar faces (reject ambiguity),
no matching face, and a scripted native pick point different from the
centroid. The attached-sketch proof must check native attachment mode,
actual cut target and exact through extent, preserved neighboring body,
measured geometry and save/reopen. No general topology indexing or
persistent query engine is authorized by this proposal.
