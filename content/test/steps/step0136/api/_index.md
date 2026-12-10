---
title: "API Reference"
---

## Categories

- [Shape](shape/)
- [Primitives 2D](primitives2d/)
- [Shape 2D](shape2d/)
- [Primitives 3D](primitives3d/)
- [Sketch](sketch/)
- [Components](components/)
- [Features](features/)
- [Transformations](transformations/)
- [Body operations](body/)
- [Booleans](booleans/)
- [Parameters](parameters/)
- [CADMath](cadmath/)
- [Geometry](geometry/)

# Modeling API

Snapshot: **step0136**

Qualified source: `7faf5d2936f307ce488148e97a38fff3b96eb061`

Qualification: **Candidate — passed; not an accepted release**

## Primitives 2D

### ArcBy {#primitives2d-arc-by}

Define a circular arc beginning at the current path point. The through and end arguments are XY offsets from that same starting point, not successive offsets. The three points determine the arc.

For example, from (60, 0), through=(5, 10) and end=(0, 20) define an arc passing through (65, 10) and ending at (60, 20).

Coordinates may contain parameter expressions. The optional name identifies the arc for later geometry selection.


```python
ArcBy(*, through, end, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Relative XY point on the arc in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Relative XY endpoint in mm.  |
| name | str &#124; None | — | None | Optional name of the arc.  |

**Returns:** ArcBy. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.arc-by/1.json)

### ArcTo {#primitives2d-arc-to}

Define a circular arc beginning at the current path point. The through and end arguments specify absolute XY points in the sketch coordinate system. The three points determine the arc.

For example, from (60, 0), through=(65, 10) and end=(60, 20) define the arc through those two points. Use ArcBy when the points should be relative to the arc start instead.

Coordinates may contain parameter expressions. The optional name identifies the arc for later geometry selection.


```python
ArcTo(*, through, end, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute XY point on the arc in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute XY endpoint in mm.  |
| name | str &#124; None | — | None | Optional name of the arc.  |

**Returns:** ArcTo. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.arc-to/1.json)

### Circle2D {#primitives2d-circle}

Create a circle with its center initially at (0, 0). Specify either the diameter d or the radius r, but not both. The dimension must be positive and is measured in millimeters. For example, d=8 and r=4 describe the same circle.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Dimensions and position coordinates can be numbers or parameter expressions. Use move to position the circle within the sketch.


```python
Circle2D(*, d=None, r=None)
```

**Usage**

Draw a rectangular plate with two circular holes.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |

**Returns:** Circle2D. A closed planar profile.

**Complete examples**

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Editable plate with movable hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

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

**Plate sketch with radius and diameter circles**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(r=4).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.circle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.circle/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.circle/3.json)

### Close {#primitives2d-close}

Finish Path2D. If the current point differs from the initial point, add a straight line to the initial point. Use radius to round the corner at the start of this closing line. The optional name identifies the closing line.

If the path is already closed, no line is created and neither name nor radius may be specified on Close. Coincident endpoints defined by parameters must have identical expressions. Use Start to round the initial vertex.


```python
Close(*, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Close. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.close/1.json)

### Down {#primitives2d-down}

Draw a straight line downward from the current point along local negative Y. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.


```python
Down(distance, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Down. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.down/1.json)

### Ellipse2D {#primitives2d-ellipse}

Create an ellipse centered at the local origin. Length and width are the full diameters along X and Y, not the semiaxes. Both must be positive and unequal. Either may be larger; use Circle2D for equal diameters.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

**Parameter changes.** The initially longer diameter defines the major axis. Changes that exchange the major and minor axes or make them equal have not yet been verified. Named contour references are not supported by this definition.


```python
Ellipse2D(length, width)
```

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive local X dimension in mm.  |
| width | Scalar | — | Required | Positive local Y dimension in mm.  |

**Returns:** Ellipse2D. A planar profile that can be used in a sketch or extruded.

**Complete examples**

**Ellipse2D**

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/ellipse2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/ellipse2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/ellipse2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.ellipse/1.json)

### Left {#primitives2d-left}

Draw a straight line leftward from the current point along local negative X. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.


```python
Left(distance, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Left. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.left/1.json)

### LineBy {#primitives2d-line-by}

Draw a straight line from the current point by adding dx and dy to its local X and Y coordinates. Both displacements are in millimeters and may be positive or negative. For example, from (10, 20), LineBy(5, -3) ends at (15, 17).

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.


```python
LineBy(dx, dy, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| dx | Scalar | — | Required | Relative X displacement in mm.  |
| dy | Scalar | — | Required | Relative Y displacement in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** LineBy. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.line-by/1.json)

### LineTo {#primitives2d-line-to}

Draw a straight line from the current point to the specified absolute X and Y coordinates in the local sketch coordinate system. Coordinates are in millimeters. Unlike LineBy, the arguments are not offsets from the previous point.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.


```python
LineTo(x, y, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Local X coordinate in mm.  |
| y | Scalar | — | Required | Local Y coordinate in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** LineTo. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.line-to/1.json)

### Path2D {#primitives2d-path}

Construct one closed outline from an ordered sequence of path elements. Begin with Start, add line and arc elements, and finish with Close. Each segment starts where the previous segment ends. All points and distances are measured in the local sketch coordinate system.

**Lines and arcs.** LineTo and ArcTo use absolute XY coordinates. LineBy and ArcBy use offsets from the current point. Right, Left, Up and Down draw along local coordinate axes using positive distances.

**Corner rounding.** The radius on a line rounds the corner at its start, not its end. Start can specify the radius at the junction between the closing and first segments. Do not specify two radii for the same corner.

**Closure.** Close adds a straight segment back to the start when needed. If the last segment already ends at the starting point, Close adds no geometry and must not specify a name or radius. Coincident endpoints defined by parameters must use identical expressions.

**Names.** Give segments meaningful names to select them in later operations. Start can name the initial vertex. Unnamed geometry receives generated names.


```python
Path2D(elements)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| elements | Sequence&#91;PathElement&#93; | — | Required | Ordered Start, line or arc elements, and Close.  |

**Returns:** Path2D. A closed planar profile.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Editable path width and corner radius**

```python
from cbpf import Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.path/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.path/2.json)

### Polygon2D {#primitives2d-polygon}

Create a closed profile by connecting the supplied vertices in order with straight lines. Coordinates are local to the sketch plane and measured in millimeters. The last vertex is connected to the first automatically.

**Corner rounding.** Supply (x, y) for a sharp corner or (x, y, radius) for a tangent circular fillet at that corner. The XY coordinates describe the theoretical intersection of the straight sides before rounding. Each corner radius is an independent dimension. Coordinates and radii can be numbers or parameter expressions.

**Names.** A row such as ("bottom", (0, 0)) names both the theoretical vertex and its outgoing edge. Named and unnamed rows may be mixed. Unnamed vertices and edges receive generated names. These names can be used to select geometry in later modeling operations.


```python
Polygon2D(points)
```

**Usage**

Create a polygon and extrude it.

```python
from cbpf import Polygon2D
model = Polygon2D([("bottom", (0, 0)), (60, 0), (60, 20), (0, 20)]).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| points | Sequence&#91;tuple&#91;Scalar, Scalar&#93; &#124; tuple&#91;Scalar, Scalar, Scalar&#93; &#124; tuple&#91;str, tuple&#91;Scalar, Scalar&#93; &#124; tuple&#91;Scalar, Scalar, Scalar&#93;&#93;&#93; | — | Required | Ordered XY or XY-radius points, optionally named.  |

**Returns:** Polygon2D. A closed planar profile.

**Complete examples**

**Named polygon**

```python
from cbpf import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Individual corner radii**

```python
from cbpf import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

**Editable polygon width and corner radius**

```python
from cbpf import Polygon2D

width_mm = 60
radius_mm = 5

profile = Polygon2D(
    [
        ("a", (0, 0)),
        ("b", (width_mm, 0, radius_mm)),
        ("c", (width_mm, 20)),
        ("d", (0, 20)),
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.polygon/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.polygon/3.json)

### Rectangle2D {#primitives2d-rectangle}

Create a rectangle with its center initially at (0, 0). Length is the full dimension along local X; width is the full dimension along local Y. Both dimensions must be positive and are measured in millimeters. For example, a 60 by 40 mm rectangle spans X from -30 to 30 and Y from -20 to 20.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Dimensions and position coordinates can be numbers or parameter expressions. For rounded corners, use RoundedRectangle2D.


```python
Rectangle2D(length, width)
```

**Usage**

Draw a rectangular plate with two circular holes.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Positive local X dimension.  |
| width | Scalar | mm | Required | Positive local Y dimension.  |

**Returns:** Rectangle2D. A closed planar profile.

**Complete examples**

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Editable plate with movable hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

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
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.rectangle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.rectangle/2.json)

### RegularPolygon2D {#primitives2d-regular-polygon}

Create a centered polygon with equal side lengths and equal angles. Specify an even number of sides from 4 to 200. The midpoint of the first side lies along positive Y.

**Size.** Supply exactly one positive dimension: across_flats is the distance between opposite parallel sides; across_corners is the distance between opposite vertices. For example, a six-sided profile with across_flats=13 has a 13 mm distance between opposite flats. The selected size remains an editable dimension, including when a corner-to-corner size is converted to the distance from the center to a side.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

**Limitations.** The side count must be a fixed integer. Position changes driven by parameters have not yet been verified. Named contour references are not supported by this definition.


```python
RegularPolygon2D(*, sides, across_flats=None, across_corners=None)
```

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sides | int | — | Required | Fixed even integer from 4 to 200.  |
| across_flats | Scalar &#124; None | — | None | Opposing flat-to-flat distance; mutually exclusive with across_corners.  |
| across_corners | Scalar &#124; None | — | None | Opposing vertex-to-vertex distance; mutually exclusive with across_flats.  |

**Returns:** RegularPolygon2D. A planar profile that can be used in a sketch or extruded.

**Complete examples**

**RegularPolygon2D**

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/regular_polygon2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/regular_polygon2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/regular_polygon2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.regular-polygon/1.json)

### Right {#primitives2d-right}

Draw a straight line rightward from the current point along local positive X. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.


```python
Right(distance, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Right. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.right/1.json)

### RoundedRectangle2D {#primitives2d-rounded-rectangle}

Create a centered rectangular profile with four circular corner arcs of equal radius. Length and width are the overall X and Y dimensions, including the rounded corners.

**Dimensions.** All three dimensions must be positive. The radius must be less than half the shorter side. Use Rectangle2D for square corners with zero radius.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Named contour references are not supported by this definition.


```python
RoundedRectangle2D(length, width, *, radius)
```

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive local X dimension in mm.  |
| width | Scalar | — | Required | Positive local Y dimension in mm.  |
| radius | Scalar | — | Required | Positive radius less than half the shorter side.  |

**Returns:** RoundedRectangle2D. A planar profile that can be used in a sketch or extruded.

**Complete examples**

**RoundedRectangle2D**

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/rounded_rectangle2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/rounded_rectangle2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/rounded_rectangle2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.rounded-rectangle/1.json)

### SlotArcCenter2D {#primitives2d-slot-arc-center}

Define the centerline of a curved slot by the center of the circular arc and a start point on the centerline. The distance between these points defines the centerline radius.

Specify exactly one of end or sweep. The end point defines a direction from the arc center; it does not have to lie on the centerline radius. The slot follows the counterclockwise arc from the start toward that direction. Alternatively, supply a positive counterclockwise sweep in degrees.

**Width and limits.** Width is the full slot width, including the diameter of each semicircular end. It must be positive. The centerline radius must exceed half the width so the inner radius remains positive. The sweep must lie strictly between 0 and 360 degrees, and the end caps must not overlap.

**Example.** A semicircular slot with a centerline radius of 20 mm and a width of 6 mm has inner and outer radii of 17 and 23 mm. These two calls define the same outline:

- SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) - SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

**Parameter changes.** Support for parameter-driven coordinates and angles is limited to verified SolidCraft expressions.


```python
SlotArcCenter2D(center, start, width, *, end=None, sweep=None)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| center | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the arc.  |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Start point on the centerline.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; &#124; None | — | None | Point defining the end direction from the arc center; alternative to sweep.  |
| sweep | Scalar &#124; None | deg | None | Positive counterclockwise sweep in degrees; alternative to end.  |

**Returns:** SlotArcCenter2D. One closed planar slot profile.

**Complete examples**

**SlotArcCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/arc_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/arc_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/arc_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.slot-arc-center/1.json)

### SlotArcThreePoint2D {#primitives2d-slot-arc-three-point}

Define the centerline by three fixed points in local sketch coordinates: the start, an intermediate point on the arc, and the end. The points must not be collinear. Their order determines the arc, which can run clockwise or counterclockwise and can exceed 180 degrees.

The width may be driven by a parameter.

**Width and limits.** Width is the full slot width, including the diameter of each semicircular end. It must be positive. The centerline radius must exceed half the width so the inner radius remains positive. The sweep must lie strictly between 0 and 360 degrees, and the end caps must not overlap.

**Example.** A semicircular slot with a centerline radius of 20 mm and a width of 6 mm has inner and outer radii of 17 and 23 mm. These two calls define the same outline:

- SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) - SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)


```python
SlotArcThreePoint2D(start, through, end, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | First centerline point in local sketch coordinates.  |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Intermediate point on the centerline in local sketch coordinates.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Last centerline point in local sketch coordinates.  |
| width | Scalar | — | Required | Positive full slot width in mm.  |

**Returns:** SlotArcThreePoint2D. One closed planar slot profile.

**Complete examples**

**SlotArcThreePoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/arc_three_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/arc_three_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/arc_three_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.slot-arc-three-point/1.json)

### SlotCenterPoint2D {#primitives2d-slot-center-point}

Define a straight slot by its overall midpoint and the center of one semicircular end. The opposite semicircle center is the reflection of the supplied end center about the midpoint. The end parameter does not specify the outermost endpoint.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Points driven by parameters must lie on the same horizontal or vertical axis. The sketch retains the specified length, position and width when these parameters change.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)


```python
SlotCenterPoint2D(center, end, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| center | tuple&#91;Scalar, Scalar&#93; | — | Required | Midpoint of the entire slot, in local sketch coordinates.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of one semicircular cap, not the outer axial endpoint.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotCenterPoint2D. One closed planar slot profile.

**Complete examples**

**SlotCenterPoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/center_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/center_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/center_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.slot-center-point/1.json)

### SlotCenterToCenter2D {#primitives2d-slot-center-to-center}

Define a straight slot by the centers of its two semicircular ends. The overall length equals the distance between those centers plus the slot width.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Points driven by parameters must lie on the same horizontal or vertical axis. The sketch retains the specified length, position and width when these parameters change.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)


```python
SlotCenterToCenter2D(p0, p1, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| p0 | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the first semicircular cap.  |
| p1 | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the second semicircular cap.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotCenterToCenter2D. One closed planar slot profile.

**Complete examples**

**SlotCenterToCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/center_to_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/center_to_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/center_to_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.slot-center-to-center/1.json)

### SlotOverall2D {#primitives2d-slot-overall}

Define a straight slot by the two outermost points along its longitudinal axis. The distance between these points is the overall length, including both semicircular ends, and must exceed the slot width.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Points driven by parameters must lie on the same horizontal or vertical axis. The sketch retains the specified length, position and width when these parameters change.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)


```python
SlotOverall2D(p0, p1, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| p0 | tuple&#91;Scalar, Scalar&#93; | — | Required | First outermost axial endpoint, including the cap radius.  |
| p1 | tuple&#91;Scalar, Scalar&#93; | — | Required | Second outermost axial endpoint, including the cap radius.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotOverall2D. One closed planar slot profile.

**Complete examples**

**SlotOverall2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/overall_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/overall_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/overall_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.slot-overall/1.json)

### Start {#primitives2d-start}

Set the initial XY point in millimeters in the local sketch coordinate system. Use Start as the first element in Path2D.

The optional radius rounds the theoretical starting vertex where the final segment meets the first segment. The optional name identifies that vertex. Coordinates and radius can be numbers or parameter expressions.


```python
Start(x, y, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Local X coordinate in mm.  |
| y | Scalar | — | Required | Local Y coordinate in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the initial vertex in mm.  |
| name | str &#124; None | — | None | Optional name of the initial vertex.  |

**Returns:** Start. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.start/1.json)

### Text2D {#primitives2d-text}

Create a single line of text in a sketch attached to a planar face. Use one text entity for finite engraving or raised lettering. The enclosed openings in letters such as O are retained when the text is extruded.

**Size and position.** Height is the capital-letter height in millimeters, not the overall font size. The move method offsets the text baseline. Choose a font family installed in the CAD execution environment.

**Limitations.** Text must contain 1 to 1000 printable ASCII characters and must not consist only of spaces. Height must be greater than 0.000001 mm and less than 100000 mm. Standalone extrusion into multiple separate text bodies has not yet been verified.


```python
Text2D(text, *, height=6, font='DejaVu Sans Bold')
```

**Usage**

Raise text on a plate.

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| text | str | — | Required | Nonblank printable ASCII single-line text.  |
| height | Scalar | — | 6 | Positive capital height in mm.  |
| font | str | — | DejaVu Sans Bold | Font family installed in the CAD execution environment.  |

**Returns:** Text2D. A text entity in the active sketch.

**Complete examples**

**Raised editable text**

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/text2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/text2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/text2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.text/1.json)

### Up {#primitives2d-up}

Draw a straight line upward from the current point along local positive Y. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.


```python
Up(distance, *, radius=None, name=None)
```

**Usage**

Create a closed profile using connected lines and an arc.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Up. A path element for use in Path2D.

**Complete examples**

**Connected profile**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives2d.up/1.json)

## Shape 2D

### copy {#shape2d-copy}

Copy a Polygon2D or Path2D profile. The copy preserves the named vertices and segments, circular arcs, corner radii and parameter expressions of the original.

Inside an active sketch, the copy is added as a separate entity. Moving or reflecting either contour does not change the other. Outside a sketch, the result is a separate planar profile.

A contour belonging to a sketch can be copied only while that same sketch is active.


```python
contour.copy()
```

**Usage**

Keep an independent contour.

```python
from cbpf import Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().move(x=30)
model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Contour2D. A new independent closed contour.

**Complete examples**

**Independent rounded contours**

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/shape2d.copy/1.json)

### mirror {#shape2d-mirror}

Reflect a Polygon2D or Path2D profile across a line through the local origin. Axis.X reverses the Y coordinates; Axis.Y reverses the X coordinates. Segment names, circular arcs, corner radii and parameter relationships are preserved.

**Inside a sketch.** The operation changes the selected contour and returns the same entity. Copy the contour first if the original should remain unchanged.

**Outside a sketch.** The operation returns a new independent planar profile.

Unlike Sketch.mirror, this method does not create a symmetry-constrained pattern. The reflected contour and the original can be changed independently.


```python
contour.mirror(axis)
```

**Usage**

Keep an independent contour.

```python
from cbpf import Axis, Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().mirror(Axis.Y)
model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) | — | Required | Local X or Y reflection line through the origin.  |

**Returns:** Contour2D. The modified sketch entity or a new independent profile.

**Complete examples**

**Independent rounded contours**

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/shape2d.mirror/1.json)

## Shape 2D / Named Geometry

### segments {#shape2d-named-geometry-segments}

Read an ordered, read-only collection of segment names and references from a Polygon2D or Path2D. Other planar primitive types do not necessarily provide this collection.

Use profile.segments.names to list the names, or profile.segments&#91;"name"&#93; to obtain a segment reference for later geometry selection. The reference identifies the original profile segment, not a current SolidCraft edge. A later operation may remove the corresponding edge.


```python
profile.segments
```

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(profile.segments.names)
reference = profile.segments["b"]
model = body
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;SegmentReference&#93;. A read-only collection of named geometry references.

**Complete examples**

**Named polygon**

```python
from cbpf import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/shape2d.named-geometry.segments/1.json)

### vertices {#shape2d-named-geometry-vertices}

Read an ordered, read-only collection of theoretical vertex names and references from a Polygon2D or Path2D. Other planar primitive types do not necessarily provide this collection.

Use profile.vertices.names to list the names, or profile.vertices&#91;"name"&#93; to obtain a vertex reference for later geometry selection. The reference identifies the original profile vertex before rounding or later solid operations, not a current SolidCraft vertex. A later operation may remove the corresponding edge.


```python
profile.vertices
```

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(profile.vertices.names)
reference = profile.vertices["b"]
model = body
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;VertexReference&#93;. A read-only collection of named geometry references.

**Complete examples**

**Named polygon**

```python
from cbpf import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/shape2d.named-geometry.vertices/1.json)

## Primitives 3D

### Box {#primitives3d-box}

Create a rectangular solid with length along the local X axis, width along Y and height along Z. All three dimensions must be finite and greater than zero. Dimensions are specified in millimeters.

**Origin.** The default origin is the center of the solid. Use Anchor to place the origin at a face center, edge midpoint or corner instead. For example, Anchor.BOTTOM places the origin at the center of the bottom face.

**Resizing.** Each dimension can be a number or a parameter expression. When dimensions change and the placement remains unchanged, the selected point on the bounding box stays at the same position in the owning coordinate system.


```python
Box(length, width, height, *, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from cbpf import Box

model = Box(60, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Dimension along X. Finite and positive. |
| width | Scalar | mm | Required | Dimension along Y. Finite and positive. |
| height | Scalar | mm | Required | Dimension along Z. Finite and positive. |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape. A solid Shape. Geometry is generated when the model is evaluated.

**Complete examples**

**Simple box**

```python
from cbpf import Box

model = Box(60, 40, 10)
```

**Box with corner origin**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

**Resize a box from its bottom face**

```python
from cbpf import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.box/3.json)

### Cone {#primitives3d-cone}

Create a cone with a circular base, or a truncated cone with a circular top face. Either end may be wider, and equal end diameters produce a cylinder.

**Dimensions.** Specify exactly one of d and r for the base and at most one of top_d and top_r for the top. Base diameter and height must be greater than zero. Omitting both top dimensions, or specifying zero, creates a pointed end. Radius and diameter can be mixed between the two ends.

**Axis and origin.** The axis points from the base toward the top. Anchor selects a point on the oriented XYZ bounding box, not the midpoint of the cone axis.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected anchor remains fixed during dimension changes. A radius-to-diameter conversion retains its parameter dependencies.

**Limitations.** Parameter changes that turn a pointed end into a planar top face have not yet been verified. Attachment to another body using a relative datum has not yet been verified for this shape.


```python
Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a cone.

```python
from cbpf import Cone

model = Cone(d=40, h=30, top_d=20)
```

Specify base diameter and top radius.

```python
from cbpf import Cone

