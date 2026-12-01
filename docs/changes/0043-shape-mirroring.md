# Change 0043 — S20 Native Shape mirroring

Status: approved for implementation, 2026-12-01; issue #105.
Maintainer requested proceeding with S20 after review of the proposed
contract. Scope remains shape-level mirroring only; native qualification
must establish the result and source-retention contract below.

## Public API

~~~python
from forge import Box, Cylinder, Component, Plane

with Component("Left") as left:
    Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)

with Component("Right") as right:
    bracket = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
    bracket.mirror(Plane.YZ)

right.move(x=100)
~~~

`Shape.mirror(plane: Plane) -> Shape` reflects the source across the
selected plane in the owning component's coordinates (design coordinates
at the root). XY reflects Z, XZ reflects Y, YZ reflects X. Explicit plane,
no default. Like existing immutable Shape transforms, the call returns
a new shape intent and replaces the source among implicit authored
roots. It does not mutate the Python source value, create an occurrence,
or implicitly keep a second final body. A shape returned by mirror
supports ordinary move and Boolean operations. The mirrored authored
origin is the reflected source origin; general composite bounds anchors
and topology references stay deferred. A second mirror may be represented
as a second native feature, not silently simplified away.

The example creates two separate component definitions, one original
and one reflected. Neither Component nor Occurrence gets a mirror method.
A linked occurrence remains a proper rigid transform and cannot change
handedness. No negative scale or synthetic geometry construction.

## Native contract and alternative

SolidCraft 0.50.0 `solid.mirror` accepts bodies or features and a plane.
With bodies and combine=false it creates one mirrored body for each
source, leaving the original. `solid.remove` removes bodies from that
point in the timeline, rather than deleting the source history.
S20 proposes lowering one single-body reflection as:

1. Realize source history in the current native component.
2. Mirror its observed body name using the selected named plane and
   combine=false. Validate a distinct created body; no source removal
   or unexpected changed bodies.
3. Remove exactly the observed source body with solid.remove. Validate
   no unexpected result changes. The final Shape binds the reflected
   body identity and the native history retains the original geometry
   and mirror feature.

The native mirror itself performs all geometric reflection. No Forge
kernel calculation is needed beyond reflecting an authored XYZ datum.
Validate native local plane semantics in a component, including an
assembly placement; do not assume world coordinates are interchangeable.
If actual native behavior cannot satisfy the contract, fail explicitly
and review the lowering instead of approximating geometry.

Alternative: leave both bodies by default, as the native command does.
That would change existing Shape transformation/root semantics and
require a distinct retained-source/multi-result design. Retaining both
original and reflected body as an explicit copy, plus general copy/name
semantics, is reserved for S21. Feature mirroring, arbitrary construction
planes, mirror+join, multi-body results, sketch curve mirror and
associative sketch pattern selection (#103) are separate reviews.

MitCAD 0.77.0 feature mirror supports a body selection, a named plane
(e.g. yz), combine=false and new mirrored body results. Its compute modes
matter for feature mirroring; S20 is body mirroring only. No MitCAD
runtime execution claim, no second adapter.

Production comparison: pinned revision
538faa7e999b5b40c111d1a7c105bbceb15c7ce5, frontend/shape.py has no
Shape.mirror method. Production's native associative sketch pattern/mirror
example (models/sketch-pattern-mirror/scpf/model.py) uses
Sketch.mirror(entities, axis=...). This proposal adds a distinct solid
reflection contract; it does not replace production sketch mirroring
or claim feature mirror parity. Preserve existing Shape and rigid
occurrence semantics.

## Implementation boundary

Extend ShapeIR with one typed body mirror dependency and named plane.
Use existing owner validation and root replacement. No backend imports
in frontend/IR. The existing solid planner must carry native result
dependencies for the mirror and source-removal steps explicitly; a
mirror is not a consuming move at the native call boundary. Validate
native result sets rather than predicting generated body names.
Keep generic execution ownership and typed commands; no speculative
pattern manager, generic reflection matrix, or assembly solver.
Single-body limitation #44 remains: a split/multi-body source must
fail clearly, not select an arbitrary body.

## Acceptance

- Backend-free: exact IR and script fixture; XY/XZ/YZ planes, mirrored
  source origin, immutable handle, owner checks, invalid plane, chained
  translation and Boolean composition. Existing root/placement semantics
  unchanged. Do not silently duplicate the original root.
- Scripted connector: source creation, observed source ID, native mirror,
  separate removal and observed reflected ID; independent expected
  requests; wrong/missing result, unexpected changed/removed body,
  unsupported multi-body input and subsequent move/Boolean binding.
- Native: asymmetric solid (off-center through hole) mirrored across
  YZ. Verify reflected hole location by actual geometry/measurements,
  unchanged volume, reflected bounds, closed body and one final body.
  Also check other named planes, mirrored primitive and downstream
  operation, two independently authored left/right definitions, nested
  component ownership, parent placement, history and save/reopen.
  Preserve source history and prove the source is removed only from
  final surviving geometry. A bounding box and volume alone do not
  establish handedness for a centered asymmetric part.
- Publish source, IR, native file, preview, feature/session evidence and
  independent verification. Run active-step qualification only.
  S1–S19 frozen. No runtime upgrade or stable CAD promotion.
