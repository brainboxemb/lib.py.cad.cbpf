---
title: "Reference"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Reference {#geometry-reference}

**Type:** Value object

Use a named point and orientation belonging to a particular body definition. Obtain references from the body, such as box.right or cylinder.bottom, rather than constructing them manually.

**Placement.** References can position or orient another shape relative to the source body. Supported references retain the relationship to the source geometry.

**Sketch support.** A reference can also define the coordinate system of a sketch. The selected reference belongs to the particular body version from which it was obtained. A supported historical reference can therefore remain useful after a later Boolean operation; the examples below distinguish an earlier extrusion reference from a reference on the current combined body.

Not all shapes and resulting surfaces support all reference operations. Use the supported cases described by the receiving operation.

```python
Reference(owner: Shape3DIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)
```

| Field | Type |
| --- | --- |
| `owner` | Shape3DIR |
| `name` | Literal&#91;'origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'&#93; |
| `is_extrusion_datum` | bool |

```python
Reference.extrusion_datum() -> tuple[ScalarXYZ, Frame]
```

Return the extrusion reference, retaining parameter expressions.

```python
Reference.orientation_frame() -> Frame
```

Return the orientation of the named reference.

```python
Reference.primitive_datum() -> tuple[ScalarXYZ, Frame] | None
```

Return the reference coordinates and orientation of a supported primitive.

```python
Reference.frame() -> Frame
```

Return the reference point and its outward-facing coordinate system.

```python
Reference.to_dict() -> dict[str, object]
```

Return the reference name and body definition as a dictionary.

Attach a cylinder using named references on both bodies.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Use an earlier extrusion's face reference for a finite cut after joining another body.

```python
from cbpf import Circle2D, Direction, Plane, Rectangle2D, Sketch

depth_mm = 10
with Sketch("Base", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)
base = sketch.extrude(depth_mm)
with Sketch("Guide", plane=base.back) as sketch:
    Rectangle2D(20, 10)
body = base + sketch.extrude(3)
with Sketch("Marks", plane=base.front) as sketch:
    Circle2D(d=4).move(x=15)
model = body - sketch.extrude(2, dir=Direction.NEGATIVE)
```

Use the current axial cap of a box joined to a two-section loft.

```python
from cbpf import Box, Circle2D, Direction, Loft, Rectangle2D, Sketch

body = Box(60, 40, 5, anchor="bottom")
with Sketch("Lower section", offset=5) as lower:
    Rectangle2D(60, 40)
with Sketch("Upper section", offset=15) as upper:
    Rectangle2D(40, 20)
body = body + Loft([lower, upper])
with Sketch("Current top", plane=body.top) as cut:
    Circle2D(d=4)
model = body - cut.extrude(2, dir=Direction.NEGATIVE)
```

