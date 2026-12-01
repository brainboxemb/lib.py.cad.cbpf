# Change 0049 — Sketch support planes and native through cut (S25)

Status: proposed for maintainer review; no implementation authorization
yet for detailed extrusion behavior. Depends on S24 face selection.

## Public authoring proposal

Three distinct Sketch plane inputs:

```python
with Sketch(plane=Plane.XY) as sketch:
    Circle2D(d=8)

with Sketch(plane=plate.top) as sketch:
    Circle2D(d=8)

with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8)
```

Named planes preserve current behavior. A cardinal object datum defines
a local construction frame; it is not native topology attachment and
must not silently promise persistence through upstream native edits.
A Face reference creates an actual attached sketch on the observed
source body. No new on=/parent= API or change to on/attach/align.

The complete first native-cut user example is:

```python
from forge import Box, Circle2D, Depth, Faces, Sketch

plate = Box(60, 40, 10, name="Plate")
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

plate = sketch.extrude(Depth.THROUGH_ALL)
```

Reuse production Depth.THROUGH_ALL, which means cut into the explicitly
attached source, not a very long finite cutter. The result is a new
Shape handle for the modified original body; the source and sketch are
dependencies, not additional final roots. Retain the source body name
and native feature history. No additional Boolean subtraction, no Hole
shortcut, no extra native body. Reject THROUGH_ALL on Plane or datum
inputs without an explicit native target. Existing standalone extrusion
and dir semantics remain unchanged. Review finite attached extrusion
(join/cut/new) separately rather than silently overloading sign semantics
in this first through-cut proof.

## Execution

Order source realization -> model.faces -> sketch.create on the observed
body/index/pick point -> authored curves -> native solid.extrude.
Require observed exact_face attachment, no fixed fallback. Explicitly
disable automatic edge projection. Query/verify actual sketch origin,
local tangent axes and normal; do not assume the pick point is its origin
or that a centroid is on a trimmed face. Native datum frame creation may
use explicit origin/x_dir/y_dir with frame=component, separately from
native topology attachment. Native cut must use through_all=true,
operation=cut, targets=[observed source], direction into material from
the observed sketch normal. Preserve other bodies and owner placement.
Use independent expected geometry and command fixtures.

## Acceptance

- Plane.XY remains unchanged; datum sketch follows construction frame
  in authored model, with no claimed native topology link.
- Face sketch contains only authored circle; offset and orientation are
  proven on moved asymmetric top and side faces.
- One named plate source, one sketch, one native cut, same body identity,
  expected volume 24000 - 160*pi mm3 for 60x40x10 and diameter 8.
- Neighboring body untouched; no source rebuild or finite approximation.
- Save/reopen and suitable upstream native edit preserve attachment and
  through extent; explicit failure if runtime cannot meet contract.
- Same-owner component case; no cross-occurrence modification.
- Preserve profile semantics; defer native patterns and public profiles=
  until the separate MFT pattern review (#103).

Production comparison at pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
old Sketch(on=shape, parent=Anchor.TOP) supports Depth.THROUGH_ALL and
returns AttachedSketchExtrusionShape. New plane=Face reference makes
support identity explicit and reuses the established depth vocabulary,
but is not signature-compatible. Old profiles/exact_regions,
finite attached extrusion, explicit planes and parameter expressions
remain deferred; no production changes.