model = Cone(d=40, top_r=10, h=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive base diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive base radius; alternative to d.  |
| h | Scalar | mm | Required | Positive axial height.  |
| top_d | Scalar &#124; None | mm | None | Nonnegative top diameter; alternative to top_r; omitted top defaults to zero.  |
| top_r | Scalar &#124; None | mm | None | Nonnegative top radius; alternative to top_d.  |
| axis | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; str | — | Axis.Z | Direction from base to top.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape. A solid Shape. Geometry is generated when the model is evaluated.

**Complete examples**

**Cone**

```python
from cbpf import Cone

Cone(d=40, h=30, top_d=20)
```

**Mixed diameter and radius frustum**

```python
from cbpf import Cone

Cone(d=40, top_r=10, h=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cone/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cone/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cone/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cone/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cone/2.json)

### CounterboreHole {#primitives3d-counterbore-hole}

Create a drilled hole with a flat-bottomed cylindrical recess for a fastener head.

**Dimensions.** Specify exactly one of d and r for the drill and exactly one of counterbore_d and counterbore_r for the recess. The recess diameter must exceed the drill diameter. The recess depth must be positive and, for a blind hole, less than the drill depth.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.


```python
CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)
```

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| counterbore_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to counterbore_r.  |
| counterbore_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to counterbore_d.  |
| counterbore_depth | Scalar | — | Required | Recess depth in mm.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Complete examples**

**Counterbored hole**

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_counterbore/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_counterbore/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_counterbore/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.counterbore-hole/1.json)

### CountersinkHole {#primitives3d-countersink-hole}

Create a drilled hole with a conical recess at its entry, for example to accommodate a countersunk screw.

**Dimensions.** Specify exactly one of d and r for the drill and exactly one of countersink_d and countersink_r for the recess. The recess diameter must exceed the drill diameter. The included angle of the cone must be greater than zero and less than 180 degrees; the default is 90 degrees.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.


```python
CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)
```

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| countersink_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to countersink_r.  |
| countersink_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to countersink_d.  |
| countersink_angle | Scalar | — | 90 | Included angle in degrees.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Complete examples**

**Countersunk hole**

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_countersink/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_countersink/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_countersink/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.countersink-hole/1.json)

### Cylinder {#primitives3d-cylinder}

Create a circular cylinder. Specify its height h and either its diameter d or radius r, but not both. All dimensions are in millimeters.

**Axis.** The height is measured along the cylinder axis. The default axis is Axis.Z. Use Axis.X, Axis.Y or Axis.Z for a principal direction, or Vector(x, y, z) for another direction. The uppercase strings X, Y and Z are also accepted.

A Vector specifies Cartesian direction components, not angles. Its length does not affect the cylinder height, and it must not be zero. An axis specified by angles is not supported by this constructor.

**Origin.** By default, the origin is the center of the cylinder. Anchor selects a point on the XYZ bounding box after the axis direction has been applied.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected bounding-box point remains fixed when dimensions change and placement remains unchanged. The position retains its dependency on the dimension parameters.


```python
Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a 10 mm diameter, 20 mm high cylinder along Z.

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

Create a diagonal cylinder in the XY plane.

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |
| h | Scalar | mm | Required | Height along the axis, finite and positive.  |
| axis | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box after applying the axis direction.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape. A solid Shape. Geometry is generated when the model is evaluated.

**Complete examples**

**Cylinder Z**

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

**Cylinder X**

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

**Cylinder Y**

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

**Diagonal cylinder**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

**Scaled vector**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

**Arbitrary direction**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

**Negative direction**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

**Horizontal cylinder resting on Z zero**

```python
from cbpf import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

**Cylinder by radius**

```python
from cbpf import Cylinder

Cylinder(r=5, h=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/8.json)
- [Example 9 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.cylinder/9.json)

### Hole {#primitives3d-hole}

Define a cylindrical drilled hole. Specify exactly one of diameter d or radius r. The chosen dimension must be positive.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.


```python
Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)
```

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Complete examples**

**Drilled hole**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole/1.json)

### at {#primitives3d-hole-at}

Set the hole entry point at coordinates x, y and z in the coordinate system owning the receiving body. The point must lie on the actual surface of that body.

**Direction.** If the drilling direction is omitted, the initial model evaluation requires an entry in the interior of one identifiable planar face. The hole extends into the body along its inward normal. Missing surface entries and ambiguous edge or corner entries are rejected. A through-all hole starts at the specified entry.

**Parameter changes.** The saved SolidCraft model retains the original coordinate expressions. If the model is edited directly in SolidCraft, Forge does not repeat its initial entry-point validation.

Apply the placed hole to the body using +.


```python
hole.at(x, y, z)
```

**Usage**

Drill a centered plate.

```python
from cbpf import Box, Hole

model = Box(60, 40, 10) + Hole(d=6, through_all=True).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute entry X in mm.  |
| y | Scalar | — | Required | Absolute entry Y in mm.  |
| z | Scalar | — | Required | Absolute entry Z in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Absolute entry**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-at/1.json)

### Composition {#primitives3d-hole-compose}

Use + between two freely placed holes or groups to form one reusable group. Holes retain their order, and the first entry is the reference point for subsequent positioning and rotation. The original operands are unchanged.

Use the resulting group with + on a body to drill the holes in order. The group itself does not create material or remove material before application.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
a + b
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | PlacedHole | — | Required | First placed operation; determines pivot.  |
| b | PlacedHole | — | Required | Next placed operation or composition.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-compose/1.json)

### copy {#primitives3d-hole-copy}

Create an independent copy of a freely placed hole or ordered group of holes. Entry positions, drilling directions and parameter dependencies are retained. The original remains unchanged and each copied hole has its own operation identity.

Apply the copy to a body using + when it is positioned correctly.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.copy()
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-copy/1.json)

### move {#primitives3d-hole-move}

Move all entries of a freely placed hole or group by the specified X, Y and Z displacements in the owning coordinate system. Relative spacing and drilling directions remain unchanged. The original hole or group is unchanged.

Apply the moved hole or group to a body using +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.move(x=0, y=0, z=0)
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | 0 | Relative X displacement in mm.  |
| y | Scalar | — | 0 | Relative Y displacement in mm.  |
| z | Scalar | — | 0 | Relative Z displacement in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-move/1.json)

### on {#primitives3d-hole-on}

Position a hole on a planar face of the body, using a Face or a supported reference such as plate.top. Use x and y to specify offsets in the coordinate system of that face. The default drilling direction is into the face; an explicit direction can be supplied to the hole constructor.

**Parameter changes.** The hole position follows changes to the supporting face and its position parameters.

**Face selection.** On a combined body, a local top reference selects the unique highest outward-facing planar surface in the body's local top direction. A Face selector requires a unique face matching its normal. Missing faces, equal-height highest faces and references to a different body version are rejected.

**Extruded plates.** For independent sketches in Plane.XY, both the top and bottom faces of positive and negative extrusions can be used. The selected face determines the drilling direction. On the bottom face, the local Y direction is reversed relative to the XY plane. For an unshifted extrusion, a hole at XY coordinates (10, 5) therefore uses x=10 and y=-5 on its bottom face.

Other extrusion planes and general rotated local references have not yet been verified.

**Repeated holes.** Keep the placed hole in a variable if it will be used as the source of a feature pattern. Apply the hole using + to the same body from which the face was selected.


```python
hole.on(target, *, x=0, y=0)
```

**Usage**

Drill a plate using a face-relative entry.

```python
from cbpf import Box, Hole
plate = Box(60, 40, 10)
hole = Hole(d=6).on(plate.top, x=10, y=5)
plate = plate + hole
```

Countersink the underside of an independent extruded plate.

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5)
plate = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face &#124; [Reference](geometry/#geometry-reference) | — | Required | Planar face or supported reference of the body being drilled.  |
| x | Scalar | — | 0 | X offset in the face coordinate system in mm.  |
| y | Scalar | — | 0 | Y offset in the face coordinate system in mm.  |

**Returns:** PlacedHole. A positioned hole to apply with + to the body from which the face was selected.

**Complete examples**

**Face hole**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

**Countersink on negative extrusion bottom**

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5, name="Plate")
model = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_face/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_face/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_face/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-on/2.json)

### at {#primitives3d-hole-placed-at}

Set the first entry of a freely placed hole or group of holes to the specified XYZ coordinates in the owning coordinate system. Other entries retain their positions relative to the first. The original hole or group is unchanged.

The new hole or group does not remove material until it is added to a receiving body with +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.at(x, y, z)
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute X coordinate in mm.  |
| y | Scalar | — | Required | Absolute Y coordinate in mm.  |
| z | Scalar | — | Required | Absolute Z coordinate in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-placed-at/1.json)

### rotate {#primitives3d-hole-rotate}

Rotate a freely placed hole or group about its first entry. The first entry stays fixed, and other entries and all drilling directions rotate with it. When multiple angles are supplied, the rotations are applied in X, Y and Z order in the owning coordinate system. The original hole or group is unchanged.

Specify either a principal axis and angle or the individual axis angles in degrees. Apply the resulting hole or group to a body using +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) &#124; None | — | None | Principal axis in the owning coordinate system.  |
| angle | float &#124; None | — | None | Fixed rotation angle in degrees about axis.  |
| x | float &#124; None | — | None | Fixed rotation angle in degrees about the owning X axis.  |
| y | float &#124; None | — | None | Fixed rotation angle in degrees about the owning Y axis.  |
| z | float &#124; None | — | None | Fixed rotation angle in degrees about the owning Z axis.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.hole-rotate/1.json)

### OvalTube {#primitives3d-oval-tube}

Create a hollow section with an elliptical outer cross-section and a constant inward wall thickness. Both ends are open along Z.

**Dimensions.** Width and depth are the full outer dimensions along X and Y. Width must exceed depth; use Tube for a circular section. All dimensions must be positive.

The wall thickness must be less than the smallest radius of curvature of the outer ellipse, calculated as depth² / (2 × width). This prevents the inward offset from collapsing at the ends of the major axis. The inner boundary is an inward offset of the ellipse, not a smaller ellipse.

**Origin.** Anchor selects a point on the outer bounding box as the local origin.


```python
OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create an elliptical tube with constant wall thickness.

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | mm | Required | Outer X dimension.  |
| depth | Scalar | mm | Required | Outer Y dimension.  |
| wall | Scalar | mm | Required | Positive wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape. One hollow solid with editable dimensions.

**Complete examples**

**Elliptical tube**

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.oval-tube/1.json)

### RectTube {#primitives3d-rect-tube}

Create a hollow rectangular section with sharp corners, constant wall thickness and openings at both ends.

**Dimensions.** Width and depth are the outer dimensions along X and Y. The length h is measured along Z. All dimensions must be positive, and the wall thickness must be less than half the smaller outer dimension.

For an 80 × 50 mm section with a 2 mm wall, the opening measures 76 × 46 mm. The outside dimensions are unchanged by forming the wall inward.

**Origin.** Anchor selects a point on the outer bounding box as the local origin.


```python
RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create a rectangular tube with both ends open.

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | mm | Required | Outer X dimension.  |
| depth | Scalar | mm | Required | Outer Y dimension.  |
| wall | Scalar | mm | Required | Positive wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape. One hollow solid with editable dimensions.

**Complete examples**

**Rectangular tube**

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.rect-tube/1.json)

### Sphere {#primitives3d-sphere}

Create a sphere. Specify exactly one of radius, r or d. The radius or diameter must be finite and greater than zero, in millimeters.

Sphere(10), Sphere(radius=10), Sphere(r=10) and Sphere(d=20) all describe a sphere with a radius of 10 mm.

**Origin.** By default, the origin is at the center of the sphere. Anchor selects a point on the XYZ bounding box, which may lie outside the spherical surface. A sphere does not have a preferred axis.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected bounding-box point remains fixed when dimensions change and placement remains unchanged. The position retains its dependency on the dimension parameters.


```python
Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a sphere with radius 10 mm.

```python
from cbpf import Sphere

model = Sphere(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | mm | None | Radius, supplied positionally or by keyword; finite and positive.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to radius and d.  |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to radius and r.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape. A solid Shape. Geometry is generated when the model is evaluated.

**Complete examples**

**Sphere**

```python
from cbpf import Sphere

model = Sphere(10)
```

**Moved sphere**

```python
from cbpf import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

**Absolute sphere with explicit anchor**

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

**Sphere by diameter**

```python
from cbpf import Sphere

Sphere(d=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.sphere/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.sphere/4.json)

### TaperedBox {#primitives3d-tapered-box}

Create a rectangular solid with a constant cross-section at the bottom and four inward-sloping sides above a specified height.

**Dimensions.** Length and width describe the lower section along X and Y. Height is the total dimension along Z. The transition from_z is measured upward from the bottom, regardless of the selected anchor. It must lie strictly between zero and height.

Inset is the inward offset of each side at the top. It must be positive and less than half the smaller of length and width. The top dimensions are length − 2 × inset and width − 2 × inset.

For a 60 × 40 × 10 mm solid with from_z=5 and inset=5, the lower 5 mm retain the full cross-section, and the top measures 50 × 30 mm.

**Origin.** Anchor selects a point on the outer bounding box as the local origin. The two sections form one solid.


```python
TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a bottom-anchored tapered box.

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Outer X dimension.  |
| width | Scalar | mm | Required | Outer Y dimension.  |
| height | Scalar | mm | Required | Total height.  |
| from_z | Scalar | mm | Required | Transition height from the bottom.  |
| inset | Scalar | mm | Required | Top inset per side.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape. One solid with editable dimensions.

**Complete examples**

**Rectangular solid with tapered top**

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/tapered_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/tapered_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/tapered_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.tapered-box/1.json)

### ThreadedHole {#primitives3d-threaded-hole}

Define a tapped hole using a thread designation such as M6. The standard drill diameter is selected from the thread designation when neither d nor r is supplied. To specify a different drill diameter, supply exactly one of d and r.

**Thread.** The default thread is right-handed. Specify thread_depth to set a separate positive thread length; for a blind hole it must not exceed the drill depth. By default the thread is represented as a cosmetic thread rather than a physical helical groove. Set modeled=True to request the groove. The ease_out option controls its runout and requires modeled=True; specify a positive length or the supported standard or short option.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.


```python
ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)
```

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thread | str | — | Required | Thread designation, for example M6.  |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |
| hand | Literal&#91;'right', 'left'&#93; | — | right | Right-handed or left-handed thread.  |
| thread_depth | Scalar &#124; None | — | None | Optional independent thread depth in mm.  |
| modeled | bool | — | False | Cut a physical thread groove.  |
| ease_out | Scalar &#124; Literal&#91;'standard', 'short'&#93; &#124; None | — | None | Positive groove runout length in mm, or the standard or short option; requires modeled=True.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Complete examples**

**Tapped hole**

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_threaded/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_threaded/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hole_threaded/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.threaded-hole/1.json)

### Torus {#primitives3d-torus}

Create a ring-shaped solid with a circular cross-section around the Z axis.

**Dimensions.** The major radius is the distance from the axis to the center of the circular cross-section. The minor radius is the radius of that cross-section. Both are in millimeters, and the minor radius must be greater than zero and smaller than the major radius.

**Orientation and origin.** Use rotate to change the orientation. Anchor selects the origin from the XYZ bounding box.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected anchor remains fixed during dimension changes.

**Limitations.** Attachment to another body using a relative datum has not yet been verified for this shape.


```python
Torus(*, major, minor, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a torus.

```python
from cbpf import Torus

model = Torus(major=30, minor=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| major | Scalar | mm | Required | Radius from axis to tube center.  |
| minor | Scalar | mm | Required | Positive tube radius smaller than major.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape. A solid Shape. Geometry is generated when the model is evaluated.

**Complete examples**

**Torus**

```python
from cbpf import Torus

Torus(major=30, minor=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/torus/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/torus/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/torus/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.torus/1.json)

### Tube {#primitives3d-tube}

Create a round hollow section with a constant wall thickness and both ends open. The outer diameter and axial length define the outside of the tube; the wall thickness is measured radially inward.

**Dimensions.** All dimensions are in millimeters and must be positive. The wall thickness must be less than half the outer diameter. For example, an outer diameter of 40 mm and a wall thickness of 2 mm give an inner diameter of 36 mm.

**Axis and origin.** Select Axis.X, Axis.Y or Axis.Z to orient the tube. Anchor selects a point on the outer bounding box as the local origin. The wall is formed inward without changing the outside dimensions or the selected origin.


```python
Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)
```

**Usage**

Create a circular tube with both ends open.

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | mm | Required | Outer diameter.  |
| wall | Scalar | mm | Required | Radial wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| axis | [Axis](geometry/#geometry-axis) | — | Axis.Z | Principal cylinder axis.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape. One hollow solid with editable dimensions.

**Complete examples**

**Circular tube**

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/primitives3d.tube/1.json)

## Sketch

### chain {#sketch-chain}

Start an open chain at the specified local XY coordinates in millimeters, inside an active, empty standalone sketch.

Append connected straight lines and supported tangent arcs using line_to and tangent_arc_to. Call finish before leaving the with block. The sketch may contain only one open chain; it cannot contain other curves or patterns. Use a standard plane without explicit origin or rotation.


```python
sketch.chain(*, start)
```

**Usage**

Create an open contour flange.

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Initial local XY point in mm.  |

**Returns:** SketchChain. The active chain for appending more segments.

**Complete examples**

**Contour flange**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.chain/1.json)

### finish {#sketch-chain-finish}

Complete the chain while its sketch is active. The starting and ending points must be different. No line is added to close the contour.

The resulting OpenSketchChain can be used after the sketch is completed, for example to define a sheet-metal contour flange.


```python
chain.finish()
```

**Usage**

Create an open contour flange.

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** OpenSketchChain. The completed open chain.

**Complete examples**

**Contour flange**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.chain-finish/1.json)

### line_to {#sketch-chain-line-to}

Draw a straight segment from the current endpoint to the specified absolute local XY endpoint in millimeters. The segment must have nonzero length. Endpoint coordinates can contain parameter expressions.

The returned chain is the same chain, ready for another segment or finish.


```python
chain.line_to(end)
```

**Usage**

Create an open contour flange.

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute local XY endpoint in mm.  |

**Returns:** SketchChain. The active chain for appending more segments.

**Complete examples**

**Contour flange**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.chain-line-to/1.json)

### tangent_arc_to {#sketch-chain-tangent-arc-to}

Draw a circular arc beginning at the current endpoint, tangent to the preceding straight line, and ending at the specified absolute local XY point in millimeters.

The preceding segment must be a line. The new endpoint must be fixed numeric coordinates and must differ from the arc start. Return the same chain for further segments or finish.


```python
chain.tangent_arc_to(end)
```

**Usage**

Create an open contour flange.

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Fixed local XY endpoint in mm.  |

**Returns:** SketchChain. The active chain for appending more segments.

**Complete examples**

**Contour flange**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.chain-tangent-arc-to/1.json)

### circular_pattern {#sketch-circular-pattern}

Create a circular pattern of earlier geometry in the same sketch. Count includes the original and must evaluate to an integer from 2 to 500. The center is a fixed local XY point; by default it is the sketch origin.

**Angle.** Specify a nonzero signed angular extent in degrees, with magnitude at most 360. For a full circle, the angle between copies is 360 degrees divided by count. For a partial circle, divide the specified extent by count minus one, so the first and last instances span the full extent. For example, four instances over 360 degrees are spaced 90 degrees apart; four over 180 degrees are spaced 60 degrees apart.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

The returned pattern includes the original geometry and its copies.


```python
sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)
```

**Usage**

Create an associative circular sketch pattern.

```python
from cbpf import Box, Circle2D, Faces, Sketch

count_count = 4
angle_deg = 360
radius_mm = 30

plate = Box(120, 120, 10)
with Sketch("Circular holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8).move(x=radius_mm)
    sketch.circular_pattern(seed, count=count_count, angle=angle_deg)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| center | tuple&#91;float, float&#93; &#124; None | — | None | Fixed local center; omitted means origin.  |
| angle | Scalar | — | 360 | Signed angular extent in degrees.  |
| alignment | str | — | start | Source alignment.  |
| reversed | bool | — | False | Reverse direction.  |

**Returns:** SketchPattern. The original geometry and its copies for subsequent sketch operations.

**Complete examples**

**Create an associative circular sketch pattern.**

```python
from cbpf import Box, Circle2D, Faces, Sketch

count_count = 4
angle_deg = 360
radius_mm = 30

plate = Box(120, 120, 10)
with Sketch("Circular holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8).move(x=radius_mm)
    sketch.circular_pattern(seed, count=count_count, angle=angle_deg)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.circular-pattern/1.json)

### exclude {#sketch-exclude}

Choose every circular region in the initial grid except the positions listed in indices.

The grid must be a rectangular pattern of one circle. Indices (i, j) are zero-based positions in the original grid, along the specified local pattern directions.

The selection identifies the circular regions to extrude. It does not remove or suppress curves in the sketch. Pass the result to the profiles argument of Sketch.extrude.

**Parameter changes.** The selected regions are fixed to the initial set of curves. New grid positions created by a count change are not automatically included. Deleting a selected curve can invalidate the extrusion.


```python
grid.exclude(indices)
```

**Usage**

Omit two holes from the extrusion.

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True, profiles=grid.exclude([(0, 0), (8, 6)]))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| indices | list&#91;tuple&#91;int, int&#93;&#93; | — | Required | Initial grid positions.  |

**Returns:** SketchProfileSelection. Selected regions for Sketch.extrude in the same sketch.

**Complete examples**

**Cut the grid except selected circular regions**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(
    through_all=True, profiles=grid.exclude([(0, 0), (8, 6)])
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/profile_grid_exclude/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/profile_grid_exclude/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/profile_grid_exclude/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.exclude/1.json)

### line {#sketch-line}

Create an open chain consisting of one straight segment from start to end. Both points are absolute local XY coordinates in millimeters and must differ.

This is equivalent to starting a chain, appending one line and finishing it. Complete the standalone Sketch before using the returned line as the fold line of a sheet-metal body.


```python
sketch.line(*, start, end)
```

**Usage**

Create a sheet with a sketch-defined fold.

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Initial local XY point in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Final local XY point in mm.  |

**Returns:** OpenSketchChain. The completed open line.

**Complete examples**

**Sheet-metal fold**

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.line/1.json)

### linear_pattern {#sketch-linear-pattern}

Create a row of equally spaced copies of earlier geometry in the same sketch. Count includes the original and must initially evaluate to an integer from 1 to 500. Spacing is the nonzero pitch between adjacent instances, in millimeters. Both count and pitch may contain parameter expressions.

**Direction.** Use Axis.X, Axis.Y or a nonzero in-plane Vector(x, y, 0). The direction is relative to the sketch, independent of its orientation in the owning coordinate system. Use rectangular_pattern for a grid with two directions.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Automatic suppression.** Set auto_suppress=True to switch off the cut made exclusively from this row when a later count change reaches zero, and restore it when the count becomes positive. The initial count must still be positive. Supported cases are a final ordinary cut or an eligible cut on flat sheet metal before folding. Mixed sketches, chained patterns and explicit profile selections are not supported for automatic suppression.

The returned pattern includes the original geometry and its copies.


```python
sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)
```

**Usage**

Create one row of editable holes.

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

Automatically suppress the exclusive optional row at zero.

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch, cadmath

length_mm = 250
count = cadmath.max(0, cadmath.floor((length_mm - 91.7) / 100) + 1)
plate = Box(80, length_mm, 4)
with Sketch("Optional holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(
        seed, count=count, spacing=100, direction=Axis.Y,
        alignment="center", auto_suppress=True,
    )
model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) | — | Axis.X | Local in-plane direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse the row direction.  |
| auto_suppress | bool | — | False | Suppress the exclusive applied cut when a later count becomes zero.  |

**Returns:** SketchPattern. The original geometry and its copies for subsequent sketch operations.

**Complete examples**

**Linear holes**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.linear-pattern/1.json)

### mirror {#sketch-mirror}

Reflect earlier geometry in the same sketch across its local X or Y axis. The reflected curves are linked to the source by symmetry constraints, and the original curves remain in the sketch.

The returned pattern refers only to the reflected copies. Unlike a linear, rectangular or circular pattern, it excludes the original source. Mirroring the result of an earlier mirror therefore does not mirror that earlier original again.

**Parameter changes.** When a mirror or another pattern uses an earlier pattern, it refers to that pattern's initial set of curves. Curves newly created by a later count change are not automatically included.


```python
sketch.mirror(source, axis)
```

**Usage**

Create linked reflected sketch curves.

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| axis | [Axis](geometry/#geometry-axis) | — | Required | Local X or Y axis.  |

**Returns:** SketchPattern. The reflected curves for subsequent sketch operations.

**Complete examples**

**Create linked reflected sketch curves.**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.mirror/1.json)

### rectangular_pattern {#sketch-rectangular-pattern}

Create a grid of copies of earlier geometry in the same sketch. Count=(nx, ny) gives the number of instances along the sketch's local X and Y directions. Both include the original position, may contain parameter expressions and must initially be positive integers. The total must not exceed 500.

**Spacing.** A scalar spacing sets the same pitch in both directions. Use spacing=(dx, dy) for different pitches. Pitches are nonzero distances in millimeters.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can each be supplied once for both axes or as an X/Y pair.

**Omitting instances.** Use suppress with a list of zero-based (i, j) indices to change selected generated circles to construction geometry. Indices refer to the initial grid along the specified directions. The original circle cannot be suppressed, and a suppressed grid cannot be chained into another pattern.

Surviving instances retain their construction status when parameters change. Deleted and later recreated instances lose that status. Suppression is not a dynamic complement of the selected positions. Later pattern operations refer to the initial set of curves.

The returned pattern includes the original geometry and its copies.


```python
sketch.rectangular_pattern(source, *, count, spacing, alignment='start', reversed=False, suppress=None)
```

**Usage**

Create an associative rectangular sketch pattern.

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Counts along local X and Y including the original.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared pitch or X/Y pitches in mm.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Shared or X/Y original alignment.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Shared or X/Y reversal.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial generated circle positions to suppress.  |

**Returns:** SketchPattern. The original geometry and its copies for subsequent sketch operations.

**Complete examples**

**Create an associative rectangular sketch pattern.**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.rectangular-pattern/1.json)

### select {#sketch-select}

Choose the circular regions at the specified initial grid indices. Other regions are not selected.

The grid must be a rectangular pattern of one circle. Indices (i, j) are zero-based positions in the original grid, along the specified local pattern directions.

The selection identifies the circular regions to extrude. It does not remove or suppress curves in the sketch. Pass the result to the profiles argument of Sketch.extrude.

**Parameter changes.** The selected regions are fixed to the initial set of curves. New grid positions created by a count change are not automatically included. Deleting a selected curve can invalidate the extrusion.


```python
grid.select(indices)
```

**Usage**

Choose two holes.

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True, profiles=grid.select([(0, 0), (8, 6)]))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| indices | list&#91;tuple&#91;int, int&#93;&#93; | — | Required | Initial grid positions.  |

**Returns:** SketchProfileSelection. Selected regions for Sketch.extrude in the same sketch.

**Complete examples**

**Cut only two selected circular regions**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True, profiles=grid.select([(0, 0), (8, 6)]))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/profile_grid_select/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/profile_grid_select/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/profile_grid_select/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.select/1.json)

### Sketch {#sketch-sketch}

Use Sketch with a Python with statement to collect planar curves in a local coordinate system. The sketch may contain profiles, lines or supported pattern operations. It does not create a solid or modify another body until a modeling operation is applied.

**Sketch lifetime.** Create and change the entities inside the with block. Leaving the block successfully completes the sketch. A completed sketch cannot be modified or opened again. Do not nest sketch contexts.

**Plane.** Use Plane.XY, Plane.XZ or Plane.YZ, a ConstructionPlane, a named body reference or a Face. All curve coordinates are local to the selected plane. A standard-plane offset moves the sketch along its positive normal; for XZ this is the negative Y direction. A body reference supplies its coordinate system, whereas a Face attaches the sketch to an actual planar face in SolidCraft.

**Extruded body references.** For finite standard-plane extrusions, the original extent determines the cap references: top and bottom for XY, front and back for XZ, and right and left for YZ. A reference taken from an earlier extrusion retains its original extent and orientation after a later finite join or cut on the same body. It does not automatically select a new exterior face.

Single unpatterned rectangle, rounded rectangle and circle extrusions also support exact side references. Fixed rotations carry the reference coordinate system with the body. For supported joined extrusions with matching support normals, the current outer reference follows the outer extent of both operands. Arbitrary contour-side references, parameter-dependent angular reference frames and general extreme points after cuts are not supported.

**Custom planes.** A reusable ConstructionPlane retains its translations and rotations, including parameter dependencies. Do not combine it with offset, origin or rotation. Alternatively, specify an explicit origin in owning XYZ coordinates and a fixed rotation tuple in degrees, applied X then Y then Z about that origin. These keywords require a standard plane and zero offset.

Explicit coordinate systems are supported for sketching and finite extrusion. Their use for revolve, loft and path patterns has not yet been verified.


```python
Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)
```

**Usage**

Draw a rectangular plate with two circular holes.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Sketch | User-facing name.  |
| plane | [Plane](geometry/#geometry-plane) &#124; [ConstructionPlane](geometry/#geometry-constructionplane) &#124; [Reference](geometry/#geometry-reference) &#124; Face | — | Plane.XY | Standard plane, construction plane, body reference or planar face.  |
| offset | Scalar | mm | 0 | Signed standard-plane normal displacement.  |
| origin | tuple&#91;Scalar, Scalar, Scalar&#93; &#124; None | mm | None | Explicit XYZ coordinates in the owning coordinate system.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | deg | None | Fixed XYZ angles about the owning axes.  |

**Returns:** Sketch. A completed planar sketch.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Explicit oblique sketch frame**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Tilted", plane=Plane.XY, origin=(2, 3, 8), rotation=(0, 45, 0)) as sketch:
    Rectangle2D(12, 6)

model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/sketch.sketch/3.json)

## Components

### align {#components-align-component}

Translate the receiving occurrence along the target datum's normal until the two parallel datum planes coincide. Its orientation and coordinates within the plane remain unchanged.

The child datum must belong to the receiving occurrence; the target must belong to another occurrence in the same active owner. A named nested assembly can expose a member datum using child().datum().

This changes placement only; it creates no material union or mechanical joint.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
component.align(target, child)
```

