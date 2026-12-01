# Change 0049 — Sketch support planes and explicit extrusion Boolean (S25)

Status: approved for implementation 2026-12-01 (#121), supersedes the
initial Depth.THROUGH_ALL proposal. No height() or parameter query API.

## Public contract

```python
with Sketch(plane=Plane.XY) as sketch:
    Circle2D(d=8)
with Sketch(plane=plate.top) as sketch:
    Circle2D(d=8)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8)
```

A standard plane is independent; a cardinal datum is an authored frame
(not native topology); a Face reference is a real native attachment.
Keep the existing child-first on/attach/align API and its placement-only
semantics. No implicit Boolean from a placement reference.

```python
sketch.extrude(20)
plate + sketch.extrude(20)
plate - sketch.extrude(-5)
plate - sketch.extrude(through_all=True)
```

The operator chooses the Boolean, while extrude describes the extent.
Finite extrusions preserve existing signed, direction and interval
semantics. First through-all proof requires a negative Boolean with
the exact same single-body Face source, in the same execution group.
No standalone infinite body, union, intersection, conflicting finite
distance/direction or implicit target selection. Direction into material
is derived from the native face/sketch frame. No Depth enum, cut method,
height() or general parameter/property query. Defer those queries to
parameter design. No cross-occurrence modification.

## Execution and acceptance

For the supported face-based same-source subtraction, lower directly to
one native cut (through_all=true for through extent), target observed
body, sketch observed identity and curve profiles, no temporary cutter
or duplicate source. Finite standalone extrusion remains new-body
semantics. For other finite combinations, preserve ordinary Boolean
semantics and only fuse when equivalent, never silently change target.
Reject unsupported dependencies rather than rebuilding the source.

Order source realization -> model.faces -> sketch.create on observed
body/index/pick point -> authored curves -> native extrusion.
Require exact_face attachment for the qualified native case, no fixed
fallback. Disable automatic edge projection. Verify actual origin,
normal, local tangent axes and owner; the pick point is not necessarily
the sketch origin. Datum sketch can use an explicit component frame.

Test standalone, datum, moved asymmetric top/side native attachment,
finite signed cut and join, native through cut, source reuse and
neighbor preservation, invalid combinations, save/reopen and suitable
upstream edit. For a 60x40x10 plate with diameter 8, expected through-cut
volume is 24000 - 160*pi mm3. Native history and editability are required,
not just volume. Defer patterns and explicit profiles to #103.

Production comparison: pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
uses Sketch(on=shape,parent=Anchor.TOP) and Depth.THROUGH_ALL for an
implicit attached cut. DEV intentionally separates the operator from
extent; no legacy overload. Preserve the use case, not the signature.
