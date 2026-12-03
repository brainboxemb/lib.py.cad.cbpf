# S74 — native sketch modifiers (proposal)

Status: deferred at low priority (#304), maintainer decision 2026-12-03.
Historical S74 proposal retained for reference; S75 is now Sketch Transformations (#303).
No reserved step or new public contract approved. Revisit on concrete consumer demand.

Current S70 already supports create-time contour corner radii with
native sketch.fillet and semantic corner/segment names. Preserve
that qualified contract. Separate sketch modification from 3D
Shape.fillet/chamfer and distinguish an associative offset operation
from a new independent material profile.

Native SolidCraft 0.54.1 describe findings:
- sketch.offset takes actual curve IDs, signed distance expression,
  chain, side, flip, one_side/symmetric, instances, distance2. It
  returns actual curve IDs and offset associations per side. First
  proof should be one explicit chain, one signed symbolic distance,
  exact authored orientation and native association. Review whether
  source remains normal material or becomes construction; do not
  silently fill both nested regions or lose hole semantics.
- sketch.fillet accepts radius expression, actual point/curve pair
  and multiple corners. Existing native contour fillet route already
  uses virtual corners and exact semantic names. A new modifier must
  preserve/rebind trimmed and generated curve provenance; no
  duplicate fillet mechanism without a real responsibility.
- sketch.chamfer.equal_distance explicitly accepts a numeric distance,
  not an expression. Do not advertise parametric chamfer just because
  radius/offset are symbolic; investigate two_distance and distance_angle
  separately, or explicitly reject unqualified symbolic input.
- Filleting/chamfering an offset may release its native association
  (offset_released). Preserve this as a visible limitation; never
  claim associative edits after that operation without native proof.

Review API syntax for profile/chain ownership and corner selectors
against production pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 and
current semantic contour contract. Prove native straight/arc geometry,
corner tangent/setback, positive/negative offset, normal curve and
construction identity, actual region and extrude volume, saved
parameter edits, ambiguous and self-intersecting failure. Keep
frontend/IR backend-independent and reject unsupported adapters.
