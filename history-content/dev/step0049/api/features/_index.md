---
title: "Features"
---


# Modeling API

Snapshot: **step0049**

Qualified source: `0fc733202d383400181aee9d96ec6c083ec29b40`

Qualification: **passed**

## Features

### chamfer {#features-chamfer}

Uses the same semantic owner-local selection as fillet. distance2 specifies a second adjacent-face setback. The neutral flip intent is retained but SolidCraft 0.50.0 rejects flip=True pending native orientation qualification (#184). No automatic tangent chaining.


```python
shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL)
```

**Usage**

Bevel all vertical edges.

```python
from forge import Box, Edges
model = Box(80, 50, 15).chamfer(1, edges=Edges.VERTICAL)
```

Specify asymmetric setbacks for one cardinal edge.

```python
from forge import Box, FRONT, LEFT
model = Box(80, 50, 15).chamfer(2, distance2=4, edges=FRONT + LEFT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive setback in mm.  |
| distance2 | Scalar &#124; None | — | None | Optional second positive setback in mm.  |
| flip | bool | — | False | Request reversed setback order; not yet qualified on SolidCraft 0.50.0.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |

**Returns:** Shape. One beveled body.

**Complete examples**

**Vertical edges**

```python
from forge import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

**Asymmetric chamfer**

```python
from forge import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, distance2=distance2_mm, edges=FRONT + LEFT)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.chamfer/2.json)

### CounterboreHole {#features-counterbore-hole}

Create a cylindrical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and subtract from the receiving body. Absolute entry must lie on its actual surface.


```python
CounterboreHole(*, d, counterbore_d, counterbore_depth, depth=Depth.THROUGH_ALL, direction=None)
```

**Usage**

Drill the named plate.

```python
from forge import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") - CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Drill diameter in mm.  |
| counterbore_d | Scalar | — | Required | Recess diameter in mm.  |
| counterbore_depth | Scalar | — | Required | Recess depth in mm.  |
| depth | Scalar &#124; [Depth](../geometry/#geometry-depth) | — | Depth.THROUGH_ALL | Positive drill depth or through-all.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Inward direction for absolute entry placement.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_counterbore**

```python
from forge import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") - CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_counterbore/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_counterbore/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_counterbore/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.counterbore-hole/1.json)

### CountersinkHole {#features-countersink-hole}

Create a conical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and subtract from the receiving body. Absolute entry must lie on its actual surface.


```python
CountersinkHole(*, d, countersink_d, countersink_angle=90, depth=Depth.THROUGH_ALL, direction=None)
```

**Usage**

Drill the named plate.

```python
from forge import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") - CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Drill diameter in mm.  |
| countersink_d | Scalar | — | Required | Recess diameter in mm.  |
| countersink_angle | Scalar | — | 90 | Included angle in degrees.  |
| depth | Scalar &#124; [Depth](../geometry/#geometry-depth) | — | Depth.THROUGH_ALL | Positive drill depth or through-all.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Inward direction for absolute entry placement.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_countersink**

```python
from forge import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") - CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_countersink/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_countersink/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_countersink/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.countersink-hole/1.json)

### extrude {#features-extrude}

Create a solid Shape from the original planar intent. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. No public coordinate-based region pick. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal.


```python
profile.extrude(distance, *, dir=None, name=None)
```

**Usage**

Extrude the source into a solid.

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

**Complete examples**

**extrude_positive**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**extrude_negative**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

**extrude_symmetric**

```python
from forge import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

**extrude_interval**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

**extrude_cut**

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

**extrude_union**

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

**extrude_intersection**

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

**Editable path width and corner radius**

```python
from forge import Close, Left, Path2D, Right, Start, Up

width_mm = 60
radius_mm = 5

profile = Path2D(
    [
        Start(0, 0, name="a"),
        Right(width_mm, name="bottom"),
        Up(20, radius=radius_mm, name="right"),
        Left(width_mm, name="top"),
        Close(name="left"),
    ]
)
profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude/8.json)

### extrude {#features-extrude-sketch}

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact native Face support body; no independent infinite solid. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. Explicit profiles select the closed material region containing each local XY point; a point is not a radius or a selection area. Nested boundaries divide the sketch into distinct regions. In a centered 60 x 40 rectangle with a centered diameter-8 circle, (-20, 0) selects the outer region (plate with hole), (0, 0) selects the disk, and both points select the entire rectangle. Pattern handles select fixed initial grid identities; unlike suppress, they do not change the sketch. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None)
```

**Usage**

Extrude the source into a solid.

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

Plate with a hole

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

Only the circular disk

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

Entire rectangle without a hole

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Native through cut in exact source subtraction; no distance or dir.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Exact local XY points or a fixed owner-local grid subset.  |

**Returns:** Shape. An extrusion Shape or deferred through-all tool.

**Complete examples**

**Face-attached through cut**

```python
from forge import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**extrude_tube**

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**extrude_xz**

```python
from forge import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(40)
```

**Editable plate with movable hole**

```python
from forge import Circle2D, Rectangle2D, Sketch

width_mm = 60
depth_mm = 40
height_mm = 10
hole_mm = 8
offset_mm = -10

with Sketch("Plate") as sketch:
    Rectangle2D(width_mm, depth_mm)
    Circle2D(d=hole_mm).move(x=offset_mm)

sketch.extrude(height_mm)
```

**Plate with a hole**

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

**Only the circular disk**

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

**Entire rectangle without a hole**

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.extrude-sketch/7.json)

### feature {#features-feature}

A Feature is a semantic history reference, not a body. Construct cutter geometry before entering the context. Exactly one cut is permitted. Configuration and suppression are not implemented.


```python
feature(name)
```

**Usage**

Repeat a cut rather than copying the entire plate.

```python
from forge import Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(feature=hole, count=count_count, spacing=pitch_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |

**Returns:** Feature. Named history context.

**Complete examples**

**Named cut pattern**

```python
from forge import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.feature/1.json)

### fillet {#features-fillet}

Select owner-relative vertical, horizontal, parallel or all edges, a cardinal pair, face boundaries or explicit XYZ picks. Curved horizontal membership requires exact native planar evidence. No automatic tangent chaining.


```python
shape.fillet(radius, *, edges=Edges.VERTICAL)
```

**Usage**

Round the four vertical edges of a rectangular block.

```python
from forge import Box, Edges
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
```

Round the upper circular rim of a drilled plate.

```python
from forge import Box, Cylinder
plate = Box(80, 50, 15) - Cylinder(d=12, h=30)
model = plate.fillet(2, edges=[(6, 0, 7.5)])
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar | — | Required | Positive radius in mm.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic edge selection or fixed XYZ picks.  |

**Returns:** Shape. One rounded body.

**Complete examples**

**Vertical edges**

```python
from forge import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

**Top face edges**

```python
from forge import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

**Hole rim**

```python
from forge import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.fillet/3.json)

### Hole {#features-hole}

Create a simple blind or through-all hole. A hole is a target-dependent operation, not a standalone solid. Place the entry and subtract from the receiving body. Absolute entry must lie on its actual surface.


```python
Hole(*, d, depth=Depth.THROUGH_ALL, direction=None)
```

**Usage**

Drill the named plate.

```python
from forge import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") - Hole(
    d=6, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Drill diameter in mm.  |
| depth | Scalar &#124; [Depth](../geometry/#geometry-depth) | — | Depth.THROUGH_ALL | Positive drill depth or through-all.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Inward direction for absolute entry placement.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_simple**

```python
from forge import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") - Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.hole/1.json)

### at {#features-hole-at}

Return a placed hole operation at the XYZ point in receiver-owner coordinates. An explicit inward direction is required. Native through-all depth starts at this entry.


```python
hole.at(x, y, z)
```

**Usage**

Drill a centered plate.

```python
from forge import Box, Hole, Vector

model = Box(60, 40, 10) - Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute entry X in mm.  |
| y | Scalar | — | Required | Absolute entry Y in mm.  |
| z | Scalar | — | Required | Absolute entry Z in mm.  |

**Returns:** PlacedHole. Placed operation; subtract it from a Shape.

**Complete examples**

**Absolute entry**

```python
from forge import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") - Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.hole-at/1.json)

### on {#features-hole-on}

Select the exact receiver's Face, or its unambiguous cardinal datum. Offsets x and y are local to the attached native face sketch. By default drill into the face; an explicit direction is passed to the native single hole. The sketch point follows upstream face and parameter changes. Ambiguous or missing faces and different receiver snapshots are rejected.


```python
hole.on(target, *, x=0, y=0)
```

**Usage**

Drill a plate using a face-relative entry.

```python
from forge import Box, Hole
plate = Box(60, 40, 10)
model = plate - Hole(d=6).on(plate.top, x=10, y=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face &#124; [Reference](../geometry/#geometry-reference) | — | Required | Exact receiver face or cardinal datum.  |
| x | Scalar | — | 0 | Face-local X offset in mm.  |
| y | Scalar | — | 0 | Face-local Y offset in mm.  |

**Returns:** PlacedHole. Placed operation; subtract it from the exact receiver.

**Complete examples**

**Face hole**

```python
from forge import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate - Hole(d=6).on(plate.top, x=10, y=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_face/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_face/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_face/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.hole-on/1.json)

### circular_pattern {#features-shape-circular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Without feature=, copies are distinct bodies and the result is terminal. With feature=, repeat one named cut in the source history. No per-instance suppression is qualified.


```python
shape.circular_pattern(*, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)
```

**Usage**

Pattern a body.

```python
from forge import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| count | Scalar | — | Required | Original-inclusive count.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default)  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Repeat the named cut instead of copying the body.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**circular pattern**

```python
from forge import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.shape-circular-pattern/1.json)

### linear_pattern {#features-shape-linear-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Without feature=, copies are distinct bodies and the result is terminal. With feature=, repeat one named cut in the source history. No per-instance suppression is qualified.


```python
shape.linear_pattern(*, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)
```

**Usage**

Pattern a body.

```python
from forge import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| count | Scalar | — | Required | Original-inclusive count.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Owner-local direction.  |
| alignment | str | — | start | Start (default)  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Repeat the named cut instead of copying the body.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**linear pattern**

```python
from forge import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

**Named cut pattern**

```python
from forge import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.shape-linear-pattern/2.json)

### path_pattern {#features-shape-path-pattern}

Path must be a completed principal-plane Sketch with one unrounded closed Polygon2D or Path2D contour. Native curves are bound in authored order. Copies keep identical orientation. Count includes the original. Open paths and other orientation modes are deferred.


```python
shape.path_pattern(*, path, count, spacing, feature=None)
```

**Usage**

Repeat a body along a closed path.

```python
from forge import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Repeat the named cut instead of copying the body.  |

**Returns:** Shape. Native pattern result.

**Complete examples**

**Closed contour pattern**

```python
from forge import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.shape-path-pattern/1.json)