**Usage**

Select or position an exact component occurrence datum.

```python
part.align(base.datum(Anchor.TOP), part.datum(Anchor.BOTTOM))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| child | OccurrenceDatum | — | Required | Exact datum belonging to the receiver.  |

**Returns:** Component. The same occurrence with its updated placement.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.align-component/1.json)

### align {#components-align-occurrence}

Translate the receiving occurrence along the target datum's normal until the two parallel datum planes coincide. Its orientation and coordinates within the plane remain unchanged.

The child datum must belong to the receiving occurrence; the target must belong to another occurrence in the same active owner. A named nested assembly can expose a member datum using child().datum().

This changes placement only; it creates no material union or mechanical joint.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
occurrence.align(target, child)
```

**Usage**

Select or position an exact component occurrence datum.

```python
linked.align(base.datum(Anchor.TOP), linked.datum(Anchor.BOTTOM))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| child | OccurrenceDatum | — | Required | Exact datum belonging to the receiver.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.align-occurrence/1.json)

### Assembly {#components-assembly}

Use an Assembly context to collect component occurrences and nested assemblies under one name. Their geometry remains separate; neither Boolean union nor mechanical joints are created automatically.

**Hierarchy.** Adding sibling components or assemblies creates an unnamed selection. A chain of additions remains flat rather than creating a separate assembly for each +. Named assemblies preserve their hierarchy.

To move or copy a group as one reusable unit, define a named assembly with a context or the assembly decorator. Named assemblies support the same placement and linked-copy operations as components.


```python
Assembly(name, *, occurrence_name=None)
```

**Usage**

Author two linked boards in a named assembly.

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    board.copy(name="Second").at(x=80)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | User-facing assembly definition name.  |
| occurrence_name | str &#124; None | — | None | Optional first occurrence label.  |

**Returns:** Assembly. The named assembly definition.

**Complete examples**

**Static assembly context**

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    other = board.copy(name="Second")
    other.at(x=80)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_context/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.assembly/1.json)

### assembly {#components-assembly-decorator}

Decorate a class whose build() creates local component occurrences. Return None to retain the local members, return one local member, or return their complete local composition. The resulting named assembly is a reusable hierarchy that may contain other named assemblies. It does not create mechanical joints automatically.

**Parameters.** Explicitly selected local and imported factories use the component root parameter binding. Child defaults remain fixed unless explicitly published.

**Reuse and variants.** The callable factory also exposes instance(), with_material() and with_appearance(). Reuse compatible definitions within the same owning context with instance(); each occurrence starts at the origin without rotation. Use copy() to inherit an existing occurrence's pose. Presentation variants are separate callable factories, and their defaults do not override independently owned child geometry.


```python
assembly(cls=None, *, name=None)
```

**Usage**

Compose reusable linked component occurrences.

```python
from cbpf import Box, assembly, component

@component
class Plate:
    def build(self):
        return Box(60, 40, 10)

@assembly
class Frame:
    def build(self):
        first = Plate()
        return first + first.copy().at(x=80)

model = Frame()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| cls | type &#124; None | — | None | Model class with build().  |
| name | str &#124; None | — | None | Optional definition name.  |

**Returns:** Assembly. The decorator returns a factory; calling it returns a completed named Assembly.

**Complete examples**

**Static assembly decorator**

```python
from cbpf import Box, assembly, component


@component
class Plate:
    def build(self):
        return Box(60, 40, 10)


@assembly
class Frame:
    def build(self):
        first = Plate()
        second = first.copy(name="Right").at(x=80)
        return first + second


model = Frame()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.assembly-decorator/1.json)

### at {#components-at-component}

Set the occurrence origin to the specified XYZ coordinates in millimeters, measured in the parent coordinate system. Omitted coordinates are zero. Without rotation, preserve the current orientation. Otherwise supply an absolute XYZ rotation tuple in degrees.

The method changes the occurrence placement, not the shared component definition, and returns the same occurrence.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
component.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.at-component/1.json)

### at {#components-at-occurrence}

Set the occurrence origin to the specified XYZ coordinates in millimeters, measured in the parent coordinate system. Omitted coordinates are zero. Without rotation, preserve the current orientation. Otherwise supply an absolute XYZ rotation tuple in degrees.

The method changes the occurrence placement, not the shared component definition, and returns the same occurrence.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
occurrence.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.at-occurrence/1.json)

### attach {#components-attach-component}

Create a mechanical joint between two completed sibling occurrences. The target stays stationary during attachment and the receiving occurrence is the moving member. Specify kind="revolute" explicitly; this is the only supported joint type.

**Joint frames.** Supply fixed AnchorFrame values in the local coordinate systems of the two components, or names of frames provided by their anchors() methods. Parent identifies the stationary frame; child identifies the moving frame.

**Angle and limits.** Value is the initial angle in degrees. Optional limits specify the minimum and maximum permitted angles. Flip reverses the mating orientation. The joint name must be unique within its owner.

Unlike align and on, attach creates a persistent revolute joint in SolidCraft. Joint chains, copying attached assemblies, parameter-dependent frames, topology references and explicitly placed moving members are not supported.


```python
component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')
```

**Usage**

Create a hinge with a revolute joint.

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence | — | Required | Stationary sibling occurrence.  |
| parent | str &#124; [AnchorFrame](geometry/#geometry-anchorframe) | — | Required | Target component-local frame.  |
| child | str &#124; [AnchorFrame](geometry/#geometry-anchorframe) | — | Required | Moving component-local frame.  |
| kind | str | — | Required | Joint type; use revolute.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional minimum and maximum angles in degrees.  |
| flip | bool | — | False | Reverse the mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Component. The same moving occurrence with its joint.

**Complete examples**

**Hinge with revolute joint**

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf(name="LeafA")
leaf_b = HingeLeaf(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hinge/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hinge/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hinge/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_hinge/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.attach-component/1.json)

### attach {#components-attach-occurrence}

Create a mechanical joint between two completed sibling occurrences. The target stays stationary during attachment and the receiving occurrence is the moving member. Specify kind="revolute" explicitly; this is the only supported joint type.

**Joint frames.** Supply fixed AnchorFrame values in the local coordinate systems of the two components, or names of frames provided by their anchors() methods. Parent identifies the stationary frame; child identifies the moving frame.

**Angle and limits.** Value is the initial angle in degrees. Optional limits specify the minimum and maximum permitted angles. Flip reverses the mating orientation. The joint name must be unique within its owner.

Unlike align and on, attach creates a persistent revolute joint in SolidCraft. Joint chains, copying attached assemblies, parameter-dependent frames, topology references and explicitly placed moving members are not supported.


```python
occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')
```

**Usage**

Create a hinge with a revolute joint.

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence | — | Required | Stationary sibling occurrence.  |
| parent | str &#124; [AnchorFrame](geometry/#geometry-anchorframe) | — | Required | Target component-local frame.  |
| child | str &#124; [AnchorFrame](geometry/#geometry-anchorframe) | — | Required | Moving component-local frame.  |
| kind | str | — | Required | Joint type; use revolute.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional minimum and maximum angles in degrees.  |
| flip | bool | — | False | Reverse the mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Occurrence. The same moving occurrence with its joint.

**Complete examples**

**Linked hinge with revolute joint**

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf.instance(name="LeafA")
leaf_b = HingeLeaf.instance(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hinge_linked/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hinge_linked/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/hinge_linked/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_hinge_linked/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.attach-occurrence/1.json)

### child {#components-child-component}

Find one direct child occurrence by its explicit occurrence label or, if unnamed, its unique definition name. Missing and ambiguous names are rejected.

The returned ChildReference is a read-only reference to the selected occurrence within the hierarchy. Use child() again to descend through nested assemblies, or select a datum or named feature. The lookup does not modify the model and does not rely on automatically generated CAD names or identifiers.


```python
component.child(name)
```

**Usage**

Find a child in a named parent.

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Explicit occurrence label or unique unnamed definition name.  |

**Returns:** ChildReference. The read-only path to the selected child.

**Complete examples**

**Nested named components**

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.child-component/1.json)

### child {#components-child-occurrence}

Find one direct child occurrence by its explicit occurrence label or, if unnamed, its unique definition name. Missing and ambiguous names are rejected.

The returned ChildReference is a read-only reference to the selected occurrence within the hierarchy. Use child() again to descend through nested assemblies, or select a datum or named feature. The lookup does not modify the model and does not rely on automatically generated CAD names or identifiers.


```python
occurrence.child(name)
```

**Usage**

Find a child in a named parent.

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Explicit occurrence label or unique unnamed definition name.  |

**Returns:** ChildReference. The read-only path to the selected child.

**Complete examples**

**Nested named components**

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.child-occurrence/1.json)

### child {#components-child-reference}

Find one direct child occurrence by its explicit occurrence label or, if unnamed, its unique definition name. Missing and ambiguous names are rejected.

The returned ChildReference is a read-only reference to the selected occurrence within the hierarchy. Use child() again to descend through nested assemblies, or select a datum or named feature. The lookup does not modify the model and does not rely on automatically generated CAD names or identifiers.


```python
child_reference.child(name)
```

**Usage**

Find a child in a named parent.

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Explicit occurrence label or unique unnamed definition name.  |

**Returns:** ChildReference. The read-only path to the selected child.

**Complete examples**

**Nested named components**

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.child-reference/1.json)

### Component {#components-component}

Use a Component context to collect solids and child components in its local coordinate system. Bodies remain independent unless you explicitly join them with a Boolean operation.

A component may contain multiple sheet-metal and solid bodies. Each sheet retains its own sheet rule, operation history and flat pattern.

**Placement.** The first occurrence starts at the origin with no rotation. Use occurrence_name to give it a distinct label. Grounding is not supported by this constructor.

**Properties.** Optional material and appearance supply defaults for directly owned final bodies. They do not automatically change independently owned child geometry.


```python
Component(name, *, occurrence_name=None, material=None, appearance=None)
```

**Usage**

Author a bracket with two independent solids.

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | User-facing component name.  |
| occurrence_name | str &#124; None | — | None | Optional first occurrence label.  |
| material | MaterialIR &#124; None | — | None | Optional default physical material.  |
| appearance | str &#124; None | — | None | Optional default RGB appearance.  |

**Returns:** Component. The completed component definition.

**Complete examples**

**Component context**

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.component/1.json)

### ComponentProperties {#components-component-properties}

Create an immutable profile of component properties. Declare properties = ComponentProperties() on a decorated model class to opt in.

**Variants.** Factory with_properties(profile) replaces all fields. with_material, with_appearance and with_compensation each replace only one property and retain the other fields.

**Geometry and appearance.** Material and appearance retain their normal presentation behavior. Compensation is a per-side dimensional correction that affects only dimensions explicitly adjusted in build(). It does not automatically modify geometry, propagate to children or introduce a CAD parameter. Omit compensation for zero correction.


```python
ComponentProperties(*, material=None, appearance=None, compensation=None)
```

**Usage**

Create a printed variant without changing its original factory.

```python
from cbpf import Compensation, ComponentProperties, Material

PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
# PrintedPin = Pin.with_properties(PRINT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| material | MaterialIR &#124; None | — | None | Default physical material, or None.  |
| appearance | str &#124; None | — | None | Opaque RGB or Red/Blue, or None.  |
| compensation | Compensation &#124; None | — | None | Per-side policy; None means no correction.  |

**Returns:** ComponentProperties. Immutable complete component profile.

**Complete examples**

**Component profile and explicit compensated width**

```python
from cbpf import Box, Compensation, ComponentProperties, Material, component, shrink


@component
class Pin:
    diameter_mm = 10
    properties = ComponentProperties()

    def build(self):
        return Box(shrink(self.diameter_mm, self.properties.compensation), 6, 4)


PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
PrintedPin = Pin.with_properties(PRINT)
model = PrintedPin()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_properties/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_properties/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_properties/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.component-properties/1.json)

### Composition {#components-compose}

Use + to collect independent Component, Occurrence or named Assembly members within their common owning context. An addition chain of unnamed selections remains flat. Explicitly named assemblies retain their nested hierarchy.

The operation preserves the defined copy and placement order. It does not join material, create a CAD group for each addition or establish a mechanical joint. Raw Shape operands use the separate Boolean addition operation.


```python
a + b
```

**Usage**

Compose two linked plates.

```python
from cbpf import Box, assembly, component

@component
class Plate:
    def build(self):
        return Box(60, 40, 10)

@assembly
class Frame:
    def build(self):
        first = Plate()
        return first + first.copy(name="Right").at(x=80)

model = Frame()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Component &#124; Occurrence | — | Required | First independent occurrence or composition.  |
| b | Component &#124; Occurrence | — | Required | Another sibling occurrence or composition.  |

**Returns:** Assembly. An unnamed selection of sibling occurrences.

**Complete examples**

**Static assembly decorator**

```python
from cbpf import Box, assembly, component


@component
class Plate:
    def build(self):
        return Box(60, 40, 10)


@assembly
class Frame:
    def build(self):
        first = Plate()
        second = first.copy(name="Right").at(x=80)
        return first + second


model = Frame()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.compose/1.json)

### configure {#components-configure}

Define named configuration rows that set editable parameters and suppress or restore named modeling features. Supply the actual Parameter and Feature references as columns, and provide row values in the same order. The active row selects the initial configuration.

Use drives to define independent checkbox overrides of configured parameters. Parameter columns can also change occurrence positions.

**Shared definitions.** Linked occurrences share the feature history of their component definition; suppressing each occurrence independently is not supported. An independent component consisting of one Box may be switched off and on through its named creation feature. This changes its physical geometry, not the occurrence itself.

Apply the configuration to the completed final component. Only one configuration is attached to that component.


```python
component.configure(*, active, columns, rows, drives=None)
```

**Usage**

Configure a reusable child feature from the final component.

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Editable parameters and completed named features, in column order.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Named rows with one value per column.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox controls for parameter overrides.  |

**Returns:** Component. Same completed component.

**Complete examples**

**Configured child definition**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Display plate positions**

```python
from cbpf import Assembly, Box, Component, Parameter

plate_y_mm = Parameter("plate_y_mm", 8)
plate_z_mm = Parameter("plate_z_mm", 0)

with Assembly("Display") as model:
    with Component("Screen"):
        Box(80, 10, 50)
    with Component("Plate") as plate:
        Box(80, 2, 50)
    plate.at(y=plate_y_mm, z=plate_z_mm)

model.configure(
    active="Front",
    columns=(plate_y_mm, plate_z_mm),
    rows={
        "Front": (8, 0),
        "Rear": (-8, 0),
        "Below": (0, -55),
        "Service": (25, 0),
    },
)
```

**Optional front and rear display plates**

```python
from cbpf import Assembly, Box, Component, Material, feature

steel = Material("DisplaySteel", density_g_cm3=7.85)


def plate_geometry():
    with feature("PlateBox"):
        return Box(80, 2, 50)


with Assembly("Display") as model:
    with Component("Screen") as screen:
        Box(80, 10, 50)
    screen.with_material(steel)

    with Component("FrontPlate") as front:
        plate_geometry()
    front.with_material(steel)

    with Component("RearPlate") as rear:
        plate_geometry()
    rear.with_material(steel)

    front.at(y=8)
    rear.at(y=-8)

model.configure(
    active="Front",
    columns=(front.feature("PlateBox"), rear.feature("PlateBox")),
    rows={
        "Front": (False, True),
        "Rear": (True, False),
        "Both": (False, False),
        "None": (True, True),
    },
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.configure/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.configure/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.configure/3.json)

### copy {#components-copy}

Create a new occurrence that refers to the same component definition as the source. It starts at the source's current position and orientation; geometry is not rebuilt.

Subsequent placement changes affect only the selected occurrence. Geometry edits to the shared definition affect its linked occurrences. An optional unique name identifies the occurrence in its owner without renaming the CAD component definition.


```python
component.copy(*, name=None)
```

**Usage**

Create linked copies.

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional unique occurrence label.  |

**Returns:** Occurrence. The new linked placement.

**Complete examples**

**Linked component copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.copy/1.json)

### copy {#components-copy-occurrence}

Create a new occurrence that refers to the same component definition as the source. It starts at the source's current position and orientation; geometry is not rebuilt.

Subsequent placement changes affect only the selected occurrence. Geometry edits to the shared definition affect its linked occurrences. An optional unique name identifies the occurrence in its owner without renaming the CAD component definition.


```python
occurrence.copy(*, name=None)
```

**Usage**

Create linked copies.

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional unique occurrence label.  |

**Returns:** Occurrence. The new linked placement.

**Complete examples**

**Linked component copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.copy-occurrence/1.json)

### datum {#components-datum-child}

Choose one of Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK to identify a reference on the final body. If the component contains one final body, no body name is needed. Otherwise supply the unique local body name.

The returned OccurrenceDatum identifies the exact body and occurrence path, including any nested assembly members. It does not depend on automatically generated CAD names or a guessed assembly bounding box. Use this reference for geometric placement with align or on.


```python
child.datum(anchor, *, body=None)
```

**Usage**

Select or position an exact component occurrence datum.

