# Step0030 — Parametric geometry

Approved change 0052. Candidate based on accepted S29; see design-log.md
for qualification evidence and limitations. Simple model scripts now retain
native editable scalar dependencies in planar geometry, contour radii,
extrusions and solid/planar transformations.

```python
from forge import Circle2D, Rectangle2D, Sketch

width_cm = 6
depth_mm = 40
height_mm = 10
hole_mm = 8
offset_mm = -10

with Sketch("Plate") as sketch:
    Rectangle2D(width_cm, depth_mm)
    Circle2D(d=hole_mm).move(x=offset_mm)

sketch.extrude(height_mm)
```

Declared units are retained in the native parameter table. Numeric
declarations use their authored unit; arithmetic and pv() use canonical
millimeters/degrees. CADMath provides min/max/sqrt/abs/round/floor/atan
with typed neutral functions; see the executable parameter_math example.
Native radius edits hold theoretical sharp corners without freezing
symbolic coordinates, preserving observed curve identity.

Symbolic extrusion interval bounds, symbolic anchors and origin-dependent
placement/rotation after an earlier symbolic move, general parametric
planar Boolean containment, standalone face sketches and component-local
parameter scopes remain deferred. CADMath sqrt/round/floor currently
require unitless inputs; atan returns degrees. No new backend protocol.
Final acceptance requires all current-head qualification gates.