### rectangular_pattern {#features-shape-rectangular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Without feature=, copies are distinct bodies and the result is terminal. With feature=, repeat one named cut in the source history. No per-instance suppression is qualified.


```python
shape.rectangular_pattern(*, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

**Usage**

Pattern a body.

```python
from forge import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Counts along plane letters.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared or paired pitches.  |
| plane | [Plane](../geometry/#geometry-plane) | — | Plane.XY | Owner-local grid plane.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default)  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Repeat the named cut instead of copying the body.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**rectangular pattern**

```python
from forge import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/shape_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.shape-rectangular-pattern/1.json)

### ThreadedHole {#features-threaded-hole}

Create a native tapped hole; cosmetic unless modeled. A hole is a target-dependent operation, not a standalone solid. Place the entry and subtract from the receiving body. Absolute entry must lie on its actual surface.


```python
ThreadedHole(*, thread, d=None, depth=Depth.THROUGH_ALL, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)
```

**Usage**

Drill the named plate.

```python
from forge import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") - ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thread | str | — | Required | Native standard designation.  |
| d | Scalar &#124; None | — | None | Optional override of standard drill diameter.  |
| depth | Scalar &#124; [Depth](../geometry/#geometry-depth) | — | Depth.THROUGH_ALL | Positive drill depth or through-all.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Inward direction for absolute entry placement.  |
| hand | Literal&#91;'right', 'left'&#93; | — | right | Thread handedness.  |
| thread_depth | Scalar &#124; None | — | None | Optional independent thread depth in mm.  |
| modeled | bool | — | False | Cut a physical thread groove.  |
| ease_out | Scalar &#124; Literal&#91;'standard', 'short'&#93; &#124; None | — | None | Modeled groove runout length or standard option.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_threaded**

```python
from forge import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") - ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_threaded/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_threaded/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/examples/hole_threaded/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0049/api-examples/features.threaded-hole/1.json)