```python
datum = group.child("Base").datum(Anchor.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| anchor | [Anchor](geometry/#geometry-anchor) | — | Required | Cardinal reference direction on the selected body.  |
| body | str &#124; None | — | None | Unique final body name if more than one body exists.  |

**Returns:** OccurrenceDatum. A datum reference to the selected body and occurrence path.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.datum-child/1.json)

### datum {#components-datum-component}

Choose one of Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK to identify a reference on the final body. If the component contains one final body, no body name is needed. Otherwise supply the unique local body name.

The returned OccurrenceDatum identifies the exact body and occurrence path, including any nested assembly members. It does not depend on automatically generated CAD names or a guessed assembly bounding box. Use this reference for geometric placement with align or on.


```python
component.datum(anchor, *, body=None)
```

**Usage**

Select or position an exact component occurrence datum.

```python
datum = part.datum(Anchor.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| anchor | [Anchor](geometry/#geometry-anchor) | — | Required | Cardinal reference direction on the selected body.  |
| body | str &#124; None | — | None | Unique final body name if more than one body exists.  |

**Returns:** OccurrenceDatum. A datum reference to the selected body and occurrence path.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.datum-component/1.json)

### datum {#components-datum-occurrence}

Choose one of Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK to identify a reference on the final body. If the component contains one final body, no body name is needed. Otherwise supply the unique local body name.

The returned OccurrenceDatum identifies the exact body and occurrence path, including any nested assembly members. It does not depend on automatically generated CAD names or a guessed assembly bounding box. Use this reference for geometric placement with align or on.


```python
occurrence.datum(anchor, *, body=None)
```

**Usage**

Select or position an exact component occurrence datum.

```python
datum = linked.datum(Anchor.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| anchor | [Anchor](geometry/#geometry-anchor) | — | Required | Cardinal reference direction on the selected body.  |
| body | str &#124; None | — | None | Unique final body name if more than one body exists.  |

**Returns:** OccurrenceDatum. A datum reference to the selected body and occurrence path.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.datum-occurrence/1.json)

### component {#components-decorator}

Decorate a model class with component. Calling the decorated class creates a fresh component definition. In build(), create local geometry and return None to retain independent roots, or return the single locally authored final Shape.

**Model parameters.** When a factory call is explicitly selected as the model root, its reachable public numeric constructor arguments or plain class fields become editable inputs. This works for local classes, imported classes, qualified module calls and import aliases. The root binding is retained through supported presentation and property variants. Helper and child calls outside that selected root keep numeric inputs fixed; existing parameter expressions retain their dependencies. Inherited class fields are resolved without modifying the class. Explicit Parameter inputs can expose independent child dimensions.

**Create-time choices.** Python Enum and IntEnum members retain their identity in defaults, overrides and constructors. Only the chosen branch creates geometry. An enum choice does not create an editable CAD parameter.

**Names.** The optional decorator name sets the component definition name. The name supplied when calling the factory labels its occurrence.

**Independent and linked definitions.** Ordinary Part() calls create separate definitions. Use Part.instance() to reuse a compatible definition within one owning context. Repeated compatible instance calls start each occurrence at the origin with no rotation. In contrast, copy() starts at the source occurrence's pose.

Reuse depends on literal types, defaults, immutable tuples, enums, presentation properties and the identities of parameter bindings. Mutable or custom arguments and variadic constructors are not supported for instance reuse. An explicitly selected model = Part.instance(...) root also retains editable parameter binding, including imported and variant factories. That editable root is independent of earlier fixed instances.

**Property profiles.** Declare properties = ComponentProperties() on the class to opt in. In build(), read self.properties.compensation and explicitly apply grow or shrink to the dimensions requiring correction. with_properties(profile) replaces the entire profile; with_compensation(policy) changes only the correction. The other with_* methods retain the remaining fields.

The selected profile is bound after __init__ and before build(). Property variants assigned to model or called as a direct factory chain retain standalone root parameter binding. A class that has not opted in can use grouped presentation but cannot select a nonzero compensation policy. Compensation does not automatically alter geometry, propagate to children or create additional CAD parameters.

**Presentation variants.** The factory methods with_material(Material) and with_appearance(color) return new callable variants without building geometry or changing the original. Colors accept opaque #RRGGBB and the names Red and Blue without case sensitivity. Distinct presentation variants create distinct definitions. These factory methods do not change the behavior of presentation methods on completed components.


```python
component(cls=None, *, name=None)
```

**Usage**

Declare and author a bracket.

```python
from cbpf import Box, component

@component
class Bracket:
    def build(self):
        return Box(60, 40, 10)

Bracket()
```

Reuse an immutable red definition with independent placements.

```python
from cbpf import Box, component

@component
class Part:
    def build(self):
        return Box(10, 6, 4)

RedPart = Part.with_appearance("Red")
left = RedPart.instance().at(x=-40)
right = RedPart.instance().at(x=40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| cls | type &#124; None | — | None | Model class with build().  |
| name | str &#124; None | — | None | Optional definition name.  |

**Returns:** Component. The decorator returns a factory; calling it returns a completed Component.

**Complete examples**

**Component decorator**

```python
from cbpf import Box, Cylinder, component


@component
class Bracket:
    def build(self):
        Box(60, 40, 10)
        Cylinder(d=10, h=20).move(x=45)


Bracket()
Box(10, 10, 10).move(x=-50)
```

**Editable class-based plate**

```python
from cbpf import Box, component


@component
class Plate:
    width_mm = 60
    depth_mm = 40
    height_mm = 10

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
```

**Explicit fresh instances**

```python
from cbpf import Box, component

@component
class Part:
    def build(self):
        return Box(10, 6, 4)

RedPart = Part.with_appearance("Red")
left = RedPart.instance().at(x=-40)
right = RedPart.instance().at(x=40)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.decorator/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.decorator/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.decorator/3.json)

### DrawingDimension {#components-drawing-dimension}

Describe a measurement to include in a drawing of the completed model. Select the front, top, right or iso view.

**Measurement type.** Use linear for two model points, faces for two parallel planar faces, or radial for a circular edge seen face-on. Linear and faces require a and b and accept aligned, horizontal or vertical direction. Radial requires edge instead and can request radius or diameter. The selection coordinates refer to the 3D model, not to the drawing sheet.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

The definition records an annotation; it does not change model geometry. Pass it to with_drawing(dimensions=...). The linear(), faces() and radial() factories provide shorter forms for the corresponding measurements.


```python
DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

For an 80 mm wide centered plate, select its two parallel side faces. Pass the value through Component.with_drawing(dimensions=...). The faces, linear and radial factories below are shorter ways to express a particular kind.

```python
from cbpf import DrawingDimension

width = DrawingDimension(
    "front", "faces", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| kind | str | — | Required | Dimension kind: linear, faces or radial. Linear/faces require a and b; radial requires edge.  |
| a | XYZ &#124; None | — | None | First model-space XYZ pick for a linear or face dimension.  |
| b | XYZ &#124; None | — | None | Second model-space XYZ pick for a linear or face dimension.  |
| edge | XYZ &#124; None | — | None | Model-space XYZ pick on a circular edge for a radial dimension.  |
| direction | str | — | aligned | Dimension orientation: aligned, horizontal or vertical (linear and face dimensions).  |
| diameter | bool &#124; None | — | None | For a radial dimension: request diameter (True), radius (False), or use the SolidCraft default (None).  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-dimension/1.json)

### faces {#components-drawing-faces}

Select two parallel planar faces by supplying one XYZ point on each face in model coordinates. Choose the drawing view in which the dimension should appear and use aligned, horizontal or vertical orientation.

The dimension measures the selected model geometry rather than a distance between paper points. It is associated with the model measurement.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

Pass the returned definition to with_drawing(dimensions=...).


```python
DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

Measure the width between the side faces of a centered 80 mm wide plate in the front view.

```python
from cbpf import DrawingDimension

width = DrawingDimension.faces(
    "front", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| a | XYZ | — | Required | Model-space XYZ point on the first planar face.  |
| b | XYZ | — | Required | Model-space XYZ point on the second parallel planar face.  |
| direction | str | — | aligned | Dimension orientation: aligned, horizontal or vertical.  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-faces/1.json)

### linear {#components-drawing-linear}

Supply two XYZ points in the model coordinate system and choose the drawing view. Use aligned, horizontal or vertical orientation to specify how the dimension is displayed in that view.

The points identify the model geometry to measure, not positions on the drawing sheet.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

Pass the returned definition to with_drawing(dimensions=...).


```python
DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

For a centered 80 × 50 × 8 mm plate, pick the two corners of its top front edge. The picks are model coordinates, not paper coordinates.

```python
from cbpf import DrawingDimension

width = DrawingDimension.linear(
    "top", (-40, -25, 4), (40, -25, 4),
    direction="horizontal",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| a | XYZ | — | Required | First model-space XYZ point.  |
| b | XYZ | — | Required | Second model-space XYZ point.  |
| direction | str | — | aligned | Dimension orientation: aligned, horizontal or vertical.  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-linear/1.json)

### DrawingNote {#components-drawing-note}

Create a nonempty text annotation positioned at an XY coordinate in paper millimeters. The coordinate is on the drawing sheet, not in the 3D model.

Cap_mm specifies the printed capital-letter height, from 0.5 to 100 mm. Use left, centre or right to align the text relative to the given point.

Pass the returned DrawingNote value to with_drawing(notes=...). This describes an annotation without modifying model geometry.


```python
DrawingNote(content, at, cap_mm=3.5, align='left')
```

**Usage**

Create a note at a paper coordinate, then pass it to Component.with_drawing(notes=...).

```python
from cbpf import DrawingNote

note = DrawingNote("All dimensions in mm", (20, 25))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| content | str | — | Required | Text to display on the sheet.  |
| at | XY | — | Required | Note position as paper XY coordinates in mm.  |
| cap_mm | float | — | 3.5 | Height of capital letters on paper in mm, from 0.5 to 100.  |
| align | str | — | left | Text alignment relative to at: left, centre or right.  |

**Returns:** DrawingNote. The DrawingNote value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-note/1.json)

### radial {#components-drawing-radial}

Specify a point on the circular edge in model XYZ coordinates. Choose a drawing view that sees the circle face-on. Set diameter=True to request a diameter, False for a radius, or omit it to use the SolidCraft choice.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

The returned definition identifies a measurement on the existing model, not a geometric change. Pass it to with_drawing(dimensions=...).


```python
DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

**Usage**

For a centered 10 mm bore in an 8 mm thick plate, pick a point on the top circular edge. The top view must see the edge face-on.

```python
from cbpf import DrawingDimension

bore = DrawingDimension.radial(
    "top", (3, 4, 4), diameter=True,
    line_through_mm=(115, 165),
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| edge | XYZ | — | Required | Model-space XYZ point on a circular edge seen face-on in the selected view.  |
| diameter | bool &#124; None | — | None | For a radial dimension: request diameter (True), radius (False), or use the SolidCraft default (None).  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-radial/1.json)

### DrawingRevision {#components-drawing-revision}

Record the revision identifier, description, designer, checker and date as text. Supply at least one nonempty field. Set hidden=True if the row should be retained but not displayed on the sheet.

Pass the returned DrawingRevision to with_drawing(revision=...). These values describe drawing revision information, not a change to the part geometry.


```python
DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)
```

**Usage**

Set revision A and hide the revision row on the sheet, as in the technical drawing example. Pass the value through Component.with_drawing(revision=...).

```python
from cbpf import DrawingRevision

revision = DrawingRevision(revision="A", hidden=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| revision | str &#124; None | — | None | Revision identifier, for example A.  |
| description | str &#124; None | — | None | Revision description.  |
| designer | str &#124; None | — | None | Designer name.  |
| checker | str &#124; None | — | None | Checker name.  |
| date | str &#124; None | — | None | Revision date text.  |
| hidden | bool | — | False | Hide this revision row on the sheet when True.  |

**Returns:** DrawingRevision. The DrawingRevision value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-revision/1.json)

### DrawingView {#components-drawing-view}

Define presentation settings for one standard view. Supply at as a paper XY position in millimeters, or leave it unset for automatic placement.

Scale is the paper-to-model ratio, such as 1:1 or 1:2. An omitted scale inherits the drawing setting. Use visual_style="shaded" for an explicitly shaded view; omit it to retain the inherited style. Tangent_edges can explicitly show or hide tangent edges, or inherit the drawing setting when omitted.

Pass the value through with_drawing(views=...) under the desired view name: front, top, right or iso.


```python
DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)
```

**Usage**

Set the front view at a paper coordinate and make the isometric view shaded. Pass the values through Component.with_drawing(views=...).

```python
from cbpf import DrawingView

views = {
    "front": DrawingView(at=(65, 110)),
    "iso": DrawingView(at=(220, 150), visual_style="shaded"),
}
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| at | XY &#124; None | — | None | View position as paper XY coordinates in mm; None leaves automatic placement.  |
| scale | str &#124; None | — | None | Paper-to-model scale, for example 1:1; None inherits the drawing setting.  |
| visual_style | str &#124; None | — | None | Use shaded for an explicit shaded view; None retains the inherited style.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for this view; None preserves inherited settings.  |

**Returns:** DrawingView. The DrawingView value.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.drawing-view/1.json)

### feature {#components-feature-component}

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.


```python
component.feature(name)
```

**Usage**

Configure a reusable child feature from the final component.

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

**Complete examples**

**Configured child definition**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.feature-component/1.json)

### feature {#components-feature-occurrence}

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.


```python
occurrence.feature(name)
```

**Usage**

Configure a reusable child feature from the final component.

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

**Complete examples**

**Configured child definition**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.feature-occurrence/1.json)

### feature {#components-feature-reference}

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.


```python
child_reference.feature(name)
```

**Usage**

Configure a reusable child feature from the final component.

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

**Complete examples**

**Configured child definition**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.feature-reference/1.json)

### Material {#components-material}

Create an immutable material value to assign to bodies or component definitions. The name must contain 1 to 128 characters after trimming spaces. Choose a design-specific name rather than the name of a built-in CAD material.

**Density.** Specify a finite positive value in grams per cubic centimeter, at most 1000. Density determines mass from material volume. For example, 2.7 g/cm³ represents 2700 kg/m³.

**Color.** An optional opaque RGB value such as "#A0A0A0" defines the default display color independently of density. A material value does not create geometry or an editable model parameter.


```python
Material(name, *, density_g_cm3, color=None)
```

**Usage**

Define a reusable physical material.

```python
from cbpf import Box, Component, Material

petg = Material("PETG", density_g_cm3=1.27, color="#30343B")
with Component("Bracket", material=petg):
    Box(10, 10, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Design-specific material name.  |
| density_g_cm3 | float | — | Required | Positive density in g/cm³; maximum 1000.  |
| color | str &#124; None | — | None | Optional opaque RGB default.  |

**Returns:** MaterialIR. A reusable immutable material value.

**Complete examples**

**Component material and appearance**

```python
from cbpf import Box, Component, Material, Parameter

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
WOOD = Material("Wood prototype", density_g_cm3=0.7, color="#B08040")
ALUMINUM = Material("Aluminum prototype", density_g_cm3=2.7, color="#AABBCC")
height_mm = Parameter("height_mm", 5)

with Component("Assembly") as model:
    with Component("Bracket") as bracket:
        Box(10, 10, height_mm, name="Default")
        Box(10, 10, 6, name="Metal").move(x=20).with_material(
            "Aluminum prototype", density_g_cm3=2.7, color="#AABBCC"
        )
        with Component("Child", material=WOOD):
            Box(10, 10, 8, name="Wood").move(x=30)
        Box(10, 10, 7, name="Colored").move(x=40).with_appearance("#FF8000")

    bracket.with_material(PETG).with_appearance("#202020")
    bracket.copy(name="Linked").at(x=100)

    with Component("Independent", material=ALUMINUM):
        Box(10, 10, 9, name="IndependentBody").move(x=200)

model.with_material(Material("Unused", density_g_cm3=1.0))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.material/1.json)

### move {#components-move-component}

Move the occurrence by the specified XYZ displacements in millimeters along its parent coordinate axes. Omitted displacements are zero. The orientation and shared component definition remain unchanged. The method returns the same occurrence with its updated placement.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
component.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement.  |
| y | Scalar | mm | 0 | Relative Y displacement.  |
| z | Scalar | mm | 0 | Relative Z displacement.  |

**Returns:** Component. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.move-component/1.json)

### move {#components-move-occurrence}

Move the occurrence by the specified XYZ displacements in millimeters along its parent coordinate axes. Omitted displacements are zero. The orientation and shared component definition remain unchanged. The method returns the same occurrence with its updated placement.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
occurrence.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement.  |
| y | Scalar | mm | 0 | Relative Y displacement.  |
| z | Scalar | mm | 0 | Relative Z displacement.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.move-occurrence/1.json)

### on {#components-on-component}

Position the receiver's bottom datum on the target datum. Optional X and Y offsets are measured in millimeters along the target's local tangent axes.

For a component with one body, the default child datum is its bottom reference. For a named assembly or a component with several bodies, supply the specific bottom datum using child; a nested member reference can be obtained with child().datum().

The target must belong to another root in the active owning context. This changes placement only, without creating a mechanical joint or joining material.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
component.on(target, *, x=0, y=0, child=None)
```

**Usage**

Select or position an exact component occurrence datum.

```python
part.on(base.datum(Anchor.TOP), x=8, y=4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| x | Scalar | — | 0 | Offset along target local X.  |
| y | Scalar | — | 0 | Offset along target local Y.  |
| child | OccurrenceDatum &#124; None | — | None | Explicit receiving bottom datum or default single-body bottom.  |

**Returns:** Component. The same occurrence with its updated placement.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.on-component/1.json)

### on {#components-on-occurrence}

Position the receiver's bottom datum on the target datum. Optional X and Y offsets are measured in millimeters along the target's local tangent axes.

For a component with one body, the default child datum is its bottom reference. For a named assembly or a component with several bodies, supply the specific bottom datum using child; a nested member reference can be obtained with child().datum().

The target must belong to another root in the active owning context. This changes placement only, without creating a mechanical joint or joining material.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
occurrence.on(target, *, x=0, y=0, child=None)
```

**Usage**

Select or position an exact component occurrence datum.

```python
linked.on(base.datum(Anchor.TOP), x=8, y=4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| x | Scalar | — | 0 | Offset along target local X.  |
| y | Scalar | — | 0 | Offset along target local Y.  |
| child | OccurrenceDatum &#124; None | — | None | Explicit receiving bottom datum or default single-body bottom.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Complete examples**

**Nested assembly placement**

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.on-occurrence/1.json)

### rotate {#components-rotate-component}

Rotate the occurrence about its own origin, using the axes of its parent coordinate system. Angles are in degrees. For multiple angles in one call, apply rotations about X, Y and Z in that order.

Use either rotate(Axis.Z, 90) for a principal-axis rotation or rotate(z=90) for the corresponding keyword form. Do not mix the two forms.

The origin position and the shared component definition remain unchanged. Unlike Shape.rotate, this changes occurrence placement rather than body geometry.


```python
component.rotate(axis, angle)
component.rotate(*, x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) &#124; None | — | None | Principal parent axis for the axis-angle form.  |
| angle | float &#124; None | degrees | None | Required with axis.  |
| x | float &#124; None | degrees | None | Rotation about parent X; omitted means zero.  |
| y | float &#124; None | degrees | None | Rotation about parent Y; omitted means zero.  |
| z | float &#124; None | degrees | None | Rotation about parent Z; omitted means zero.  |

**Returns:** Component. The same occurrence with its updated orientation.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.rotate-component/1.json)

### rotate {#components-rotate-occurrence}

Rotate the occurrence about its own origin, using the axes of its parent coordinate system. Angles are in degrees. For multiple angles in one call, apply rotations about X, Y and Z in that order.

Use either rotate(Axis.Z, 90) for a principal-axis rotation or rotate(z=90) for the corresponding keyword form. Do not mix the two forms.

The origin position and the shared component definition remain unchanged. Unlike Shape.rotate, this changes occurrence placement rather than body geometry.


```python
occurrence.rotate(axis, angle)
occurrence.rotate(*, x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) &#124; None | — | None | Principal parent axis for the axis-angle form.  |
| angle | float &#124; None | degrees | None | Required with axis.  |
| x | float &#124; None | degrees | None | Rotation about parent X; omitted means zero.  |
| y | float &#124; None | degrees | None | Rotation about parent Y; omitted means zero.  |
| z | float &#124; None | degrees | None | Rotation about parent Z; omitted means zero.  |

**Returns:** Occurrence. The same occurrence with its updated orientation.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.rotate-occurrence/1.json)

### set {#components-set}

Specify new values for existing named parameters as keyword arguments. The changes are applied as one batch to the completed model after its geometry has been constructed.

Numeric values use the declared parameter units. Expressions retain their relationships to other parameters. The original construction values remain intact. This method returns the same completed model and does not rerun Python.


```python
component.set(**changes)
```

**Usage**

Construct at 250 mm and then change the existing input parameter.

```python
from cbpf import Box, Component

length_mm = 250
with Component("Rail") as model:
    Box(length_mm, 27, 4)
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Named numeric or symbolic parameter values.  |

**Returns:** Component. The same completed model.

**Complete examples**

**Post-construction length**

```python
from cbpf import Box, Component

length_mm = 250
width_mm = 27
with Component("Rail") as model:
    Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/model_set_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/model_set_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/model_set_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.set/1.json)

### show_assembled {#components-show-assembled}

Select the original physical assembly placement for display. Previously defined exploded views are retained and can be selected again by name.

This changes presentation only; the geometry, occurrence placements and mechanical joints are not changed.


```python
assembly.show_assembled()
```

**Usage**

On an assembly with named exploded views, select the assembled presentation without deleting those views.

```python
model = assembly.show_assembled()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Assembly. The same final assembly.

**Complete examples**

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.show-assembled/1.json)

### show_exploded {#components-show-exploded}

Select a previously declared exploded view by its exact name. The final model is displayed with that view's presentation displacements.

The original physical assembly placements are unchanged. Use show_assembled() to return to the assembled presentation without removing the view definitions.


```python
assembly.show_exploded(name)
```

**Usage**

After declaring the named Manual view on the final assembly, select it as the displayed model. Physical placements stay unchanged.

```python
model = assembly.show_exploded("Manual")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Previously declared exploded view name.  |

**Returns:** Assembly. The same final assembly.

**Complete examples**

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.show-exploded/1.json)

### with_appearance {#components-with-appearance}

Set an opaque hexadecimal RGB display color, such as "#336699", on a completed component before exposing its definition.

A body's explicit appearance takes precedence over this default. The operation changes display color only; density, mass and geometry remain unchanged. The method returns the same component.


```python
component.with_appearance(color)
```

**Usage**

Give a completed component a default display color.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_appearance("#FF8000")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque hex RGB display color.  |

**Returns:** Component. The same completed component.

**Complete examples**

**Component material and appearance**

```python
from cbpf import Box, Component, Material, Parameter

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
WOOD = Material("Wood prototype", density_g_cm3=0.7, color="#B08040")
ALUMINUM = Material("Aluminum prototype", density_g_cm3=2.7, color="#AABBCC")
height_mm = Parameter("height_mm", 5)

with Component("Assembly") as model:
    with Component("Bracket") as bracket:
        Box(10, 10, height_mm, name="Default")
        Box(10, 10, 6, name="Metal").move(x=20).with_material(
            "Aluminum prototype", density_g_cm3=2.7, color="#AABBCC"
        )
        with Component("Child", material=WOOD):
            Box(10, 10, 8, name="Wood").move(x=30)
        Box(10, 10, 7, name="Colored").move(x=40).with_appearance("#FF8000")

    bracket.with_material(PETG).with_appearance("#202020")
    bracket.copy(name="Linked").at(x=100)

    with Component("Independent", material=ALUMINUM):
        Box(10, 10, 9, name="IndependentBody").move(x=200)

model.with_material(Material("Unused", density_g_cm3=1.0))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.with-appearance/1.json)

### with_drawing {#components-with-drawing}

Declare a drawing of the completed model. For a standalone component, omit target to draw that component. For an unnamed assembly selection, supply the exact final member to draw.

**Sheet and views.** Specify the sheet template, sheet name and default paper-to-model scale. The default template is iso-a4-part. Automatic view placement uses gap_mm in paper millimeters, from 0 to 1000. Use views to provide settings for front, top, right or iso views. Tangent_edges controls display of tangent edges unless overridden by a view.

**Drawing information.** Supply supported properties such as project, part_number, revision, author, organization, description and license. Use title_block to provide text for named title block cells; select built-in or compact style, or retain the template style. Optional revision, notes and dimensions describe annotations and model measurements.

**Creation and export.** This method records the drawing definition; it does not immediately create a sheet or change the reusable component geometry. Build the model first, then explicitly create its drawings using Forge.create_drawings(model). The drawing name identifies the drawing and determines its artifact filename.


```python
component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)
```

**Usage**

Build the part first, then declare its sheet and views. This records drawing intent; actual sheet creation and export are separate Forge operations.

```python
from cbpf import Box, Component, DrawingView

with Component("SamplePlate") as model:
    Box(80, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate", scale="1:1",
    views={"front": DrawingView(at=(65, 110))},
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence &#124; None | — | None | Exact final root occurrence; omit for a standalone component.  |
| name | str &#124; None | — | None | Drawing name, used to identify the drawing and derive its artifact filename.  |
| template | str | — | iso-a4-part | SolidCraft drawing sheet template identifier.  |
| sheet_name | str | — | Sheet 1 | Name of the drawing sheet.  |
| scale | str &#124; None | — | None | Default paper-to-model scale, for example 1:1.  |
| gap_mm | float | — | 20 | Gap for automatic view placement, in paper mm (0 to 1000).  |
| views | dict&#91;str, DrawingView&#93; &#124; None | — | None | Standard view names mapped to DrawingView settings.  |
| properties | dict&#91;str, str&#93; &#124; None | — | None | Drawing properties, such as project, part_number, revision or author.  |
| title_block | dict&#91;str, str &#124; None&#93; &#124; None | — | None | Title block cells mapped to text or None.  |
| title_block_style | str &#124; None | — | None | Title block style: built-in, compact or None for the template setting.  |
| revision | DrawingRevision &#124; None | — | None | Optional DrawingRevision value.  |
| notes | Iterable&#91;DrawingNote&#93; &#124; None | — | None | DrawingNote values to place on the sheet.  |
| dimensions | Iterable&#91;DrawingDimension&#93; &#124; None | — | None | DrawingDimension values identifying measurements on the model.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for the drawing; None preserves the template setting.  |

**Returns:** Component. The same component or assembly with its drawing declaration.

**Complete examples**

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.with-drawing/1.json)

