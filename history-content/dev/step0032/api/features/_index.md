---
title: "Features"
---


# Modeling API

Snapshot: **step0032**

Qualified source: `ac8a906ffdef5f2d6149dfb02643acfc8bf6dfd4`

Qualification: **passed**

## Features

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude/8.json)

### extrude {#features-extrude-sketch}

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact native Face support body; no independent infinite solid. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. No public coordinate-based region pick. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None)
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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Native through cut in exact source subtraction; no distance or dir.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fac3eb6b2354a130a36639355116b149a77bdc03/step0032/api-examples/features.extrude-sketch/4.json)