### with_exploded_view {#components-with-exploded-view}

Define a view that separates the displayed positions of assembly members without changing their physical placement. Complete the assembly, including copies, before defining its views. Select the assembly carrying the views as the final model. The assembly must contain at least two occurrences.

**Automatic spacing.** Supply a positive scale not exceeding 100, or omit it to use the SolidCraft default.

**Explicit displacements.** Instead of scale, supply a nonempty moves iterable of exact occurrence references paired with XYZ displacements in millimeters. The displacements are measured in world coordinates relative to the physical positions; they are not absolute replacement positions. Each displacement must be finite and nonzero with magnitude less than 10,000,000 mm. Each occurrence may be displaced once per view, with at most 10,000 moves.

Use exact member references or unambiguous ChildReference paths. A shared nested target that identifies more than one physical occurrence is rejected. Do not move the named document root itself. Each view name must be unique.

Use show_exploded(name) to select a defined view or show_assembled() to display the assembled positions.


```python
assembly.with_exploded_view(name, *, scale=None, moves=None)
```

**Usage**

After composing the final assembly, define an automatically spaced view. The complete example below also shows exact per-occurrence moves.

```python
assembly.with_exploded_view("Automatic", scale=1.5)
```

Alternatively, use explicit world XYZ displacements for two exact occurrences from that assembly.

```python
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Unique view name.  |
| scale | float &#124; None | — | None | Positive automatic scale at most 100; omit for the SolidCraft default.  |
| moves | Iterable&#91;tuple&#91;Component &#124; Occurrence &#124; ChildReference, tuple&#91;float, float, float&#93;&#93;&#93; &#124; None | — | None | Occurrence references and fixed nonzero world-coordinate XYZ displacements in mm; use instead of scale.  |

**Returns:** Assembly. The same final assembly.

**Complete examples**

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.with-exploded-view/1.json)

### with_material {#components-with-material}

Assign a Material value after the component has been built and before copying, placing or otherwise exposing the definition.

The material applies to directly owned final bodies. An explicit material on a body takes precedence. Independently owned nested components retain their own materials.

This changes the completed component and returns it without rebuilding geometry.


```python
component.with_material(material)
```

**Usage**

Set the material of a completed component.

```python
from cbpf import Box, Component, Material

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_material(Material("PETG", density_g_cm3=1.27))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| material | MaterialIR | — | Required | Immutable Material value.  |

**Returns:** Component. The same completed component.

**Complete examples**

**Component material and appearance**

```python
from cbpf import Box, Component, Material, Parameter

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
WOOD = Material("Wood prototype", density_g_cm3=0.7, color="#B08040")
ALUMINUM = Material("Aluminum prototype", density_g_cm3=2.7, color="#AABBCC")
height_mm = Parameter("height_mm", 5)

with Component("Assembly") as model:
    with Component("Bracket") as bracket:
        Box(10, 10, height_mm, name="Default")
        Box(10, 10, 6, name="Metal").move(x=20).with_material(
            "Aluminum prototype", density_g_cm3=2.7, color="#AABBCC"
        )
        with Component("Child", material=WOOD):
            Box(10, 10, 8, name="Wood").move(x=30)
        Box(10, 10, 7, name="Colored").move(x=40).with_appearance("#FF8000")

    bracket.with_material(PETG).with_appearance("#202020")
    bracket.copy(name="Linked").at(x=100)

    with Component("Independent", material=ALUMINUM):
        Box(10, 10, 9, name="IndependentBody").move(x=200)

model.with_material(Material("Unused", density_g_cm3=1.0))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/components.with-material/1.json)

## Features

### Boss {#features-boss}

Create a cylindrical support with a positive outside diameter and height in millimeters. Supply hole_d to form a blind screw bore. Its diameter must be positive and smaller than d. The optional direction specifies the boss axis as a nonzero XYZ vector.

**Placement.** The result is a feature definition, not an independent solid. Place it with at(x, y, z) on the receiving surface and apply it to that body with +. For a boss on the inner bottom face of a shell, use on() with the actual face reference. The placement coordinates must be fixed numbers; dimensions may depend on parameters.


```python
Boss(*, d, h, hole_d=None, direction=None)
```

**Usage**

Create a cylindrical screw boss on an existing body.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Positive outside boss diameter in mm.  |
| h | Scalar | — | Required | Positive boss height in mm.  |
| hole_d | Scalar &#124; None | — | None | Optional positive blind-bore diameter in mm; smaller than d.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a cylindrical screw boss on an existing body.**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.boss/1.json)

### chamfer {#features-chamfer}

Remove material along selected edges to create a bevel. Distance is a positive setback measured in millimeters on the adjacent faces. Supply distance2 for a second, unequal setback. The flip argument requests the opposite ordering of the two setbacks, but flip=True is not supported by the qualified SolidCraft implementation.

**Edge selection.** Use Edges to select groups of edges by direction, face boundary or original profile names. Two cardinal directions can identify a shared edge. A list of XYZ points in the owning component's coordinates selects fixed locations. Curved edges qualify as horizontal only when their actual geometry confirms that they lie in a horizontal plane.

By default, only the selected edges are modified. Set tangent_chain=True to include their tangent continuations. The optional name labels the operation for later edge selection; it does not rename the body.


```python
shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)
```

**Usage**

Bevel all vertical edges.

```python
from cbpf import Box, Edges
model = Box(80, 50, 15).chamfer(1, edges=Edges.VERTICAL)
```

Specify asymmetric setbacks for one cardinal edge.

```python
from cbpf import Box, FRONT, LEFT
model = Box(80, 50, 15).chamfer(2, distance2=4, edges=FRONT + LEFT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive setback in mm.  |
| distance2 | Scalar &#124; None | — | None | Optional second positive setback in mm.  |
| flip | bool | — | False | Request reversed setback order; unsupported in the qualified SolidCraft implementation.  |
| edges | [Edges](geometry/#geometry-edges) &#124; [Anchor](geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include tangent continuations of the selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape. One beveled body.

**Complete examples**

**Vertical edges**

```python
from cbpf import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

**Asymmetric chamfer**

```python
from cbpf import FRONT, LEFT, Box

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.chamfer/2.json)

### contour_flange {#features-contour-flange}

Complete an open sketch chain and leave the Sketch context before applying this operation. The chain defines the contour of the sheet, and distance is the positive sweep length in millimeters.

**Sheet rule.** Specify positive material thickness and inside bend radius, together with a K-factor strictly between zero and one. The K-factor defines the neutral-axis distance from the inside surface as a fraction of sheet thickness. Supply a rule name.

**Orientation.** Flip places the material on the other side of the chain; reverse changes the sweep direction.

The completed chain is used to create one standalone sheet body with its sheet rule. It is not converted into an ordinary solid extrusion.


```python
contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)
```

**Usage**

Create an open contour flange.

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | mm | Required | Positive sweep distance.  |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |
| flip | bool | — | False | Put sheet material on the other side of the chain.  |
| reverse | bool | — | False | Reverse the sweep direction.  |

**Returns:** Shape. The formed sheet body.

**Complete examples**

**Contour flange**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.contour-flange/1.json)

### extrude {#features-extrude}

Create a solid directly from an independent planar profile.

**Distance and direction.** Measure the extrusion along the positive normal of the XY plane. The distance is in millimeters and must be finite and nonzero. A positive value extends along +Z; a negative value extends along -Z. If you specify dir, the distance must be positive.

For example, extrude(10) extends from Z=0 to Z=10, extrude(-10) from Z=-10 to Z=0, and extrude(10, dir=Direction.BOTH) from Z=-5 to Z=5. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) extends from Z=-2 to Z=8. Do not combine a tuple with dir. The scalar distance may contain parameter expressions; tuple bounds must be fixed numbers.

**Plane and profile selection.** Independent profiles use Plane.XY. Use Sketch.extrude for a sketch on another plane or when selecting particular closed regions by points inside them.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

**Taper.** A nonzero or symbolic taper_deg is supported for one finite, one-sided rectangle or circle. Positive angles expand the extrusion; negative angles contract it. Zero produces a straight extrusion. Taper currently excludes through-all, symmetric or interval extents, explicit region selection and patterned taper. A parameter-driven signed distance must initially be positive when taper is used.


```python
profile.extrude(distance, *, dir=None, name=None, taper_deg=0)
```

**Usage**

Extrude a 60 × 40 mm rectangle by 40 mm.

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

**Complete examples**

**Extrusion in the positive direction**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**Extrusion in the negative direction**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

**Symmetric extrusion about the sketch plane**

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

**Extrusion between two signed extent bounds**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

**Remove material with an extruded profile**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

**Join an extruded profile to a body**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

**Retain the overlapping volume of two solids**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

**Editable path width and corner radius**

```python
from cbpf import Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude/8.json)

### extrude {#features-extrude-sketch}

Extrude a completed sketch along its plane normal. Use the resulting solid on its own, add it to another body with +, or subtract it with -. A through-all extrusion is a cutting tool, not a standalone solid.

**Distance and direction.** Measure the extrusion along the positive normal of the sketch plane. The distance is in millimeters and must be finite and nonzero. A positive value follows the normal; a negative value reverses it. If you specify dir, the distance must be positive.

Measured along the sketch normal, extrude(10) spans 0 to 10 mm, extrude(-10) spans -10 to 0 mm, and extrude(10, dir=Direction.BOTH) spans -5 to 5 mm. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) spans -2 to 8 mm along the normal. Do not combine a tuple with dir. The scalar distance may contain parameter expressions; tuple bounds must be fixed numbers.

**Profile selection.** Use local XY points to select the closed material regions to extrude. Each point identifies a region, not a radius or selection area. Nested boundaries form distinct regions.

For a centered 60 x 40 mm rectangle containing a centered circle of diameter 8 mm, select (-20, 0) for the plate with a hole, (0, 0) for the circular disk, or both points for the entire rectangle.

To extrude only selected members of a sketch pattern, pass a selection from that pattern. The selection refers to positions in the original grid. It does not suppress or remove curves from the sketch.

**Through-all cuts.** Define the sketch on an actual Face or a supported cardinal body reference such as plate.top, not the origin or center reference. Set through_all=True and subtract the resulting tool from that same support body. This creates a through cut, not an independent infinite solid. To repeat the cut with a body pattern, retain the extrusion in a variable and pass that exact variable as the pattern source after subtraction. Omit distance, dir and name when using through_all=True.

**Sketch plane and attached geometry.** An explicit Sketch retains its defined plane. A sketch defined on a Face remains attached to that face. A sketch on a supported top, bottom, front, back, left or right datum retains the coordinate system of that datum. SolidCraft uses the corresponding face or a construction plane linked to the source geometry, where supported.

A finite extrusion used to add or remove material from a body can refer to a supported datum of an earlier extrusion. Its position and orientation follow that datum, while the Boolean operation acts on the current body. This is separate from through-all cutting.

See the Sketch definition for supported side datums on simple profiles, fixed rotations and datums on joined bodies. Forge does not derive arbitrary contour-side datums or general extreme points of a cut or intersection from the initial SolidCraft geometry.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

A finite cut may use several separate closed regions in a sketch on a standard plane that is not attached to another body. The cutting tool must be unnamed, must not be moved or copied, and the sketch must not contain patterns. This does not establish support for standalone extrusion into multiple bodies, named or copied tools with multiple regions, or cuts that split the target body.

**Taper.** A nonzero or symbolic taper_deg is supported for one finite, one-sided rectangle or circle. Positive angles expand the extrusion; negative angles contract it. Zero produces a straight extrusion. Taper currently excludes through-all, symmetric or interval extents, explicit region selection and patterned taper. A parameter-driven signed distance must initially be positive when taper is used.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)
```

**Usage**

Extrude an annular sketch into a 40 mm long tube.

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

Plate with a hole

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

Only the circular disk

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

Entire rectangle without a hole

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Cut through the entire support body. Use only in subtraction; omit distance, dir and name.  |
| dir | [Direction](geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Points in the sketch XY plane identifying closed regions, or a selection from a pattern in the same sketch.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A solid Shape or a cutting tool to subtract from the support body.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Tube extruded from two concentric circles**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**Extrusion from the XZ sketch plane**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
```

**Editable plate with movable hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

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
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

**Only the circular disk**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

**Entire rectangle without a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.extrude-sketch/7.json)

### feature {#features-feature}

Use feature as a context manager to assign a name to exactly one supported operation, such as a Box, cut or revolve join. It returns a Feature reference, not a separate body. Contexts cannot be nested or reused.

**Configurations.** Use the completed Feature as a configuration column. A named Box may be used when it is the component's sole direct body. A completed component also exposes its named features through feature(name).

**Initial state.** Set suppressed=True for a cut that should initially be inactive. Its operation remains in the model so it can be restored. Initial suppression is available only for cuts.

For feature patterns, prefer passing the original applied hole or cutter directly rather than introducing a name solely for repetition.


```python
feature(name, *, suppressed=False)
```

**Usage**

Give one applied cut a stable authored history label.

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |
| suppressed | bool | — | False | Initial suppression state for cuts.  |

**Returns:** Feature. A reference to the named modeling operation.

**Complete examples**

**Legacy named cut pattern**

```python
from cbpf import Axis, Box, Cylinder, feature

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.feature/1.json)

### fillet {#features-fillet}

Replace sharp edges with rounded surfaces of the specified positive radius in millimeters.

**Edge selection.** Use Edges to select groups of edges by direction, face boundary or original profile names. Two cardinal directions can identify a shared edge. A list of XYZ points in the owning component's coordinates selects fixed locations. Curved edges qualify as horizontal only when their actual geometry confirms that they lie in a horizontal plane.

By default, only the selected edges are modified. Set tangent_chain=True to include their tangent continuations. The optional name labels the operation for later edge selection; it does not rename the body.


```python
shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)
```

**Usage**

Round the four vertical edges of a rectangular block.

```python
from cbpf import Box, Edges
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
```

Round the upper circular rim of a drilled plate.

```python
from cbpf import Box, Cylinder
plate = Box(80, 50, 15) - Cylinder(d=12, h=30)
model = plate.fillet(2, edges=[(6, 0, 7.5)])
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar | — | Required | Positive radius in mm.  |
| edges | [Edges](geometry/#geometry-edges) &#124; [Anchor](geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic edge selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include tangent continuations of the selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape. One rounded body.

**Complete examples**

**Vertical edges**

```python
from cbpf import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

**Top face edges**

```python
from cbpf import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

**Hole rim**

```python
from cbpf import Box, Cylinder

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.fillet/3.json)

### flange {#features-flange}

Select straight boundaries on the current sheet, then specify the positive flange height in millimeters and the bend angle. The supported SolidCraft bend angle is greater than zero and less than 180 degrees. Flip reverses the bend direction.

**Edge selection.** Use a fixed XYZ point, a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or Edges.from_anchor to combine pairs. Each selection must identify exactly one straight boundary. Edges.from_profile can select a surviving named straight segment of the original sketch, with sides="top" or sides="bottom" relative to the sketch normal. Do not select both surfaces of the same rim in one operation.

**Height and position.** Choose outer, inner or tangent for the height reference. Position controls the placement relative to the original boundary; the accepted values are inside, outside, middle, material_outside and tangent. Omitted options retain the SolidCraft defaults. Ambiguous or unsupported edge selections are rejected.


```python
shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)
```

**Usage**

Add an edge flange with fixed XYZ picks.

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

Select the same edge by its adjacent cardinal faces.

```python
from cbpf import Anchor, Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Anchor.TOP + Anchor.RIGHT, height=height_mm)
```

Select the original named right rim on the top skin.

```python
from cbpf import Edges, Polygon2D, Sketch

with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Edges.from_profile("right", sides="top"), height=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](geometry/#geometry-anchor) &#124; [Edges](geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| height | Scalar | mm | Required | Positive flange height.  |
| angle | Scalar | deg | 90 | Bend angle.  |
| height_from | str &#124; None | — | None | Outer, inner or tangent.  |
| position | str &#124; None | — | None | Inside, outside, middle, material_outside or tangent.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its added edge flanges.

**Complete examples**

**Edge flange**

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.flange/1.json)

### fold {#features-fold}

Supply a completed standalone Sketch.line or two distinct fixed XY or XYZ points to define the fold line. The sheet retains its original sheet rule and operation history. Angle is a signed, nonzero bend angle in degrees with magnitude less than 180; it may depend on parameters.

**Fixed side.** Supply a fixed XY or XYZ point on the side that should remain in place. Position selects the bend-zone reference: centerline, start, end or mould. Flip reverses the bend direction.

**Supported history.** Each sheet retains its own sequence of cuts and forming operations, including supported direct flat cuts with independent linear sketch patterns or a rectangular feature pattern. General Boolean combinations of sheet bodies are not supported.


```python
shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)
```

**Usage**

Fold a rectangular sheet.

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| line | OpenSketchChain &#124; tuple&#91;FixedPoint, FixedPoint&#93; &#124; list&#91;FixedPoint&#93; | — | Required | Exact sketch line or two fixed points.  |
| angle | Scalar | deg | 90 | Nonzero signed bend angle below 180 degrees.  |
| fixed | FixedPoint &#124; None | — | None | Fixed-side XY or XYZ point.  |
| position | str | — | centerline | Centerline, start, end or mould.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its added bend.

**Complete examples**

**Sheet-metal fold**

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.fold/1.json)

### hem {#features-hem}

Create a hem of positive length in millimeters on the selected straight sheet boundaries. The gap, when supplied, is positive and equals twice the inner bend radius. If omitted, the sheet rule supplies the default. Flip reverses the hem direction.

**Edge selection.** Use fixed XYZ picks, a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or Edges.from_profile with an explicit top or bottom surface of a surviving straight original sketch segment. Each selection must resolve to one supported edge of the current sheet. Missing or ambiguous edges are rejected.


```python
shape.hem(*, edges, length, gap=None, flip=False)
```

**Usage**

Hem a sheet using fixed XYZ edge picks.

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

Select the same hem edge semantically.

```python
from cbpf import Anchor, Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=Anchor.TOP + Anchor.RIGHT, length=length_mm, gap=4)
```

Select the original named right rim on the top skin.

```python
from cbpf import Edges, Polygon2D, Sketch

with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=Edges.from_profile("right", sides="top"), length=8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](geometry/#geometry-anchor) &#124; [Edges](geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| length | Scalar | mm | Required | Positive hem length.  |
| gap | Scalar &#124; None | mm | None | Optional positive gap.  |
| flip | bool | — | False | Reverse hem direction.  |

**Returns:** Shape. The sheet with its added hems.

**Complete examples**

**Hem**

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.hem/1.json)

### Lip {#features-lip}

Add a band to an actual shell opening rim. Width and height are positive dimensions in millimeters and may depend on parameters.

Place the feature with at(x, y, z) at a fixed point on the receiving rim. Apply it to that body with +. This is a feature of the receiving shell, not a separate solid to position or combine independently.


```python
Lip(*, width, height)
```

**Usage**

Create a lip along the opening rim of a shell.

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | Positive feature width in mm.  |
| height | Scalar | — | Required | Positive feature height in mm.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a lip along the opening rim of a shell.**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.lip/1.json)

### Loft {#features-loft}

Create a solid connecting two closed cross-sections. Pass exactly two distinct completed standalone sketches, in section order, belonging to the same owning context.

The sketches must lie on parallel principal planes with different signed normal offsets. Each must define one closed region. Parameter-dependent section offsets remain editable.

Use an optional name for a standalone body. An unnamed loft without additional transformations can also be added to or subtracted from the receiving body using + or -. Guide rails, open sections and approximations using sampled extrusions are not supported by this operation.


```python
Loft(sections, *, name=None)
```

**Usage**

Create a circular frustum.

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sections | list&#91;Sketch&#93; | — | Required | Exactly two ordered completed standalone sketches.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The solid between the sections.

**Complete examples**

**Circular frustum**

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.loft/1.json)

### path_flange {#features-path-flange}

Select a source sheet edge with a fixed XYZ point. Supply a completed open sketch chain belonging to the same owning context. SolidCraft supports one to 64 connected straight segments in this chain; circular arcs are not supported.

The optional radius is a positive inside bend radius in millimeters. If omitted, the sheet rule supplies the bend radius. The path is consumed by the operation, which adds the flange to the existing sheet.


```python
shape.path_flange(*, edge, path, radius=None)
```

**Usage**

Add a path flange to a sheet.

```python
from cbpf import Plane, Rectangle2D, Sketch

radius_mm = 3

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Path", plane=Plane.XZ) as sketch:
    path = sketch.chain(start=(40, 2)).line_to((40, 14)).finish()
model = sheet.path_flange(edge=(40, 0, 2), path=path, radius=radius_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edge | XYZ | — | Required | Fixed XYZ edge pick.  |
| path | OpenSketchChain | — | Required | Completed owned line-only chain.  |
| radius | Scalar &#124; None | mm | None | Optional positive bend radius.  |

**Returns:** Shape. The sheet with its added path flange.

**Complete examples**

**Path flange**

```python
from cbpf import Plane, Rectangle2D, Sketch

radius_mm = 3

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Path", plane=Plane.XZ) as sketch:
    path = sketch.chain(start=(40, 2)).line_to((40, 14)).finish()
model = sheet.path_flange(edge=(40, 0, 2), path=path, radius=radius_mm)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.path-flange/1.json)

### perforate {#features-perforate}

Define round perforations by their positive diameter and center-to-center pitch in millimeters. The pitch must exceed the diameter. Choose staggered or square spacing and optionally specify a positive edge clearance.

**Manufacturing output.** The operation affects the flat pattern, DXF and reported net material volume. It does not create physical holes in the 3D boundary representation of the sheet. Use supported cutting operations when actual 3D openings are required.


```python
shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')
```

**Usage**

Specify a sheet perforation pattern.

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| diameter | Scalar | mm | Required | Positive perforation diameter.  |
| pitch | Scalar | mm | Required | Positive center spacing.  |
| margin | Scalar &#124; None | mm | None | Optional positive edge clearance.  |
| pattern | str | — | staggered | Staggered or square pattern.  |

**Returns:** Shape. The sheet with its manufacturing perforation pattern.

**Complete examples**

**Perforate**

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.perforate/1.json)

### at {#features-plastic-at}

Specify a fixed XYZ point in millimeters in the owning component's coordinate system. The point must lie on the actual receiving surface. The returned feature is ready to apply with + to the receiving body; it is not an independent solid.

Feature dimensions may depend on parameters even though the position is fixed. For a screw boss that follows the inner bottom of a shell, use on() instead.


```python
plasticfeature.at(x, y, z)
```

**Usage**

Add a boss.

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | — | Required | Fixed X coordinate in the owning component in mm.  |
| y | float | — | Required | Fixed Y coordinate in the owning component in mm.  |
| z | float | — | Required | Fixed Z coordinate in the owning component in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply to its receiving body with +.

**Complete examples**

**Add a boss.**

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.plastic-at/1.json)

### on {#features-plastic-on}

Use the actual Faces.INNER_BOTTOM reference of the receiving shell. The fixed X and Y coordinates in millimeters are measured in the owning component's XY coordinate system, not relative to the center of the face.

SolidCraft determines the height of the inner floor and checks that the point belongs to the selected face. The boss follows the floor when the saved shell wall thickness is edited.

Apply the placed boss with + to the same shell from which the face was obtained. Only Boss with its default or positive Z direction is supported here. Other faces, feature types and parameter-dependent placement coordinates are not supported.


```python
plasticfeature.on(target, *, x=0, y=0)
```

**Usage**

Place a screw boss on an enclosure floor.

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face | — | Required | Actual inner-bottom face of the receiving shell.  |
| x | float | — | 0 | Fixed X coordinate in the owning component in mm.  |
| y | float | — | 0 | Fixed Y coordinate in the owning component in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply to its receiving body with +.

**Complete examples**

**Face-relative boss**

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.plastic-on/1.json)

### Rest {#features-rest}

Create a support pad with positive width and height in millimeters. Supply length for an elongated pad. The optional along and direction arguments are nonzero XYZ vectors specifying orientation along the support and its growth direction.

Place the feature with at(x, y, z) at a fixed point on the receiving surface. Apply it to that body with +. Dimensions may depend on parameters; the placement point must be fixed.


```python
Rest(*, width, height, length=None, along=None, direction=None)
```

**Usage**

Create a round or elongated support pad on an existing body.

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | Positive feature width in mm.  |
| height | Scalar | — | Required | Positive feature height in mm.  |
| length | Scalar &#124; None | — | None | Optional positive length in mm for an elongated pad.  |
| along | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining the longitudinal direction.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a round or elongated support pad on an existing body.**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.rest/1.json)

### revolve {#features-revolve}

Rotate the region of a completed standalone sketch around an axis lying in its plane. The sketch must contain one closed profile. For a shifted sketch plane, specify an AxisLine whose normal coordinate matches the sketch offset, including any parameter relationship.

**Sweep.** Angle is the total positive rotation in degrees, up to 360. With sym=True, half the requested angle is swept in each direction.

An unnamed and untransformed revolve can be applied directly to a body with + to add material or - to remove it. The original applied revolve can subsequently be selected as a feature pattern source within the supported histories.


```python
sketch.revolve(*, axis, angle=360, sym=False, name=None)
```

**Usage**

Turn a cylinder around X.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=Axis.X, name="Turned")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) &#124; [AxisLine](geometry/#geometry-axisline) | — | Required | Coplanar owner-local axis.  |
| angle | Scalar | deg | 360 | Positive total sweep.  |
| sym | bool | — | False | Sweep equally to both sides.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The revolved solid.

**Complete examples**

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.revolve/1.json)

### circular_pattern {#features-shape-circular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and angle.** Count includes the original and must evaluate to an integer from 2 to 500. Angle is a nonzero signed angular extent with magnitude at most 360 degrees. The axis passes through the origin of the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)
```

**Usage**

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**circular pattern**

```python
from cbpf import Axis, Box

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shape-circular-pattern/1.json)

### linear_pattern {#features-shape-linear-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and pitch.** Count includes the original and must evaluate to an integer from 1 to 500. A count of one retains an editable pattern with no additional copies. Spacing is a positive center-to-center pitch in millimeters. Direction is relative to the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat a previously applied cutter directly.

```python
from cbpf import Box, Cylinder

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
plate = plate - cutter
plate = plate.linear_pattern(cutter, count=4, spacing=30)
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Positive center-to-center pitch in mm.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) | — | Axis.X | Direction in the owning component.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**linear pattern**

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

**Legacy explicitly named cut pattern**

```python
from cbpf import Axis, Box, Cylinder, feature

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shape-linear-pattern/2.json)

### path_pattern {#features-shape-path-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Path.** Supply a completed sketch on a principal plane containing exactly one closed Polygon2D or Path2D contour without corner rounding, explicit origin, rotation or sketch patterns. Its curves are followed in definition order. All copies retain the original orientation.

**Count and pitch.** Count includes the original and must evaluate to an integer from 2 to 500. Spacing is a positive distance in millimeters measured along the path.

**Limitations.** Open paths and other orientation modes are not supported. Repetition of cuts is restricted to the documented hole and Boolean histories; arbitrary modifiers and multiple selected operations have not been verified. Fillet and chamfer can be selected in the Python definition but cannot be repeated in SolidCraft. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.path_pattern(source=None, *, path, count, spacing, feature=None)
```

**Usage**

Repeat a body along a closed path.

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
seed = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. The repeated bodies or features.

**Complete examples**

**Closed contour pattern**

```python
from cbpf import Box, Polygon2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shape-path-pattern/1.json)

### rectangular_pattern {#features-shape-rectangular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source. An eligible applied additive tool may also be selected.

**Grid.** Count is a pair of positive integers for the two named axes of plane, with at most 500 total instances including the original. A count of one on an axis introduces no additional copies along that axis. Use one positive pitch in millimeters for both axes or supply a pair of pitches.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can be set independently for the two axes.

**Supported additive features.** The immediate direct join of a cylinder or a sketch extrusion attached to an actual face can be repeated without creating temporary tool bodies. Other intervening operations are not covered by this support.

**Supported cutting features.** In addition to holes and direct cuts, an unnamed union of relatively moved Cylinder and Cone cutters can be applied as ordered cuts and repeated together, retaining parameter-dependent placement, dimensions, counts and pitches. Other compound tools have not been verified. A direct cut of multiple profiles in one sketch can be repeated on the original flat sheet before folding; use separate closed regions in that sketch for disjoint openings.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat an applied hole directly without a feature context.

```python
from cbpf import Box, Hole

plate = Box(100, 60, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
```

Repeat a reusable composed tapered blind cutter.

```python
from cbpf import Anchor, Axis, Box, Cone, Cylinder, Plane

plate = Box(100, 10, 40)
hole = Cylinder(d=3, h=1.5, axis=Axis.Y, anchor=Anchor.FRONT) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=1.5)
bore = hole.move(x=-30, y=-5, z=-10)
plate = plate - bore
plate = plate.rectangular_pattern(
    bore, count=(3, 2), spacing=20, plane=Plane.XZ
)
```

Repeat a joined annular sketch extrusion.

```python
from cbpf import Anchor, Box, Circle2D, Faces, Sketch

plate = Box(100, 60, 2, anchor=Anchor.BOTTOM)
with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=6).move(x=-20, y=-10)
    Circle2D(d=2.5).move(x=-20, y=-10)
post = sketch.extrude(4)
plate = plate + post
plate = plate.rectangular_pattern(post, count=(2, 2), spacing=(40, 20))
```

Pattern a body.

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Instance counts along the two plane axes.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared pitch or two pitches in mm.  |
| plane | [Plane](geometry/#geometry-plane) | — | Plane.XY | Grid plane in the owning component.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default), center or end position of the original.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**rectangular pattern**

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

**Direct consumer Plate**

```python
from cbpf import Anchor, Box, Edges, Hole, half

length_mm = 100
width_mm = 60
thickness_mm = 10
fillet_mm = 2

hole_diameter_mm = 8
hole_spacing_x_mm = 70
hole_spacing_y_mm = 30

body = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM)
body = body.fillet(fillet_mm, edges=Edges.VERTICAL)

hole = Hole(d=hole_diameter_mm, through_all=True).on(
    body.top,
    x=-half(hole_spacing_x_mm),
    y=-half(hole_spacing_y_mm),
)
body = body + hole
body = body.rectangular_pattern(
    hole,
    count=(2, 2),
    spacing=(hole_spacing_x_mm, hole_spacing_y_mm),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shape-rectangular-pattern/2.json)

### sheet_metal {#features-sheet-metal}

Create sheet material with an explicit sheet rule rather than a solid extrusion. Use a completed, unshifted and unrotated XY sketch containing exactly one closed profile and no sketch patterns.

**Sheet rule.** Thickness and inside bend radius are positive dimensions in millimeters. The K-factor is the ratio of the neutral-axis distance from the inside surface to the material thickness; it must lie strictly between zero and one. These dimensions and the K-factor may depend on parameters. Give the rule an explicit name.

**Body ownership.** A sheet can be a standalone body or one of several independent sheet or solid bodies within a component.

**Subsequent operations.** Standard Hole and CounterboreHole operations and supported direct finite sketch and cylinder cuts retain the sheet body. Full-depth XY cuts on the original flat blank can use independent linear sketch patterns with the original included in each count. Folding and other forming operations are separate methods. A final move or rotation within a component is supported without further forming.


```python
sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')
```

**Usage**

Create a rectangular sheet blank.

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2
with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |

**Returns:** Shape. The flat sheet body with its sheet rule.

**Complete examples**

**Editable sheet blank**

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.sheet-metal/1.json)

### shell {#features-shell}

Create a hollow body by offsetting its walls inward. Thickness is the positive wall thickness in millimeters. The outer dimensions are retained.

Use open to specify one or more distinct planar faces to remove. By default, the top face is removed. Face directions are relative to the owning component. Every selected direction must resolve to one actual planar face; missing or ambiguous selections are rejected.


```python
shape.shell(thickness, *, open=Faces.TOP)
```

**Usage**

Create an open tray.

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | — | Required | Positive wall thickness in mm.  |
| open | [Faces](geometry/#geometry-faces) &#124; list&#91;[Faces](geometry/#geometry-faces)&#93; &#124; tuple&#91;[Faces](geometry/#geometry-faces), ...&#93; | — | Faces.TOP | Distinct cardinal openings.  |

**Returns:** Shape. One inward shelled body.

**Complete examples**

**Open tray**

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.shell/1.json)

### SnapFit {#features-snap-fit}

Define a cantilever arm by its positive length, thickness and width in millimeters. Catch depth and catch length define the hook dimensions and must be positive. Catch length must be shorter than the arm.

The hook is a nonzero XYZ vector specifying its direction. If the optional feature direction is supplied, the two vectors must be perpendicular.

Place the feature with at(x, y, z) at a fixed point on the receiving surface and apply it to that body with +. Dimensions may depend on parameters; the placement coordinates must be fixed.


```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

**Usage**

Create a cantilever snap fit with a directed hook.

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive length in mm.  |
| thickness | Scalar | — | Required | Positive arm thickness in mm.  |
| width | Scalar | — | Required | Positive feature width in mm.  |
| catch_depth | Scalar | — | Required | Positive catch depth in mm.  |
| catch_length | Scalar | — | Required | Positive catch length in mm; shorter than the arm.  |
| hook | XYZ | — | Required | Nonzero XYZ vector defining the hook direction.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a cantilever snap fit with a directed hook.**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/features.snap-fit/1.json)

## Transformations

### align {#transformations-align}

Use align to place a reference plane of one body at the same position along the normal as a reference plane of another body. Only translation perpendicular to the target plane is performed. The body's orientation and position along the plane remain unchanged.

For example, b.align(a.top, b.top) places the two top planes at the same height without changing the horizontal position of b. It does not join the bodies.

**Requirements.** The references must be cardinal references of the respective primitives, and the two normals must be parallel or opposite. The child reference must belong to the body on which align is called. The target need not be created as a separate solid. Relative positions driven by parameters have not yet been verified for this method.


```python
shape.align(target, child)
```

**Usage**

Make two parallel datum planes coincide.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference on the target primitive.  |
| child | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference belonging to this child body.  |

**Returns:** Shape. A positioned body without joining or cutting.

**Complete examples**

**align top**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/align_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/align_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/align_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_align_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.align/1.json)

### at {#transformations-at}

Place the body's local origin at the specified X, Y and Z coordinates in millimeters in the owning coordinate system. Unlike move, at specifies the final position, not a displacement from the current position. Unspecified coordinates are zero.

**Alternative anchor.** For a primitive, an explicit anchor selects another point on its bounding box to place at the given coordinates. This does not redefine the body's local origin. For example, at(z=20, anchor=Anchor.BOTTOM) places the bottom bounding-box point at Z=20.

**Combined bodies.** A Boolean result retains the local origin of its left operand, even if SolidCraft chooses a different body internally. Positioning a combined body translates it from that inherited origin. Explicit alternate anchors are not supported for combined bodies.

Coordinates may contain parameter expressions. Primitive placement and ordered translations and rotations preserve the chosen origin and its parameter dependencies. For relative placement against another body, use the separately documented reference methods; their support for parameter-dependent positions is more limited.


```python
shape.at(x=0, y=0, z=0, *, anchor=None)
```

**Usage**

Put the bottom origin at Z=20, ignoring the previous move.

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

Place the inherited origin of a joined body at Z=20.

```python
from cbpf import Anchor, Box

a = Box(60, 40, 10, anchor=Anchor.BOTTOM)
b = Box(20, 20, 10).at(z=15)
model = (a + b).at(z=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str &#124; None | — | None | Primitive bounding-box point; None uses the local origin.  |

**Returns:** Shape. A positioned body retaining its local origin.

**Complete examples**

**Absolute box**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

**Explicit sphere datum**

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

**Absolute placement of a right-nested union**

```python
from cbpf import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/absolute_composite/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/absolute_composite/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/absolute_composite/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_absolute_composite/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.at/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.at/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.at/3.json)

### attach {#transformations-attach}

Use attach to make a named reference on the child coincide with a named reference on the target. The two outward normals point in opposite directions and the reference X axes align. Neither input is modified. Use + or - separately to join or cut the resulting body.

**Reference points.** Primitive references include origin, center, top, bottom, left, right, front and back. They follow the body's position and orientation. For example, cylinder.bottom remains the original cylinder end when the cylinder axis changes, unlike Anchor.BOTTOM, which identifies a bounding-box point.

**Example.** cyl.attach(box.right, cyl.bottom) places the bottom end of the cylinder on the right face reference of the box and orients its axis accordingly. A cutter can also be attached by its center to extend on both sides of the target plane.

**Limitations.** Verified cases cover primitives and Box rotations aligned with the X, Y or Z axes. The child reference must belong to the body on which attach is called. General parameter-dependent relative coordinates, attachment of combined bodies, custom references and persistent constraints between saved SolidCraft bodies have not yet been verified.


```python
shape.attach(target, child)
```

**Usage**

Automatically orient a cylinder against a box side.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Use an attached cylinder as a cutter.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](geometry/#geometry-reference) | — | Required | Named reference on the target primitive.  |
| child | [Reference](geometry/#geometry-reference) | — | Required | Named reference belonging to this child body.  |

**Returns:** Shape. A new oriented and positioned child. No Boolean operation is performed.

**Complete examples**

**Side attachment**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

**Top attachment of an oriented cylinder**

```python
from cbpf import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

**Attached cutter**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/attach_side/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/attach_side/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/attach_side/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_attach_side/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.attach/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.attach/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.attach/3.json)

### move {#transformations-construction-plane-move}

Translate the plane by the specified X, Y and Z distances in millimeters, measured in the owning coordinate system. These are not the axes of a rotated plane. Translation does not change the plane's orientation. Each omitted distance is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive translations are added, and the plane can be reused for several sketches.


```python
construction_plane.move(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | mm | 0 | Translation along the owning X axis.  |
| y | PlaneArgument | mm | 0 | Translation along the owning Y axis.  |
| z | PlaneArgument | mm | 0 | Translation along the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.construction-plane-move/1.json)

### rotate {#transformations-construction-plane-rotate}

Rotate the plane about its current origin using the owning coordinate system's X, Y and Z axes, in that order. Angles are in degrees. The origin remains at the same position; each omitted angle is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive rotation calls retain their order.


```python
construction_plane.rotate(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | deg | 0 | Rotation about the owning X axis.  |
| y | PlaneArgument | deg | 0 | Rotation about the owning Y axis.  |
| z | PlaneArgument | deg | 0 | Rotation about the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.construction-plane-rotate/1.json)

### mirror {#transformations-mirror}

Reflect one solid across a standard Plane or a ConstructionPlane. The reflection plane is defined in the body's owning component coordinate system. For example, Plane.YZ reflects the X coordinate while leaving Y and Z unchanged.

The reflected solid replaces the source in the final model. The source remains in the SolidCraft feature history. To retain both solids, copy the source before reflecting it.

The operation reflects body geometry, not the placement of a component or occurrence.


```python
shape.mirror(plane)
```

**Usage**

Reflect an asymmetric shape across YZ.

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

Reflect an independent copy across the diagonal x=y.

```python
from cbpf import Box, Plane

seed = Box(4, 2, 6, name="Seed").move(x=10, y=2)
diagonal = Plane.XZ.rotate(z=45)
model = seed.copy(name="Reflected").mirror(diagonal)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](geometry/#geometry-plane) &#124; [ConstructionPlane](geometry/#geometry-constructionplane) | — | Required | Reflection plane in the owning coordinate system. Standard or transformed Plane. |

**Returns:** Shape. The reflected shape with source history preserved.

**Complete examples**

**Mirror an asymmetric body**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.mirror/1.json)

### move {#transformations-move}

Move a primitive or combined body by the specified X, Y and Z displacements in millimeters. The displacements are measured in the owning coordinate system, and omitted values are zero. The original shape is unchanged.

For example, move(x=3, y=-2, z=6.5) moves the shape 3 mm along X, 2 mm in the negative Y direction and 6.5 mm along Z.

**Operation order.** A move of a primitive sets its initial placement. A nonzero move of a combined body creates a SolidCraft Move feature after the existing operations. Repeated moves of combined bodies remain separate operations; earlier geometry is not rewritten. A zero move has no effect.

Displacements may contain parameter expressions. Primitive positioning and ordered moves and rotations preserve the local origin and its dependencies. The separate reference-based placement methods have more limited support for parameter-dependent positions.


```python
shape.move(x=0, y=0, z=0)
```

**Usage**

Move a box 6.5 mm upwards along Z.

```python
from cbpf import Box

model = Box(20, 20, 8).move(z=6.5)
```

Move in all three axes, including a negative Y offset.

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

Translate a joined body after the Boolean operation.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 10).move(z=10)
model = (a + b).move(x=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement. Finite. |
| y | Scalar | mm | 0 | Relative Y displacement. Finite. |
| z | Scalar | mm | 0 | Relative Z displacement. Finite. |

**Returns:** Shape. A translated body with the original geometry.

**Complete examples**

**Move a box**

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

**Move the result of a nested union**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

**Move, cut, then move again**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

**Move a composite Boolean tool**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/moved_join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/moved_join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/moved_join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_moved_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.move/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.move/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.move/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.move/4.json)

### move {#transformations-move2d}

Move a planar profile by the specified local X and Y distances in millimeters. These distances follow the sketch plane's axes, not the owning component's global axes. Unspecified offsets are zero.

**Independent profile.** The operation returns a new profile and leaves the original unchanged.

**Profile inside a sketch.** The operation changes that entity and returns the same entity handle. The entity can be changed only while its sketch is active. Leaving the sketch completes its definition.

Offsets may contain parameter expressions. Moving a profile does not create a solid.


```python
entity.move(x=0, y=0)
```

**Usage**

Draw two holes in a rectangular plate sketch.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative local X offset.  |
| y | Scalar | mm | 0 | Relative local Y offset.  |

**Returns:** Shape2D. A new independent profile or the same entity in the active sketch.

**Complete examples**

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Editable plate with movable hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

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
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.move2d/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.move2d/2.json)

### on {#transformations-on}

Place the child's local bottom on a target reference. The two outward normals point in opposite directions. The x and y offsets follow the target reference's in-plane axes, in millimeters. The returned body is positioned but not joined to the target.

For example, pin.on(plate.top, x=10, y=5) places the pin on the top of the plate with those face-local offsets. Use + to join it to the plate.

**Supported targets.** Origin and center targets are unsupported. On a combined body, a TOP reference selects the actual top face when SolidCraft evaluates the model. This case supports a Box or Cylinder aligned with the Cartesian axes; the target must be the same receiving body in the same model or component. Other references on combined bodies are not supported by this method.

**Parameter changes.** SolidCraft retains parameter-dependent dimensions and offsets when placing a Box on TOP or BOTTOM of an earlier separate body in the same model or component. Supported placement on a combined body's TOP also retains these dependencies. Other relative placement cases require numeric coordinates.


```python
shape.on(target, *, x=0, y=0)
```

**Usage**

Place, join and drill a stepped block.

```python
from cbpf import Anchor, Box, Hole

base = Box(60, 40, 10, anchor=Anchor.BOTTOM)
upper = Box(20, 20, 8).on(base.top)
joined = base + upper
model = joined + Hole(d=4).on(joined.top)
```

Place the local bottom on a target datum.

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference on the target body.  |
| x | Scalar | mm | 0 | Local X offset.  |
| y | Scalar | mm | 0 | Local Y offset.  |

**Returns:** Shape. A positioned body without an implicit Boolean operation.

**Complete examples**

**on top**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

**on side**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

**Centered on the top face**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/on_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/on_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/on_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_on_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.on/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.on/3.json)

### move {#transformations-plane-move}

Translate the plane by the specified X, Y and Z distances in millimeters, measured in the owning coordinate system. These are not the axes of a rotated plane. Translation does not change the plane's orientation. Each omitted distance is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive translations are added, and the plane can be reused for several sketches.


```python
plane.move(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | mm | 0 | Translation along the owning X axis.  |
| y | PlaneArgument | mm | 0 | Translation along the owning Y axis.  |
| z | PlaneArgument | mm | 0 | Translation along the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.plane-move/1.json)

### rotate {#transformations-plane-rotate}

Rotate the plane about its current origin using the owning coordinate system's X, Y and Z axes, in that order. Angles are in degrees. The origin remains at the same position; each omitted angle is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive rotation calls retain their order.


```python
plane.rotate(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | deg | 0 | Rotation about the owning X axis.  |
| y | PlaneArgument | deg | 0 | Rotation about the owning Y axis.  |
| z | PlaneArgument | deg | 0 | Rotation about the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.plane-rotate/1.json)

### rotate {#transformations-rotate}

Rotate the body around its own origin, including its constructor anchor and previous placement. The pivot stays fixed. Rotation uses the owning coordinate system's X, Y and Z axes, not axes that rotate with the body.

**Angles.** Supply one Axis and its angle, or supply X, Y and Z angles as keyword arguments. All angles are in degrees. The two forms must not be mixed. Multiple angles are applied in X, Y and Z order; successive rotate calls retain their order. Zero angles have no effect.

For example, Box(60, 40, 10).move(x=100).rotate(z=90) rotates the box around its moved origin, not around the component origin.

**Result.** The shape keeps its name, body identity and existing SolidCraft feature history. In a model-building context, the rotated shape replaces the source among final bodies. This operation rotates geometry, whereas Component.rotate and Occurrence.rotate change component or occurrence placement.

Angles may contain parameter expressions. Primitive placement and ordered moves and rotations preserve the origin and its dependencies. An arbitrary explicit pivot and rotated face references are not yet established. Relative reference placement has separate restrictions on parameter-dependent positions.


```python
shape.rotate(axis, angle)
shape.rotate(*, x=0, y=0, z=0)
```

**Usage**

Rotate a moved body without orbiting the component origin.

```python
from cbpf import Box

model = Box(60, 40, 10).move(x=100).rotate(z=90)
```

Equivalent single-axis forms.

```python
from cbpf import Axis, Box

model = Box(60, 40, 10).rotate(Axis.Z, 45)
# Equivalently: .rotate(axis=Axis.Z, angle=45) or .rotate(z=45)
```

Multiple owner axes in X, Y, Z order.

```python
from cbpf import Box

model = Box(60, 40, 10).rotate(x=30, y=45, z=90)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) &#124; None | — | None | Principal owner axis for the axis-angle form.  |
| angle | Scalar &#124; None | degrees | None | Required with axis.  |
| x | Scalar &#124; None | degrees | None | Rotation about owner X; omitted means zero.  |
| y | Scalar &#124; None | degrees | None | Rotation about owner Y; omitted means zero.  |
| z | Scalar &#124; None | degrees | None | Rotation about owner Z; omitted means zero.  |

**Returns:** Shape. The rotated body with its local origin unchanged.

**Complete examples**

**Rotate an asymmetric body**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

**Rotate the same body using axis and angle**

```python
from cbpf import Axis, Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(Axis.Z, 90)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/rotate_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/rotate_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/rotate_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_rotate_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.rotate/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/transformations.rotate/2.json)

## Body operations

### configure {#body-configure}

Create a table of named design variants for one final body. Each row specifies parameter values and feature suppression states. The active row is applied after SolidCraft builds the geometry.

**Columns and rows.** Supply the actual editable Parameter objects or completed named Feature objects as columns, in the intended order. Each row supplies one value per column. Numeric parameter values use the declared parameter units. Expression strings are validated by SolidCraft. A Boolean True in a feature column suppresses that feature.

**Independent controls.** Use drives to define named checkboxes that override configured parameter values independently of the selected row. The configuration is attached to the completed body; it does not create separate bodies for the different rows.


```python
shape.configure(*, active, columns, rows, drives=None)
```

**Usage**

Define an editable size table.

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Editable parameters and completed named features, in column order.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Named rows with one value per column.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox controls for parameter overrides.  |

**Returns:** Shape. The same final shape.

**Complete examples**

**Size table**

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(
    active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)}
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_body/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_body/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/configured_body/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.configure/1.json)

### copy {#body-copy}

Copy the current body without rebuilding its source features. The source remains in the model when working inside an active model-building context.

The copied body can be named, positioned and modified independently. It is not a linked component occurrence. For example, left.copy(name="Right").move(x=100) creates a separate copy displaced by 100 mm along X.

The source must be a current body in the active owning context. If only the copied body is required, select it explicitly as the model result.


```python
shape.copy(*, name=None)
```

**Usage**

Keep both independent bodies.

```python
from cbpf import Box

left = Box(60, 40, 10, name="Left")
right = left.copy(name="Right").move(x=100)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional name of the copied body.  |

**Returns:** Shape. A new independent body shape.

**Complete examples**

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.copy/1.json)

### face {#body-face}

Select a planar face by its outward direction in the owning component's coordinate system, or by its relationship to an earlier shell operation. The result is a Face reference to the particular body version, not a bounding-box point or a CAD face number.

**Cardinal faces.** A standard Faces selector requires one matching planar face. Missing or ambiguous matches are rejected. Unlike body.top, face(Faces.TOP) does not choose the highest of several parallel faces. Use the reference as the support for a sketch, for example Sketch(plane=plate.face(Faces.TOP)).

**Shell surfaces.** INNER_* selects the offset surface of the corresponding original face; OUTER_* selects its surviving exterior surface; RIM_* selects the opening rim. The relationship to the original face must still be identifiable in SolidCraft. Missing or changed relationships are rejected rather than selecting another parallel face.


```python
shape.face(selector)
```

**Usage**

Select the top of a moved plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20)
face = plate.face(Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| selector | [Faces](geometry/#geometry-faces) | — | Required | Outward face direction or a shell surface selector.  |

**Returns:** Face. A face reference resolved when the model is evaluated.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Planar face selection**

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.face/2.json)

### feature_suppress_when {#body-feature-suppress-when}

Use this method to switch a cut off automatically when a dimension becomes too small for it. Pass the original cutter or placed Hole that was already applied to the body; no explicit feature name or Feature context is required.

**Threshold.** Below the threshold the cut is suppressed. At or above it the same cut is restored. The threshold uses the editable input's declared unit. Keep pattern counts positive.

**Ordinary solids.** The cut must be the final direct operation and must be active in the nominal design.

**Sheet metal.** A full-depth cut in XY on the flat sheet may precede folds. Declare the switch on the completed sheet, including a sheet defined inside a reusable component. If the cut is initially absent at the requested length, it is stored in the suppressed state. Each independent sheet definition may declare one automatic switch; linked occurrences share that definition.

**Input dimension.** Use an editable input parameter. Derived expressions depending on parameters cannot drive the switch. For sheet metal only, a fixed numeric length or a parameter-free length expression can select the nominal state without creating an editable parameter or a switching rule. The threshold for such a fixed length is in millimeters.

**Model updates.** For editable inputs, SolidCraft stores complementary switching rules and a nominal configuration row. Editing the input updates the cut without rerunning Python. When used with set, the final parameter change occurs after the rules are installed. Combining automatic switches with manual configurations is not yet supported.


```python
shape.feature_suppress_when(source, parameter, *, below)
```

**Usage**

Construct with the cut present, then set the length below its threshold.

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

Variable-length mounting rail: construct at 250 mm, then set the final length to 50 mm. The three independent patterns grow from the same fixed start. Count includes the seed; the transverse cut is disabled below 91.7 mm rather than using a zero count. The first complete round hole needs 18.75 mm, and the first longitudinal slot needs 42.5 mm. This example covers the flat web over 50–2000 mm, not the folded assembly. Keep a positive transverse sketch count while its applied cut is suppressed. At exactly the cut threshold the opening may touch the boundary; use clearance if an enclosed opening is required.

```python
from cbpf import (
    Anchor,
    Axis,
    Box,
    Circle2D,
    Faces,
    Sketch,
    SlotOverall2D,
    cadmath,
    num,
)

length_mm = 250

ROUND_PITCH_MM = 50
REPEAT_PITCH_MM = 100
TRANSVERSE_END_MM = 91.7

round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.max(
    1, cadmath.floor((length_mm - TRANSVERSE_END_MM) / REPEAT_PITCH_MM) + 1
)

rail = Box(27, length_mm, 1.25, anchor=Anchor.FRONT_BOTTOM)
with Sketch("Rail openings", plane=rail.face(Faces.TOP)) as openings:
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = SlotOverall2D((0, 32.5), (0, 42.5), 6.4)
    openings.linear_pattern(
        round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y
    )
    openings.linear_pattern(
        longitudinal_slot,
        count=longitudinal_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )
rail = rail - openings.extrude(through_all=True)

# The sketch has at least one source; the physical cut is optional.
with Sketch("Transverse openings", plane=rail.face(Faces.TOP)) as transverse:
    slot = SlotOverall2D((-7.5, 87.5), (7.5, 87.5), 8.4)
    transverse.linear_pattern(
        slot, count=transverse_count, spacing=REPEAT_PITCH_MM, direction=Axis.Y
    )
tool = transverse.extrude(through_all=True)
model = rail - tool

model.feature_suppress_when(tool, length_mm, below=num(TRANSVERSE_END_MM))
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole | — | Required | Original cutter or placed hole previously applied to the body.  |
| parameter | Scalar | — | Required | Editable input parameter or a fixed sheet length.  |
| below | float | — | Required | Threshold in the editable input's declared unit, or mm for fixed lengths.  |

**Returns:** Shape. The same final body.

**Complete examples**

**Optional cut**

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/optional_cut_set/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/optional_cut_set/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/optional_cut_set/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.feature-suppress-when/1.json)

### name {#body-name}

Return the body name specified in the constructor or assigned through rename. If no name was provided, return None.

This property does not query SolidCraft. Names generated automatically by the CAD system are not returned here.


```python
shape.name
```

**Usage**

Read a body name.

```python
from cbpf import Box

plate = Box(60, 40, 10, name="BasePlate")
assert plate.name == "BasePlate"
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** str &#124; None. The assigned name or None.

**Complete examples**

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.name/1.json)

### rename {#body-rename}

Return a body with the specified nonempty name and unchanged geometry. The corresponding SolidCraft body name changes when the model is evaluated.

Inside a model-building context, the renamed body replaces the source among the final bodies. Assign the returned value to a variable if it is needed in subsequent Python expressions.


```python
shape.rename(name)
```

**Usage**

Rename a body and retain the result.

```python
from cbpf import Box

plate = Box(60, 40, 10)
plate = plate.rename("BasePlate")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Nonempty new body name.  |

**Returns:** Shape. A new named shape with unchanged geometry.

**Complete examples**

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.rename/1.json)

### segments {#body-segments}

Read an ordered, read-only collection of the named segments in the body's original contour. Use body.segments.names to list the names, or body.segments&#91;"name"&#93; to obtain a segment reference for an edge selector.

The collection describes the original contour, not the current SolidCraft edge list. A segment can remain listed even if its corresponding edge was removed by a later operation. Such an edge may no longer be selectable.


```python
shape.segments
```

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(body.segments.names)
reference = body.segments["b"]
model = body
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;SegmentReference&#93;. A read-only collection of named geometry references.

**Complete examples**

**Named polygon**

```python
from cbpf import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.segments/1.json)

### set {#body-set}

Specify new values for existing named parameters as keyword arguments. The changes are applied as one batch to the completed model after its geometry has been constructed.

Numeric values use the declared unit of the parameter. Expressions retain their relationships to other parameters. The original construction values remain intact; the edits are stored as final model changes.

This method returns the same completed model. It does not rerun the Python source.


```python
shape.set(**changes)
```

**Usage**

Construct at 250 mm and then change the existing input parameter.

```python
from cbpf import Box

length_mm = 250
model = Box(length_mm, 27, 4)
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Parameter names and their new values or expressions.  |

**Returns:** Shape. The same completed model.

**Complete examples**

**Post-construction length**

```python
from cbpf import Box

length_mm = 250
width_mm = 27
model = Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/model_set_literal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/model_set_literal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/model_set_literal/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.set/1.json)

### vertices {#body-vertices}

Read an ordered, read-only collection of the named theoretical vertices in the body's original contour. Use body.vertices.names to list the names, or body.vertices&#91;"name"&#93; to obtain a vertex reference for an edge selector.

The collection describes the original contour before corner rounding and later solid operations, not the current SolidCraft vertex list. An edge generated from a listed vertex may no longer be selectable if later geometry removed it.


```python
shape.vertices
```

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(body.vertices.names)
reference = body.vertices["b"]
model = body
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;VertexReference&#93;. A read-only collection of named geometry references.

**Complete examples**

**Named polygon**

```python
from cbpf import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.vertices/1.json)

### with_appearance {#body-with-appearance}

Assign an opaque RGB color using a hexadecimal string such as "#B80D0A". Apply the appearance after the modeling operations.

An explicitly assigned appearance overrides the material's default color. The physical material, density and body geometry remain unchanged.


```python
shape.with_appearance(color)
```

**Usage**

Color a body red.

```python
from cbpf import Box

body = Box(20, 10, 5).with_appearance("#B80D0A")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque RGB hex color.  |

**Returns:** Shape. A new shape with unchanged geometry.

**Complete examples**

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.with-appearance/1.json)

### with_material {#body-with-material}

Define the material of the body by its name and positive density in grams per cubic centimeter. An optional opaque RGB hexadecimal color specifies the material's default appearance.

Apply the material after the modeling operations. An explicit body appearance takes precedence over the material color. The geometry is unchanged.


```python
shape.with_material(name, *, density_g_cm3, color=None)
```

**Usage**

Assign PETG to a body.

```python
from cbpf import Box

body = Box(20, 10, 5).with_material("PETG prototype", density_g_cm3=1.27)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Name of the material.  |
| density_g_cm3 | float | — | Required | Positive density in g/cm³.  |
| color | str &#124; None | — | None | Optional opaque RGB hex color.  |

**Returns:** Shape. A new shape with unchanged geometry.

**Complete examples**

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/body.with-material/1.json)

## Booleans

### Addition {#booleans-add}

Use + to join two solid shapes. For solids this is the same Boolean union as &#124;.

**Placed features.** When the right operand is a positioned Hole, + applies the drilling operation to the receiving body and removes material. This is not a Boolean union. Place the hole using at or on before applying it. Placed Boss, Lip, Rest and SnapFit features are also applied directly to a body.

For example, plate + Hole(r=3).on(plate.top) drills a 6 mm diameter hole in the plate. The hole constructors and their placement methods are described under 3D Primitives.


```python
a + b
```

**Usage**

Join two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Drill a hole in a plate.

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10)
model = plate + Hole(r=3).on(plate.top)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left solid receiver.  |
| b | Shape &#124; Hole &#124; PlacedHole &#124; PlasticFeature &#124; PlacedPlasticFeature | — | Required | Right solid or placed feature; an unplaced feature is rejected.  |

**Returns:** Shape. A new shape retaining the modeling operations.

**Complete examples**

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Hole positioned on a face**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.add/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.add/2.json)

### Cut {#booleans-cut}

Use - to remove material from the left solid wherever it overlaps the right solid. Both original operands are unchanged; the returned shape represents the remaining material.

For example, subtract a 20 × 10 × 20 mm box from a centered 60 × 40 × 10 mm box to cut a rectangular opening through the plate. Use parentheses to control the order when combining cuts, joins and intersections.

**Limitations.** SolidCraft supports cuts leaving one solid and a rectangular through-cut that splits a Box into two solids. Arbitrary later operations on split solids and successful empty results have not been established. Apply positioned Hole features using + instead of -.


```python
a - b
```

**Usage**

Cut a rectangular through-hole.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

Cut a previously joined shape.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left solid shape.  |
| b | Shape | — | Required | Right solid shape.  |

**Returns:** Shape. A new shape retaining the order of the operations.

**Complete examples**

**cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

**moved cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

**nested cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

**unchanged cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

**round through hole**

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.cut/5.json)

### Cut 2D {#booleans-cut2d}

Use - to remove the area of the right planar profile from the left profile. For example, subtracting a centered 20 mm diameter circle from a 60 × 40 mm rectangle defines a rectangular region with a circular opening.

Use independent profiles rather than entities inside an active Sketch. The operands remain unchanged. The result describes the planar material relationship, which is evaluated when extruded within the supported profile cases.


```python
a - b
```

**Usage**

Combine independent planar profiles.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar region definition.

**Complete examples**

**Cut 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.cut2d/1.json)

### Intersect {#booleans-intersect}

Use &amp; to retain the volume common to both solid operands. Neither original operand changes. Parentheses control the order when an intersection is combined with joins or cuts.

**Limitations.** SolidCraft supports intersections producing one closed solid. An empty successful result and arbitrary intersections producing several solids have not been established. The verified disjoint intersection reports an error.


```python
a & b
```

**Usage**

Keep the overlap of two boxes.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

Intersect with a composite tool.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left solid shape.  |
| b | Shape | — | Required | Right solid shape.  |

**Returns:** Shape. A new shape retaining the order of the operations.

**Complete examples**

**intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**composite intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

**containing intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

**curved intersect**

```python
from cbpf import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.intersect/4.json)

### Intersect 2D {#booleans-intersect2d}

Use &amp; to keep the planar material common to both profiles. For example, intersecting a rectangle with a circle lying entirely inside it defines the circular region.

Use independent profiles rather than entities inside an active Sketch. The operands remain unchanged. The planar relationship is evaluated when extruded within the supported profile cases.


```python
a & b
```

**Usage**

Combine independent planar profiles.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar region definition.

**Complete examples**

**Intersect 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.intersect2d/1.json)

### Union {#booleans-union}

Use &#124; or + between two solid Shapes to combine their material. Neither original operand changes. Only + also accepts placed features, such as a positioned hole; &#124; requires two solids.

**Operation order.** Use parentheses to control which bodies are joined first. For a + b + c, the first two bodies are joined before adding c. For a + (b + c), b and c are joined first. SolidCraft uses that completed right-hand union as the target of the final join, while Forge retains the written operand order. The result can be positioned like a primitive.

**Limitations.** Connected unions producing one solid are supported. Joining bodies is different from grouping independent bodies in a component or assembly. Arbitrary disconnected unions have not been established.


```python
a | b
```

**Usage**

Combine two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Stack two boxes using a relative placement.

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower + upper
```

Chain three shapes.

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left solid shape.  |
| b | Shape | — | Required | Right solid shape.  |

**Returns:** Shape. A joined shape retaining the order of the operations.

**Complete examples**

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Overlapping boxes**

```python
from cbpf import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

**Chain three boxes**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

**Right-nested union followed by a body move**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

**round boss**

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.union/5.json)

### Union 2D {#booleans-union2d}

Use + or &#124; to combine the planar areas of two independent profiles. A circle lying entirely inside a rectangle does not create an opening in their union; use - to subtract its area instead.

Use independent profiles rather than entities inside an active Sketch. The operands remain unchanged. The planar relationship is evaluated when extruded within the supported profile cases.


```python
a + b
a | b
```

**Usage**

Combine independent planar profiles.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar region definition.

**Complete examples**

**Union 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/booleans.union2d/1.json)

## Parameters

### Compensation {#parameters-compensation}

Define a fixed or proportional correction for a manufactured dimension, for example to allow clearance between mating parts.

The correction per side is fixed + relative × nominal. Optional minimum and maximum values limit the result before it is applied to a dimension. All four settings must be finite numeric constants; negative values are allowed. If both bounds are supplied, the minimum must not exceed the maximum.

For example, Compensation(fixed=0.1) gives a correction of 0.1 mm per side. Compensation(relative=0.005, minimum=0.15) gives 0.5% of the nominal size, but never less than 0.15 mm per side.

Call the correction directly with a nominal dimension, or use grow and shrink to apply it. The correction does not change global printer settings or automatically modify geometry.


```python
Compensation(fixed=0, relative=0, minimum=None, maximum=None)
```

**Usage**

Define a reusable dimensional correction per affected side.

```python
from cbpf import Compensation

PRINT = Compensation(fixed=0.1)
SLIDE = Compensation(relative=0.005, minimum=0.15)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| fixed | float | — | 0 | Fixed correction in mm per side.  |
| relative | float | — | 0 | Dimensionless fraction of nominal length.  |
| minimum | float &#124; None | — | None | Optional lower correction bound in mm per side.  |
| maximum | float &#124; None | — | None | Optional upper correction bound in mm per side.  |

**Returns:** Compensation. A reusable correction definition.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.compensation/1.json)

### grow {#parameters-grow}

Return nominal + faces × correction. Supply either a correction in millimeters per side or a Compensation definition. If the definition has limits, they are applied to the correction before multiplying by faces.

Use faces=2 for an overall dimension affected on both sides, such as a diameter or width. Use faces=1 when correcting only one side. For example, grow(10, 0.1) returns 10.2 mm. A negative correction decreases the dimension.

The result retains parameter dependencies. This function calculates a dimension; it does not select faces, move an anchor or offset a contour. The receiving geometry constructor validates the resulting dimension.


```python
grow(nominal, corr, *, faces=2)
```

**Usage**

Increase a dimension by a correction per affected side.

```python
from cbpf import Compensation, grow

PRINT = Compensation(fixed=0.1)
_size = grow(10, PRINT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| nominal | Scalar | — | Required | Original dimension in mm.  |
| corr | Compensation &#124; Scalar | — | Required | Correction in mm per side, or a Compensation definition.  |
| faces | int | — | 2 | Number of affected sides: 1 or 2.  |

**Returns:** Scalar. A corrected dimension, retaining parameter dependencies.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.grow/1.json)

### half {#parameters-half}

Divide the input by two. For example, half(60) returns 30. The result retains the input's unit and any parameter dependency.

Use this function when calculating a radius, half-width or other symmetric dimension from an editable parameter.


```python
half(value)
```

**Usage**

Return half of a dimension or numeric value.

```python
from cbpf import half, Parameter

width_mm = Parameter("width_mm", 60)
_value = half(width_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Complete examples**

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.half/1.json)

### midpoint {#parameters-midpoint}

Calculate (a + b) / 2. For example, midpoint(20, 60) returns 40. The values must have compatible units.

Use this function to locate a point halfway between two coordinates or dimensions. Parameter dependencies are retained.


```python
midpoint(a, b)
```

**Usage**

Return the arithmetic mean of two values.

```python
from cbpf import midpoint, Parameter

width_mm = Parameter("width_mm", 60)
_value = midpoint(width_mm, 40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Scalar | — | Required | First numeric or symbolic scalar.  |
| b | Scalar | — | Required | Second numeric or symbolic scalar.  |

**Returns:** Scalar. Numeric value or symbolic expression.

**Complete examples**

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.midpoint/1.json)

### num {#parameters-num}

Evaluate a parameter or expression and return an ordinary Python int or float. Lengths are returned in millimeters and angles in degrees, regardless of the parameter's display unit.

Use num when a concrete value is required for Python control flow, comparisons or an intentional snapshot. The original expression is unchanged, but the returned number no longer depends on the parameter. Editing a parameter in a saved SolidCraft model does not rerun Python. Forge reports parameters used only as numeric snapshots or used in both forms.

When loading a model script, assign a snapshot to a name beginning with an underscore or to an uppercase name without a unit suffix. A public numeric module assignment can otherwise create a new independent parameter. An uppercase name with a recognized dimensional suffix creates a fixed dimensioned constant instead.


```python
num(value)
```

**Usage**

Read the current numeric value of an expression.

```python
from cbpf import num, Parameter

width_mm = Parameter("width_mm", 60)
_value = num(width_mm)
print(_value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** int &#124; float. The current value as an ordinary Python number.

**Complete examples**

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.num/1.json)

### Parameter {#parameters-parameter}

Use Parameter to give a number or mathematical expression a name in the model. A numeric value defines an input dimension. A value calculated from other parameters defines a named dependent expression. Only parameters used by the geometry or its dependencies appear in the CAD parameter table.

**Automatic declarations.** When Forge loads a model script, direct public numeric assignments at module level become parameters. For example, width_mm = 60 declares an editable length. Assigning a mathematical expression retains its dependencies but does not automatically give the expression a new parameter name. Assigning an existing Parameter does not create another parameter. Use Parameter explicitly for a named dependent dimension or when constructing models programmatically.

**Constants and temporary variables.** Names beginning with an underscore and uppercase names are not automatically published as parameters. An uppercase module constant with a recognized length or angle suffix, such as PITCH_MM = 100, retains its unit as a fixed dimension. Suffix matching is case-insensitive. Uppercase constants without a dimensional suffix remain ordinary Python values. These constants can also be used inside functions and classes. Local variables and class attributes are not automatically converted to parameters.

**Units.** Lengths are calculated in millimeters and angles in degrees. Supported display units are mm, cm, m, in, ft, deg and rad. A numeric declaration uses its specified or inferred unit. Numeric literals in dimensional arithmetic use millimeters or degrees, not the display unit of another operand. Use an empty unit for a dimensionless factor. The num function returns the current value in millimeters or degrees.

**Function-based models.** When a plain Python function is selected by model = function(...), its public numeric arguments become parameters, including defaults and overrides. This works for local functions, imported functions, aliases and qualified module calls, including supported presentation chains. Existing symbolic arguments retain their original identities and expressions. Forge's own modeling functions retain their documented argument behavior.

Helper calls outside the selected model, local assignments, bare calls and assignments inside imported modules remain ordinary Python. No special import syntax is needed.

**Components.** An explicitly selected local or imported class decorated with @component also exposes its public numeric constructor inputs or fields. Calls that construct child components retain their literal defaults and passed expressions. Use an explicit Parameter for an independent dimension inside a child component.


```python
Parameter(name, value, *, unit=None)
```

**Usage**

Declare a named model parameter or dependent dimension.

```python
from cbpf import Box, Parameter

width_mm = Parameter("width_mm", 60)
Box(width_mm, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Name used in the model parameter table.  |
| value | Scalar | — | Required | Initial numeric value or expression based on other parameters.  |
| unit | str &#124; None | — | None | Display unit; if omitted, infer it from the name or use.  |

**Returns:** Parameter. A named scalar parameter or dependent expression.

**Complete examples**

**Editable centered box**

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

**Function-based editable plate**

```python
from cbpf import Circle2D, Rectangle2D, Sketch


def plate(width_mm=60, depth_mm=40, height_mm=10, hole_mm=8, offset_mm=-10):
    with Sketch("Plate") as sketch:
        Rectangle2D(width_mm, depth_mm)
        Circle2D(d=hole_mm).move(x=offset_mm)
    return sketch.extrude(height_mm)


model = plate()
```

**Fixed dimension used for pattern count and spacing**

```python
from cbpf import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.parameter/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.parameter/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.parameter/3.json)

### shrink {#parameters-shrink}

Return nominal − faces × correction. Supply either a correction in millimeters per side or a Compensation definition. If the definition has limits, they are applied to the correction before multiplying by faces.

Use faces=2 for an overall dimension affected on both sides, such as a diameter or width. Use faces=1 when correcting only one side. For example, shrink(10, 0.1) returns 9.8 mm. A negative correction increases the dimension.

The result retains parameter dependencies. This function calculates a dimension; it does not select faces, move an anchor or offset a contour. The receiving geometry constructor validates the resulting dimension.


```python
shrink(nominal, corr, *, faces=2)
```

**Usage**

Decrease a dimension by a correction per affected side.

```python
from cbpf import Compensation, shrink

PRINT = Compensation(fixed=0.1)
_size = shrink(10, PRINT)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| nominal | Scalar | — | Required | Original dimension in mm.  |
| corr | Compensation &#124; Scalar | — | Required | Correction in mm per side, or a Compensation definition.  |
| faces | int | — | 2 | Number of affected sides: 1 or 2.  |

**Returns:** Scalar. A corrected dimension, retaining parameter dependencies.

**Complete examples**

**Editable compensated dimensions**

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/dimensional_compensation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/parameters.shrink/1.json)

## CADMath

### cadmath.abs {#cadmath-abs}

Return the nonnegative magnitude of a number or parameter. For example, cadmath.abs(-4) returns 4. The result retains the input's unit.

When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.abs(value)
```

**Usage**

Return the absolute value of a scalar.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", -4)
_result = cadmath.abs(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.abs/1.json)

### cadmath.atan {#cadmath-atan}

Calculate the inverse tangent of a dimensionless value. The result is an angle in degrees, not radians. For example, cadmath.atan(1) returns 45 degrees. This is useful for calculating a draft angle from a ratio of two lengths.

When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.atan(value)
```

**Usage**

Return the inverse tangent in degrees.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.atan(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.atan/1.json)

### cadmath.floor {#cadmath-floor}

Return the greatest integer that is less than or equal to the input. For example, cadmath.floor(3.8) returns 3 and cadmath.floor(-3.2) returns -4.

The input must be dimensionless. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.floor(value)
```

**Usage**

Round a dimensionless value down to an integer.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.floor(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.floor/1.json)

### cadmath.max {#cadmath-max}

Compare at least two scalar values and return the largest. All values must have compatible units. For example, cadmath.max(4, 8) returns 8.

Use this function to maintain a minimum design dimension or clearance when a parameter changes. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.max(*values)
```

**Usage**

Return the largest of two or more values.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.max(value, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| values | Scalar | — | Required | At least two compatible scalar inputs.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.max/1.json)

### cadmath.min {#cadmath-min}

Compare at least two scalar values and return the smallest. All values must have compatible units. For example, cadmath.min(4, 8) returns 4.

Use this function to limit a calculated dimension to a maximum value. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.min(*values)
```

**Usage**

Return the smallest of two or more values.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.min(value, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| values | Scalar | — | Required | At least two compatible scalar inputs.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.min/1.json)

### cadmath.round {#cadmath-round}

Round to the nearest integer, with exact halfway values rounded away from zero. For example, 2.5 becomes 3 and -2.5 becomes -3. This differs from Python's built-in round function.

The input must be dimensionless. When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.round(value)
```

**Usage**

Round a dimensionless value to the nearest integer.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.round(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.round/1.json)

### cadmath.sqrt {#cadmath-sqrt}

Calculate the nonnegative square root of a nonnegative dimensionless value. For example, cadmath.sqrt(9) returns 3. Negative values are invalid.

When the input is a number, the result is a number. When it contains a parameter, the result retains the mathematical relationship so the model can update when the parameter changes.


```python
cadmath.sqrt(value)
```

**Usage**

Return the square root of a dimensionless value.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.sqrt(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Number or parameter expression.  |

**Returns:** Scalar. A number or expression retaining parameter dependencies.

**Complete examples**

**Mathematical relationships between parameters**

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c30386b5e28f8c13eada8e7ba6f92de5c8eab818/step0136/api-examples/cadmath.sqrt/1.json)

## Geometry

### Anchor {#geometry-anchor}

**Type:** Enum

Choose a point on a body's bounding box as its local origin. Along each axis, select the minimum, midpoint or maximum coordinate. These combinations identify the center, face centers, edge midpoints and corners of the bounding box.

For example, Anchor.BOTTOM places the origin at the center of the bottom face. Anchor.FRONT_BOTTOM_LEFT places it at the minimum X, Y and Z coordinates. The bounding-box point need not lie on a curved surface.

When a primitive is resized using parameters, its selected point remains fixed if the placement is unchanged. For relationships between two bodies, use their named references instead.

| Member | Value | Meaning |
| --- | --- | --- |
| `Anchor.CENTER` | center | X midpoint, Y midpoint, Z midpoint. |
| `Anchor.LEFT` | left | X minimum, Y midpoint, Z midpoint. |
| `Anchor.RIGHT` | right | X maximum, Y midpoint, Z midpoint. |
| `Anchor.BOTTOM` | bottom | X midpoint, Y midpoint, Z minimum. |
| `Anchor.BOTTOM_LEFT` | bottom_left | X minimum, Y midpoint, Z minimum. |
| `Anchor.BOTTOM_RIGHT` | bottom_right | X maximum, Y midpoint, Z minimum. |
| `Anchor.TOP` | top | X midpoint, Y midpoint, Z maximum. |
| `Anchor.TOP_LEFT` | top_left | X minimum, Y midpoint, Z maximum. |
| `Anchor.TOP_RIGHT` | top_right | X maximum, Y midpoint, Z maximum. |
| `Anchor.FRONT` | front | X midpoint, Y minimum, Z midpoint. |
| `Anchor.FRONT_LEFT` | front_left | X minimum, Y minimum, Z midpoint. |
| `Anchor.FRONT_RIGHT` | front_right | X maximum, Y minimum, Z midpoint. |
| `Anchor.FRONT_BOTTOM` | front_bottom | X midpoint, Y minimum, Z minimum. |
| `Anchor.FRONT_BOTTOM_LEFT` | front_bottom_left | X minimum, Y minimum, Z minimum. |
| `Anchor.FRONT_BOTTOM_RIGHT` | front_bottom_right | X maximum, Y minimum, Z minimum. |
| `Anchor.FRONT_TOP` | front_top | X midpoint, Y minimum, Z maximum. |
| `Anchor.FRONT_TOP_LEFT` | front_top_left | X minimum, Y minimum, Z maximum. |
| `Anchor.FRONT_TOP_RIGHT` | front_top_right | X maximum, Y minimum, Z maximum. |
| `Anchor.BACK` | back | X midpoint, Y maximum, Z midpoint. |
| `Anchor.BACK_LEFT` | back_left | X minimum, Y maximum, Z midpoint. |
| `Anchor.BACK_RIGHT` | back_right | X maximum, Y maximum, Z midpoint. |
| `Anchor.BACK_BOTTOM` | back_bottom | X midpoint, Y maximum, Z minimum. |
| `Anchor.BACK_BOTTOM_LEFT` | back_bottom_left | X minimum, Y maximum, Z minimum. |
| `Anchor.BACK_BOTTOM_RIGHT` | back_bottom_right | X maximum, Y maximum, Z minimum. |
| `Anchor.BACK_TOP` | back_top | X midpoint, Y maximum, Z maximum. |
| `Anchor.BACK_TOP_LEFT` | back_top_left | X minimum, Y maximum, Z maximum. |
| `Anchor.BACK_TOP_RIGHT` | back_top_right | X maximum, Y maximum, Z maximum. |
| `Anchor.UP` | top | X midpoint, Y midpoint, Z maximum. Alias of Anchor.TOP. |
| `Anchor.DOWN` | bottom | X midpoint, Y midpoint, Z minimum. Alias of Anchor.BOTTOM. |

| Field | Type |
| --- | --- |
| `vector` | tuple&#91;int, int, int&#93; |

Select the minimum of all three axes.

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

Cardinal constants are aliases for the corresponding Anchor values.

```python
from cbpf import Box, FRONT, LEFT

model = Box(60, 40, 10).fillet(1, edges=FRONT + LEFT)
```

### AnchorFrame {#geometry-anchorframe}

**Type:** Value object

Define a fixed attachment coordinate system in a component. Origin specifies its position in millimeters. The Z vector defines the axis of rotation; the X vector fixes the angular orientation around that axis.

Supply finite numeric XYZ tuples. X and Z must be perpendicular unit vectors. Y is determined from Z cross X to form a right-handed coordinate system. For example, z=(1, 0, 0) defines a hinge axis along the component's X direction.

```python
AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)
```

| Field | Type |
| --- | --- |
| `origin` | XYZ |
| `z` | XYZ |
| `x` | XYZ |

```python
AnchorFrame.to_frame() -> Frame
```

Return a right-handed frame with Y derived from Z cross X.

```python
AnchorFrame.to_dict() -> dict[str, object]
```

Return the origin and axis vectors as numeric coordinates.

Define the hinge rotation axis and its angular orientation.

```python
from cbpf import AnchorFrame

hinge_axis = AnchorFrame(origin=(0, 33, 4), z=(1, 0, 0), x=(0, 0, -1))
```

### Axis {#geometry-axis}

**Type:** Enum

Select one of the positive Cartesian directions in the coordinate system of the operation. Axis.X, Axis.Y and Axis.Z are unit directions.

Use a leading minus sign, such as -Axis.Z, to obtain a Vector pointing in the opposite direction. This is valid for operations accepting Vector. Operations accepting only Axis require one of the three positive directions.

| Member | Value | Meaning |
| --- | --- | --- |
| `Axis.X` | X | Positive X direction. |
| `Axis.Y` | Y | Positive Y direction. |
| `Axis.Z` | Z | Positive Z direction. |

```python
Axis.unit_vector() -> tuple[float, float, float]
```

Return the unit Cartesian direction.

Orient a cylinder along X.

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

Compose blind holes drilling from opposite sides of a plate.

```python
from cbpf import Axis, Box, Hole

seat = (
    Hole(d=8, depth=2, direction=-Axis.Z).at(0, 0, 5)
    + Hole(d=5, depth=2, direction=Axis.Z).at(0, 0, -5)
)
model = Box(60, 40, 10) + seat
```

### AxisLine {#geometry-axisline}

**Type:** Value object

Define an infinite straight line by a point and a direction in the owning coordinate system. Use Axis or a fixed nonzero Vector for the direction. The origin is a tuple of three coordinates in millimeters and may contain parameter expressions.

For example, AxisLine(Axis.X, origin=(0, 0, 5)) runs parallel to X through the point (0, 0, 5). It is not limited to the length of a body or sketch.

```python
AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])
```

| Field | Type |
| --- | --- |
| `direction` | Axis &#124; Vector |
| `origin` | tuple&#91;Scalar, Scalar, Scalar&#93; |

Revolve around a shifted coplanar axis.

```python
from cbpf import Axis, AxisLine, Plane, Rectangle2D, Sketch

with Sketch("Turned", plane=Plane.XY, offset=5) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=AxisLine(Axis.X, origin=(0, 0, 5)))
```

### ConstructionPlane {#geometry-constructionplane}

**Type:** Value object

Define a reusable plane by translating or rotating one of the standard planes. Create it using Plane.move or Plane.rotate.

**Translation.** Move offsets are measured in millimeters along the owning coordinate system's X, Y and Z axes, not along the rotated plane axes. Successive translations are added.

**Rotation.** Angles are in degrees. Each rotate call applies X, then Y, then Z rotation about the plane's own origin. Successive calls retain their order.

Coordinates and angles may contain parameter expressions. Each call returns a new plane without changing the original, so the same plane definition can be reused for sketches and supported body operations.

```python
ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])
```

| Field | Type |
| --- | --- |
| `base` | Plane |
| `moves` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |
| `rotations` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |

```python
ConstructionPlane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a translated plane without changing its orientation.

```python
ConstructionPlane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Apply X, then Y, then Z about the current plane origin.

Reuse the same plane value for different sketches or a body reflection.

```python
from cbpf import Plane, Parameter

angle_deg = Parameter("angle_deg", 45)
plane = Plane.XZ.move(z=20).rotate(z=angle_deg)
```

### Direction {#geometry-direction}

**Type:** Enum

Choose the direction of an extrusion relative to the normal of its sketch plane. POSITIVE follows that normal; NEGATIVE extends in the opposite direction. BOTH divides the specified total thickness equally between the two sides.

For example, a 40 mm extrusion with Direction.BOTH extends 20 mm on each side of the sketch.

| Member | Value | Meaning |
| --- | --- | --- |
| `Direction.POSITIVE` | positive | Extend from the sketch along its positive normal. |
| `Direction.NEGATIVE` | negative | Extend from the sketch against its normal. |
| `Direction.BOTH` | both | Split the specified total thickness equally on both sides. |

Extrude a rectangle symmetrically to total thickness 40 mm.

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

### Edges {#geometry-edges}

**Type:** Value object

Select edges for modeling operations such as fillet and chamfer. Use the constants and selection methods below rather than constructing the selection directly. The selection describes geometry rather than a SolidCraft edge index. Direction-based selections use the coordinate system of the owning component.

**Groups and directions.** Use VERTICAL, HORIZONTAL or ALL for groups of edges. Use parallel with an Axis or Vector to select straight edges parallel or antiparallel to that direction. Use from_faces to select the boundaries of specified planar faces.

**Named profile geometry.** Use from_vertices to select edges generated from the theoretical vertices of an extruded contour. Use from_profile to select the edges generated by named segments at the extrusion ends. The sides argument selects both ends, top or bottom along the original sketch normal. Sheet flanges and hems require one explicit surface per named straight base segment.

**Adjacent geometry.** Use between, at_start and at_end for shared boundaries or directed segment endpoints. The examples below distinguish original profile segments, named operations, shell surfaces and joined bodies.

**Combining selections.** Use + to combine supported selectors for one operation. An edge selected more than once is used only once. Fixed coordinate-point lists cannot be combined this way.

A selection must resolve to the intended surviving geometry. Missing names, removed geometry and ambiguous boundaries are rejected. The supported cases are shown below; the selectors do not identify arbitrary edges of all possible resulting shapes.

```python
Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'&#93; |
| `faces` | tuple&#91;Faces, ...&#93; |
| `points` | tuple&#91;tuple&#91;float, float, float&#93;, ...&#93; |
| `direction` | tuple&#91;float, float, float&#93; &#124; None |
| `names` | tuple&#91;str &#124; VertexReference &#124; SegmentReference, ...&#93; |
| `sides` | Literal&#91;'both', 'top', 'bottom'&#93; |
| `members` | tuple&#91;Edges, ...&#93; |
| `VERTICAL` | Edges |
| `HORIZONTAL` | Edges |
| `ALL` | Edges |

```python
Edges.from_faces(cls, faces: Faces) -> Edges
```

Select all boundary edges of unique planar faces.

```python
Edges.parallel(cls, direction: Axis | Vector) -> Edges
```

Select straight edges parallel or antiparallel to a direction.

```python
Edges.from_anchor(cls, anchor: Anchor) -> Edges
```

Select the shared edge of two perpendicular cardinal faces.

```python
Edges.from_vertices(cls, names: str | VertexReference) -> Edges
```

Select edges generated by named vertices of the original profile.

```python
Edges.from_profile(cls, names: str | SegmentReference, sides: Literal['both', 'top', 'bottom']) -> Edges
```

Select named profile edges at one or both ends of an extrusion.

```python
Edges.between(cls, first: str | Faces, second: str | Faces, faces: tuple[Faces, Faces] | None) -> Edges
```

Select a shared edge of named segments or selected faces.

With faces, supply the names of two joined bodies and their original face directions in component coordinates.

```python
Edges.at_start(cls, segment: str) -> Edges
```

Select the extrusion edge at the start of the named segment.

```python
Edges.at_end(cls, segment: str) -> Edges
```

Select the extrusion edge at the end of the named segment.

```python
Edges.from_operation(cls, name: str, faces: tuple[Faces, ...]) -> Edges
```

Select boundaries of faces created by the named operation.

```python
Edges.constituents() -> tuple[Edges, ...]
```

Return the individual selectors in their original order.

```python
Edges.to_dict() -> dict[str, object]
```

Return the edge selection as a dictionary for inspection.

Select groups of edges by direction or face boundary.

```python
from cbpf import Axis, Box, Edges, Faces
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
model = Box(80, 50, 15).fillet(2, edges=Edges.HORIZONTAL)
model = Box(80, 50, 15).fillet(2, edges=Edges.ALL)
model = Box(80, 50, 15).fillet(2, edges=Edges.parallel(Axis.X))
model = Box(80, 50, 15).fillet(2, edges=Edges.from_faces(Faces.TOP))
```

Select the single shared boundary of two cardinal faces.

```python
from cbpf import Box, FRONT, LEFT
model = Box(80, 50, 15).fillet(2, edges=FRONT + LEFT)
```

Select an extrusion edge using a named vertex.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
vertex = body.vertices["b"]
model = body.fillet(2, edges=Edges.from_vertices(vertex))
```

Select matching profile boundary edges on both extrusion ends.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.chamfer(1, edges=Edges.from_profile("a", sides="both"))
```

Select the top or bottom edge of a named profile segment along the original sketch normal. For sheet flanges and hems, choose one surface of a straight base segment.

```python
from cbpf import Edges, Polygon2D, Sketch
with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Edges.from_profile("right", sides="top"), height=20)
```

Select an original extrusion edge that remains after cutting a hole. Missing, removed or ambiguous edges are rejected.

```python
from cbpf import Cylinder, Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body - Cylinder(d=8, h=30).move(30, 20, 7.5)
model = body.fillet(2, edges=Edges.from_vertices("b"))
```

Select the extrusion edge at the unique shared vertex of two named profile segments. Segment order does not matter; use exact names rather than wildcard patterns.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.between("a", "b"))
```

Select edges at the start or end of named segments. Combine selectors with + for one fillet or chamfer. Duplicate edges are selected once. Use exact names; fixed coordinate-point lists cannot be combined.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.at_start("a") + Edges.at_end("b"))
```

Select the top boundary of faces created by a named chamfer. The body name does not change.

```python
from cbpf import Box, Edges, Faces, FRONT, RIGHT
body = Box(60, 40, 24).chamfer(4, edges=FRONT + RIGHT, name="outer_corner")
model = body.chamfer(0.5, edges=Edges.from_operation("outer_corner", faces=(Faces.TOP,)))
```

Select the shared edge between a named chamfer and the surviving side face of a profile segment. Both names must identify adjacent geometry on the same body; stale or ambiguous names are rejected.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
model = body.chamfer(0.5, edges=Edges.between("bevel", "a"))
```

Select the outer rear rim edge of an open shell. Supply two Faces values; do not mix names and Faces.

```python
from cbpf import Box, Edges, Faces
tray = Box(95, 66, 24).shell(2, open=Faces.TOP)
model = tray.fillet(1, edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP))
```

Select a new shared edge between two named bodies after joining them. The face directions correspond in order to the original bodies in component coordinates. This is supported for an uninterrupted sequence of joins of separately created bodies. Missing, ambiguous or split edges are rejected.

```python
from cbpf import Edges, Faces, Rectangle2D
base = Rectangle2D(10, 10).move(-5, -5).extrude(20, name="Base")
lip = Rectangle2D(6, 3).move(2, -6.5).extrude(16, name="Lip").move(z=2)
model = (base + lip).fillet(0.8, edges=Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK)))
```

### Faces {#geometry-faces}

**Type:** Enum

Select a planar face by its outward direction, or identify a surface produced by a shell operation. The six standard directions refer to the coordinate system used by the operation.

After shelling, INNER identifies the inward-offset surface of an original face, OUTER identifies its surviving exterior surface, and RIM identifies the rim created where an original face was removed. These selectors refer to the original face, not just to the direction of the resulting surface.

| Member | Value | Meaning |
| --- | --- | --- |
| `Faces.TOP` | top | Positive Z. |
| `Faces.BOTTOM` | bottom | Negative Z. |
| `Faces.LEFT` | left | Negative X. |
| `Faces.RIGHT` | right | Positive X. |
| `Faces.FRONT` | front | Negative Y. |
| `Faces.BACK` | back | Positive Y. |
| `Faces.INNER_TOP` | inner_top | Inward offset of the source top face. |
| `Faces.INNER_BOTTOM` | inner_bottom | Inward offset of the source bottom face. |
| `Faces.INNER_LEFT` | inner_left | Inward offset of the source left face. |
| `Faces.INNER_RIGHT` | inner_right | Inward offset of the source right face. |
| `Faces.INNER_FRONT` | inner_front | Inward offset of the source front face. |
| `Faces.INNER_BACK` | inner_back | Inward offset of the source back face. |
| `Faces.OUTER_TOP` | outer_top | Surviving exterior of the source top face. |
| `Faces.OUTER_BOTTOM` | outer_bottom | Surviving exterior of the source bottom face. |
| `Faces.OUTER_LEFT` | outer_left | Surviving exterior of the source left face. |
| `Faces.OUTER_RIGHT` | outer_right | Surviving exterior of the source right face. |
| `Faces.OUTER_FRONT` | outer_front | Surviving exterior of the source front face. |
| `Faces.OUTER_BACK` | outer_back | Surviving exterior of the source back face. |
| `Faces.RIM_TOP` | rim_top | Rim at the removed source top face. |
| `Faces.RIM_BOTTOM` | rim_bottom | Rim at the removed source bottom face. |
| `Faces.RIM_LEFT` | rim_left | Rim at the removed source left face. |
| `Faces.RIM_RIGHT` | rim_right | Rim at the removed source right face. |
| `Faces.RIM_FRONT` | rim_front | Rim at the removed source front face. |
| `Faces.RIM_BACK` | rim_back | Rim at the removed source back face. |

Select the top face of a plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10)
face = plate.face(Faces.TOP)
```

### Plane {#geometry-plane}

**Type:** Enum

Choose a standard right-handed coordinate system for a sketch. Sketch X and Y coordinates are measured within this plane. The normal is perpendicular to the plane and determines the positive extrusion direction.

For Plane.XZ, local X follows the owning X axis and local Y follows the owning Z axis. Its positive normal therefore points along negative Y of the owning coordinate system. Right and Up follow the local X and Y directions, independently of the camera.

Use move and rotate to derive a reusable construction plane from a standard plane.

| Member | Value | Meaning |
| --- | --- | --- |
| `Plane.XY` | XY | Local X = owning +X; local Y = owning +Y; normal = owning +Z. |
| `Plane.XZ` | XZ | Local X = owning +X; local Y = owning +Z; normal = owning -Y. |
| `Plane.YZ` | YZ | Local X = owning +Y; local Y = owning +Z; normal = owning +X. |

```python
Plane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane translated along the owning XYZ axes in mm.

```python
Plane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane rotated in degrees about its own origin.

Use a standard right-handed sketch plane.

```python
from cbpf import Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    pass
```

Right and Up follow the positive named axes, not camera orientation. Positive XZ extrusion runs toward negative Y in the owning coordinate system; use BOTH for symmetric width.

```python
from cbpf import Close, Direction, Path2D, Plane, Right, Sketch, Start, Up
with Sketch(plane=Plane.XZ) as sketch:
    Path2D([Start(0, 0), Right(20), Up(10), Close()])
model = sketch.extrude(8, dir=Direction.BOTH)
```

Reuse a translated and rotated plane.

```python
from cbpf import Parameter, Plane, Rectangle2D, Sketch

angle_deg = Parameter("angle_deg", 30)
plane = Plane.XY.move(z=20).rotate(x=angle_deg)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(40, 20)
model = sketch.extrude(3)
```

### Reference {#geometry-reference}

**Type:** Value object

Use a named point and orientation belonging to a particular body definition. Obtain references from the body, such as box.right or cylinder.bottom, rather than constructing them manually.

**Placement.** References can position or orient another shape relative to the source body. Supported references retain the relationship to the source geometry.

**Sketch support.** A reference can also define the coordinate system of a sketch. The selected reference belongs to the particular body version from which it was obtained. A supported historical reference can therefore remain useful after a later Boolean operation; the examples below distinguish an earlier extrusion reference from a reference on the current combined body.

Not all shapes and resulting surfaces support all reference operations. Use the supported cases described by the receiving operation.

```python
Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)
```

| Field | Type |
| --- | --- |
| `owner` | ShapeIR |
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

### Vector {#geometry-vector}

**Type:** Value object

Represent a Cartesian vector using three finite numeric components X, Y and Z. The components are not angles.

For example, Vector(1, 1, 0) points diagonally in the XY plane. The vector retains its magnitude, but operations that require only a direction normalize it to unit length. Vector(2, 2, 0) therefore specifies the same direction. A zero vector is valid as a value but cannot specify a direction.

```python
Vector(x: float, y: float, z: float)
```

| Field | Type |
| --- | --- |
| `x` | float |
| `y` | float |
| `z` | float |

```python
Vector.unit_vector() -> tuple[float, float, float]
```

Return the unit direction without changing this vector.

Orient a cylinder diagonally.

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

