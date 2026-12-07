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

Snapshot: **step0116**

Qualified source: `12ed75715b51c132fdd6b8bb6671b6756609f9fa`

Qualification: **Candidate — passed; not an accepted release**

## Primitives 2D

### ArcBy {#primitives2d-arc-by}

Define an exact three-point arc with through and end points relative to the arc start. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
ArcBy(*, through, end, name=None)
```

**Usage**

Author a connected contour.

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
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Point on arc.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Arc endpoint.  |
| name | str &#124; None | — | None | Optional semantic arc name.  |

**Returns:** ArcBy. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.arc-by/1.json)

### ArcTo {#primitives2d-arc-to}

Define an exact three-point arc with through and end points absolute in sketch coordinates. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
ArcTo(*, through, end, name=None)
```

**Usage**

Author a connected contour.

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
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Point on arc.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Arc endpoint.  |
| name | str &#124; None | — | None | Optional semantic arc name.  |

**Returns:** ArcTo. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.arc-to/1.json)

### Circle2D {#primitives2d-circle}

Create a centered circle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. Supply exactly one of d (diameter) or r (radius). Both preserve symbolic dependencies. No solid is produced. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Circle2D(*, d=None, r=None)
```

**Usage**

Author one plate sketch.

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

**Returns:** Circle2D. The authored object.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.circle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.circle/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.circle/3.json)

### Close {#primitives2d-close}

Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Close(*, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Close. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.close/1.json)

### Down {#primitives2d-down}

Draw a positive-length line down along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Down(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Down. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.down/1.json)

### Ellipse2D {#primitives2d-ellipse}

Create a centered exact ellipse with independent local X and Y diameters. Use independently or inside Sketch; move and extrude follow Shape2D semantics. No named contour references are promised for these new primitives. Dimensions may be specified in either order; the initially longer axis is used as the native major axis. Edits that swap axes or collapse them to equality are not qualified; use Circle2D for equal dimensions.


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

**Returns:** Ellipse2D. The authored planar primitive.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/ellipse2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/ellipse2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/ellipse2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.ellipse/1.json)

### Left {#primitives2d-left}

Draw a positive-length line left along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Left(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Left. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.left/1.json)

### LineBy {#primitives2d-line-by}

Draw a straight line by relative displacement. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
LineBy(dx, dy, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| dx | Scalar | — | Required | Relative X displacement.  |
| dy | Scalar | — | Required | Relative Y displacement.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** LineBy. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.line-by/1.json)

### LineTo {#primitives2d-line-to}

Draw a straight line to an absolute sketch-local endpoint. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
LineTo(x, y, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| x | Scalar | — | Required | Local X coordinate.  |
| y | Scalar | — | Required | Local Y coordinate.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** LineTo. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.line-to/1.json)

### Path2D {#primitives2d-path}

Create a closed contour from an ordered list of connected Start, line/arc and Close elements.


```python
Path2D(elements)
```

**Usage**

Author a connected contour.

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
| elements | Sequence&#91;PathElement&#93; | — | Required | Ordered path authoring elements.  |

**Returns:** Path2D. The authored closed contour.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.path/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.path/2.json)

### Polygon2D {#primitives2d-polygon}

Vertices are sketch-local (x, y) or (x, y, radius) tuples. Closure is implicit. A radius rounds the theoretical vertex using a native tangent fillet. Independent radii remain independent dimensions. Each segment and theoretical vertex receives a semantic name. Named tuples label both the vertex and its outgoing edge. Named and unnamed rows may be mixed freely. Coordinates, dimensions and corner radii accept symbolic scalars.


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

**Returns:** Polygon2D. The authored closed profile.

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

**Individual native corner radii**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.polygon/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.polygon/3.json)

### Rectangle2D {#primitives2d-rectangle}

Create a centered rectangle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced. Coordinates and dimensions accept symbolic scalars. For rounded corners use RoundedRectangle2D.


```python
Rectangle2D(length, width)
```

**Usage**

Author one plate sketch.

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

**Returns:** Rectangle2D. The authored object.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.rectangle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.rectangle/2.json)

### RegularPolygon2D {#primitives2d-regular-polygon}

Create a centered regular polygon from exactly one opposing flats or corners dimension. Use independently or inside Sketch; move and extrude follow Shape2D semantics. No named contour references are promised for these new primitives. The first side midpoint points along +Y. Across corners is converted to the native associative apothem dimension. Side count is a literal even integer; symbolic center movement is not qualified.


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
| sides | int | — | Required | Even side count, 4 to 200; fixed topology.  |
| across_flats | Scalar &#124; None | — | None | Opposing flat-to-flat distance; mutually exclusive with across_corners.  |
| across_corners | Scalar &#124; None | — | None | Opposing vertex-to-vertex distance; mutually exclusive with across_flats.  |

**Returns:** RegularPolygon2D. The authored planar primitive.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/regular_polygon2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/regular_polygon2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/regular_polygon2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.regular-polygon/1.json)

### Right {#primitives2d-right}

Draw a positive-length line right along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Right(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Right. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.right/1.json)

### RoundedRectangle2D {#primitives2d-rounded-rectangle}

Create a centered rectangle with four equal exact circular corner radii. Use independently or inside Sketch; move and extrude follow Shape2D semantics. No named contour references are promised for these new primitives. Use Rectangle2D when the radius is zero.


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

**Returns:** RoundedRectangle2D. The authored planar primitive.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/rounded_rectangle2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/rounded_rectangle2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/rounded_rectangle2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.rounded-rectangle/1.json)

### SlotArcCenter2D {#primitives2d-slot-arc-center}

Center and start define radius; supply exactly one of end direction or positive counter-clockwise sweep in degrees. Width is full cap diameter. Symbolic support is limited to qualified native expressions.

Equivalent half-circle centerline of radius 20 mm and width 6 mm: SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) and SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6). In the center form the first point is the arc center, not a point on the slot. In the three-point form all three points lie on the centerline. The inner and outer radii of this example are 17 and 23 mm.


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
| width | Scalar | mm | Required | Full slot width.  |
| end | tuple&#91;Scalar, Scalar&#93; &#124; None | — | None | Optional end direction.  |
| sweep | Scalar &#124; None | deg | None | Optional counter-clockwise angle in degrees.  |

**Returns:** SlotArcCenter2D. One closed native profile.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/arc_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/arc_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/arc_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.slot-arc-center/1.json)

### SlotArcThreePoint2D {#primitives2d-slot-arc-three-point}

Three fixed local points define the centreline arc, including valid major and clockwise arcs. Width may be symbolic.

Equivalent half-circle centerline of radius 20 mm and width 6 mm: SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) and SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6). In the center form the first point is the arc center, not a point on the slot. In the three-point form all three points lie on the centerline. The inner and outer radii of this example are 17 and 23 mm.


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
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Start point.  |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Intermediate centreline point.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | End point.  |
| width | Scalar | — | Required | Full slot width.  |

**Returns:** SlotArcThreePoint2D. One closed native profile.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/arc_three_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/arc_three_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/arc_three_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.slot-arc-three-point/1.json)

### SlotCenterPoint2D {#primitives2d-slot-center-point}

The first point is the slot midpoint and the second is one semicircle center. Width is the full cap diameter. Fixed endpoints may have arbitrary direction; symbolic endpoints are limited to a shared horizontal or vertical axis. The native sketch preserves the intended length, center and width during edits. Use the existing Shape2D and Sketch workflows.

Equivalent straight-slot definitions (width 8 mm, total length 28 mm, cap radius 4 mm): SlotCenterPoint2D((0, 0), (10, 0), 8); SlotCenterToCenter2D((-10, 0), (10, 0), 8); SlotOverall2D((-14, 0), (14, 0), 8). The cap centers are at x=-10 and x=10; the slot midpoint is x=0; the outer endpoints are x=-14 and x=14. The three constructors differ in which of these dimensions is authored, not in the resulting outline.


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
| width | Scalar | mm | Required | Positive full slot width.  |

**Returns:** SlotCenterPoint2D. One closed native profile.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/center_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/center_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/center_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.slot-center-point/1.json)

### SlotCenterToCenter2D {#primitives2d-slot-center-to-center}

The two points are the centers of the semicircular caps. Width is the full cap diameter. Fixed endpoints may have arbitrary direction; symbolic endpoints are limited to a shared horizontal or vertical axis. The native sketch preserves the intended length, center and width during edits. Use the existing Shape2D and Sketch workflows.

Equivalent straight-slot definitions (width 8 mm, total length 28 mm, cap radius 4 mm): SlotCenterPoint2D((0, 0), (10, 0), 8); SlotCenterToCenter2D((-10, 0), (10, 0), 8); SlotOverall2D((-14, 0), (14, 0), 8). The cap centers are at x=-10 and x=10; the slot midpoint is x=0; the outer endpoints are x=-14 and x=14. The three constructors differ in which of these dimensions is authored, not in the resulting outline.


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
| width | Scalar | mm | Required | Positive full slot width.  |

**Returns:** SlotCenterToCenter2D. One closed native profile.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/center_to_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/center_to_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/center_to_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.slot-center-to-center/1.json)

### SlotOverall2D {#primitives2d-slot-overall}

The two points are the overall axial endpoints; overall length must exceed width. Width is the full cap diameter. Fixed endpoints may have arbitrary direction; symbolic endpoints are limited to a shared horizontal or vertical axis. The native sketch preserves the intended length, center and width during edits. Use the existing Shape2D and Sketch workflows.

Equivalent straight-slot definitions (width 8 mm, total length 28 mm, cap radius 4 mm): SlotCenterPoint2D((0, 0), (10, 0), 8); SlotCenterToCenter2D((-10, 0), (10, 0), 8); SlotOverall2D((-14, 0), (14, 0), 8). The cap centers are at x=-10 and x=10; the slot midpoint is x=0; the outer endpoints are x=-14 and x=14. The three constructors differ in which of these dimensions is authored, not in the resulting outline.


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
| width | Scalar | mm | Required | Positive full slot width.  |

**Returns:** SlotOverall2D. One closed native profile.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/overall_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/overall_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/overall_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.slot-overall/1.json)

### Start {#primitives2d-start}

Set the initial point; its radius rounds the final-to-first transition. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Start(x, y, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| x | Scalar | — | Required | Local X coordinate.  |
| y | Scalar | — | Required | Local Y coordinate.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Start. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.start/1.json)

### Text2D {#primitives2d-text}

Use one text entity in an attached face sketch for finite engraving or raised text. Height is capital height in mm and move offsets the baseline. Preserves native counters. Standalone multi-body extrusion is deferred (#298).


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
| font | str | — | DejaVu Sans Bold | Installed native font family.  |

**Returns:** Text2D. The authored sketch entity.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/text2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/text2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/text2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.text/1.json)

### Up {#primitives2d-up}

Draw a positive-length line up along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.


```python
Up(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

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
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Up. The authored path element.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives2d.up/1.json)

## Shape 2D

### copy {#shape2d-copy}

Creates a new independent authored contour, preserving semantic names, exact arcs, corner radii and symbolic dimensions. Inside an active Sketch, the result is registered as a distinct entity; later movement or reflection of either handle does not change the other. Outside a Sketch, returns a separate planar value. A closed or foreign Sketch cannot be modified.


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

**Returns:** Contour2D. New independent Polygon2D or Path2D handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/shape2d.copy/1.json)

### mirror {#shape2d-mirror}

Available on Polygon2D and Path2D. Axis.X reflects Y and Axis.Y reflects X across the respective local origin line. In an active Sketch this changes only the receiver; outside a Sketch it returns a new value. Use copy() first to keep the original unchanged. Unlike sketch.mirror(), this is not a native associative mirror pattern. Shared symbolic dimensions remain editable; exact arcs, radii and names are preserved.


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

**Returns:** Contour2D. The same active sketch handle or a new standalone value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/shape2d.mirror/1.json)

## Shape 2D / Named Geometry

### segments {#shape2d-named-geometry-segments}

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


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

**Returns:** NamedReferences&#91;SegmentReference&#93;. Named read-only collection of authored references.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/shape2d.named-geometry.segments/1.json)

### vertices {#shape2d-named-geometry-vertices}

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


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

**Returns:** NamedReferences&#91;VertexReference&#93;. Named read-only collection of authored references.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/shape2d.named-geometry.vertices/1.json)

## Primitives 3D

### Box {#primitives3d-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The default origin is the center; Anchor selects min/mid/max on each axis. Dimensions must be finite and strictly positive. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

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

**Parametric bottom anchor (consumer regression)**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.box/3.json)

### Cone {#primitives3d-cone}

A native cone or frustum. Equal base and top diameters are allowed; either may be wider. The anchor selects the oriented Cartesian bounds, not the axial midpoint. The base diameter and height must be positive. Parameter edits that change an apex into a planar face are not yet qualified. Literal and symbolic dimensions retain the anchor during parameter edits. Relative datum attachment is not yet qualified for this primitive. Supply exactly one of d and r for the base; supply at most one of top_d and top_r for the top. Either top measure may be mixed with either base measure. Omission of both top measures gives an apex. Explicit zero is valid, including top_r=0. Radius-to-diameter conversion retains symbolic dependencies.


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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cone/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cone/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cone/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cone/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cone/2.json)

### CounterboreHole {#primitives3d-counterbore-hole}

Create a cylindrical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)
```

**Usage**

Drill the named plate.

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
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_counterbore**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_counterbore/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_counterbore/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_counterbore/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.counterbore-hole/1.json)

### CountersinkHole {#primitives3d-countersink-hole}

Create a conical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)
```

**Usage**

Drill the named plate.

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
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_countersink**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_countersink/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_countersink/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_countersink/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.countersink-hole/1.json)

### Cylinder {#primitives3d-cylinder}

Create a cylinder centered on its local XYZ origin. The height is along its axis, not necessarily Z. Supply exactly one of d (diameter) or r (radius); both are equivalent size specifications. Axis.X, Axis.Y and Axis.Z select principal directions; Vector(x, y, z) selects an arbitrary direction.

A Vector contains Cartesian components, not angles. Its magnitude does not affect the cylinder height; a zero vector is not a valid axis. Uppercase string tokens X, Y and Z retain production Forge compatibility. Anchor selects the oriented XYZ bounds datum. Angle constructors are deferred. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum after applying the axis direction.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/8.json)
- [Example 9 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.cylinder/9.json)

### Hole {#primitives3d-hole}

Create a simple blind or through-all hole. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)
```

**Usage**

Drill the named plate.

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
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_simple**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole/1.json)

### at {#primitives3d-hole-at}

Return a placed hole operation at the XYZ point in receiver-owner coordinates. The point must lie on the actual receiving surface. When direction is omitted, the CAD backend resolves the inward surface normal. Native through-all depth starts at this entry. Initial inferred-direction execution requires one actual planar face interior. Missing or ambiguous edge/corner entries fail explicitly. Native saved-design edits retain original coordinate expressions; Forge's initial query guard is not rerun by independent CAD edits.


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

**Returns:** PlacedHole. Placed operation; apply it using + to a Shape.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-at/1.json)

### Composition {#primitives3d-hole-compose}

Compose two placed holes into an ordered, reusable drilling intent. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
a + b
```

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | PlacedHole | — | Required | First placed operation; determines pivot.  |
| b | PlacedHole | — | Required | Next placed operation or composition.  |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-compose/1.json)

### copy {#primitives3d-hole-copy}

Copy the complete ordered drilling intent with independent operation identities. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.copy()
```

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-copy/1.json)

### move {#primitives3d-hole-move}

Translate all entry points relatively without changing drill directions. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.move(x=0, y=0, z=0)
```

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-move/1.json)

### on {#primitives3d-hole-on}

Select the exact receiver's Face, or its unambiguous cardinal datum. Offsets x and y are local to the attached native face sketch. By default drill into the face; an explicit direction is passed to the native single hole. The sketch point follows upstream face and parameter changes. A local TOP datum on a composed receiver selects the unique highest outward planar support in its authored local direction, as observed by the backend. Explicit Face selection still requires a unique normal match. Equal-height highest faces, missing support and different receiver snapshots are rejected. Independent sketches on Plane.XY support local top and bottom after positive or negative extrusion. The selected outward cap determines the inward drilling direction, not the sign of the extrusion. A bottom face has reversed local Y relative to XY; use y=-world_y for a matching point on an unshifted XY extrusion. Other extrusion planes and general rotated local references remain unqualified. Keep the placed Hole in a variable to use it directly as a pattern source.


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
| target | Face &#124; [Reference](geometry/#geometry-reference) | — | Required | Exact receiver face or cardinal datum.  |
| x | Scalar | — | 0 | Face-local X offset in mm.  |
| y | Scalar | — | 0 | Face-local Y offset in mm.  |

**Returns:** PlacedHole. Placed operation; apply it using + to the exact receiver.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_face/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_face/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_face/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-on/2.json)

### at {#primitives3d-hole-placed-at}

Place the first entry at an absolute owner-coordinate point. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.at(x, y, z)
```

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-placed-at/1.json)

### rotate {#primitives3d-hole-rotate}

Rotate all entries and drill directions about the first entry in XYZ order. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)
```

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](geometry/#geometry-axis) &#124; None | — | None | Principal owner axis.  |
| angle | float &#124; None | — | None | Fixed degrees with axis.  |
| x | float &#124; None | — | None | Fixed degrees around owner X.  |
| y | float &#124; None | — | None | Fixed degrees around owner Y.  |
| z | float &#124; None | — | None | Fixed degrees around owner Z.  |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.hole-rotate/1.json)

### OvalTube {#primitives3d-oval-tube}

Compose an exact ellipse extrusion with an inward native shell. Width must exceed depth, and wall must be below the minimum radius of curvature. Use Tube for equal diameters.


```python
OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create a hollow section.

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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Complete examples**

**OvalTube example**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.oval-tube/1.json)

### RectTube {#primitives3d-rect-tube}

Compose one existing solid primitive with a native inward shell, opening both axial ends. Keep the original bounds datum.


```python
RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create a hollow section.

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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Complete examples**

**RectTube example**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.rect-tube/1.json)

### Sphere {#primitives3d-sphere}

Create a sphere centered on the local XYZ origin with a finite positive radius in millimeters. Supply exactly one of legacy radius (positional or keyword), r or d. Sphere(10), Sphere(radius=10), Sphere(r=10) and Sphere(d=20) are equivalent. No change to positional semantics. Anchor selects a bounds datum, which may be outside the curved surface. The sphere has no orientation axis. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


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
| radius | Scalar &#124; None | mm | None | Legacy positional or keyword radius, finite and positive.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to radius and d.  |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to radius and r.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.sphere/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.sphere/4.json)

### TaperedBox {#primitives3d-tapered-box}

The transition is measured from the bottom. The inset is the inward offset of each side at the top. Compose a straight extrusion and a native tapered extrusion joined to the exact lower body.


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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape. One editable native solid.

**Complete examples**

**TaperedBox example**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/tapered_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/tapered_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/tapered_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.tapered-box/1.json)

### ThreadedHole {#primitives3d-threaded-hole}

Create a native tapped hole; cosmetic unless modeled. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair, or omit both for the standard drill. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)
```

**Usage**

Drill the named plate.

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thread | str | — | Required | Native standard designation.  |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |
| hand | Literal&#91;'right', 'left'&#93; | — | right | Thread handedness.  |
| thread_depth | Scalar &#124; None | — | None | Optional independent thread depth in mm.  |
| modeled | bool | — | False | Cut a physical thread groove.  |
| ease_out | Scalar &#124; Literal&#91;'standard', 'short'&#93; &#124; None | — | None | Modeled groove runout length or standard option.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_threaded**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_threaded/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_threaded/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/hole_threaded/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.threaded-hole/1.json)

### Torus {#primitives3d-torus}

A native ring torus around Z. Both dimensions are radii, with 0 &lt; minor &lt; major. Use rotate to change orientation. The anchor selects the Cartesian bounds. Literal and symbolic dimensions retain the anchor during parameter edits. Relative datum attachment is not yet qualified for this primitive.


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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/torus/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/torus/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/torus/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.torus/1.json)

### Tube {#primitives3d-tube}

Compose one existing solid primitive with a native inward shell, opening both axial ends. Keep the original bounds datum.


```python
Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)
```

**Usage**

Create a hollow section.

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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Complete examples**

**Tube example**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/primitives3d.tube/1.json)

## Sketch

### chain {#sketch-chain}

Only one standalone unmixed sketch chain; no explicit origin or rotation. Start inside the Sketch context.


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

**Returns:** SketchChain. The authored SketchChain result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.chain/1.json)

### finish {#sketch-chain-finish}

Complete inside the active Sketch context. The first and last points must differ; no closing segment is inserted.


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

**Returns:** OpenSketchChain. The authored OpenSketchChain result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.chain-finish/1.json)

### line_to {#sketch-chain-line-to}

Preserve the authored absolute endpoint. The segment begins at the preceding endpoint.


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

**Returns:** SketchChain. The authored SketchChain result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.chain-line-to/1.json)

### tangent_arc_to {#sketch-chain-tangent-arc-to}

The preceding segment must be straight. The endpoint must be fixed numeric geometry; the arc starts at the preceding line endpoint.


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

**Returns:** SketchChain. The authored SketchChain result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.chain-tangent-arc-to/1.json)

### circular_pattern {#sketch-circular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. The original is included. Full rotations divide the angle by count; partial rotations divide it by count minus one. Center is fixed XY.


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
| count | Scalar | — | Required | Original-inclusive count.  |
| center | tuple&#91;float, float&#93; &#124; None | — | None | Fixed local center; omitted means origin.  |
| angle | Scalar | — | 360 | Signed angular extent in degrees.  |
| alignment | str | — | start | Source alignment.  |
| reversed | bool | — | False | Reverse direction.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.circular-pattern/1.json)

### exclude {#sketch-exclude}

Select exact normal disk regions from a rectangular single-circle grid. Indices are zero-based in the initial grid along authored directions. This selects fixed native curve identities, not pattern suppression. Newly generated positions are not added after edits. Deleting selected curves can invalidate the extrusion.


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

**Returns:** SketchProfileSelection. Owner-local profile selection for Sketch.extrude.

**Complete examples**

**profile_grid_exclude**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/profile_grid_exclude/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/profile_grid_exclude/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/profile_grid_exclude/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.exclude/1.json)

### line {#sketch-line}

Reuse the open chain lifecycle. Finish inside the standalone Sketch context and consume the exact completed sketch in a native fold.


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

**Returns:** OpenSketchChain. The exact finished owner-local line.

**Complete examples**

**Native fold**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.line/1.json)

### linear_pattern {#sketch-linear-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Count includes the original. Count and pitch may be symbolic. Direction is local to the sketch, independent of its world plane. Axis.X and Axis.Y are principal directions; Vector(x, y, 0) permits arbitrary nonzero in-plane directions. Alignment locates the original. For a two-direction grid use rectangular_pattern instead.


```python
sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False)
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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) | — | Axis.X | Local in-plane direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse the row direction.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.linear-pattern/1.json)

### mirror {#sketch-mirror}

Creates constrained copies across local Axis.X or Axis.Y. Source geometry and generated curves remain distinct. The returned handle refers only to the reflected copies; a linear, rectangular or circular pattern handle includes its original source. Mirroring an earlier mirror therefore does not mirror the earlier original again. Native chained operations bind initial observed curve identities; newly added instances after count edits are not implied.


```python
sketch.mirror(source, axis)
```

**Usage**

Mirror sketch curves with native symmetry constraints.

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

**Returns:** SketchPattern. Owner-local reflected copies for later sketch operations.

**Complete examples**

**Mirror sketch curves with native symmetry constraints.**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.mirror/1.json)

### rectangular_pattern {#sketch-rectangular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Count=(nx, ny) follows local X/Y of the existing Sketch plane. Counts include the original and may be symbolic. A scalar spacing uses the same pitch in both directions; spacing=(dx, dy) sets unequal pitches. Alignment and reversal accept a shared value or an X/Y pair. For one direction use linear_pattern. Later operations bind initial curves. suppress omits selected generated circle instances via construction geometry. Initial zero-based indices increase along the authored local directions. Surviving instances retain construction across native edits. Deleted and recreated instances lose suppression. Seed suppression and chaining a suppressed grid are rejected. This is not a dynamic complement.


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
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Original-inclusive counts along local X and Y.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared pitch or X/Y pitches in mm.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Shared or X/Y original alignment.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Shared or X/Y reversal.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial generated circle positions to suppress.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.rectangular-pattern/1.json)

### select {#sketch-select}

Select exact normal disk regions from a rectangular single-circle grid. Indices are zero-based in the initial grid along authored directions. This selects fixed native curve identities, not pattern suppression. Newly generated positions are not added after edits. Deleting selected curves can invalidate the extrusion.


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

**Returns:** SketchProfileSelection. Owner-local profile selection for Sketch.extrude.

**Complete examples**

**profile_grid_select**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/profile_grid_select/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/profile_grid_select/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/profile_grid_select/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.select/1.json)

### Sketch {#sketch-sketch}

Collect ordered 2D geometry on a named plane. Sketch coordinates are local to the selected plane. A cardinal Shape datum supplies a construction frame; Shape.face(Faces.TOP) supplies an actual native support. Face sketch coordinates use the native attachment frame. No implicit modification or Boolean. For finite standard-plane extrusions, the normal-axis cap datums retain the authored scalar extent: XY top/bottom, XZ front/back, YZ right/left. A historical cap remains owned by the original extrusion when a later finite join or cut modifies the exact same material history. It does not select a current outer face. Single unpatterned rectangle, rounded rectangle and circle extrusions also retain exact side extrema. Literal rigid rotation carries the authored cardinal frame with the body. For extrusion-derived unions of supported operands with matching support normals, the current datum uses the exact symbolic outer support of both operands. Arbitrary contour sides, symbolic angular bases and general cut extrema remain unsupported. Entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced. Standard-plane offset follows the right-handed normal (XZ normal is -Y). Explicit origin is an owner-local XYZ length tuple; rotation is a fixed XYZ degree tuple applied X then Y then Z about that origin. Both require a standard plane and zero offset. Explicit frames are supported for sketch and finite extrusion; revolve, loft and path patterns are deferred.


```python
Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)
```

**Usage**

Author one plate sketch.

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
| plane | [Plane](geometry/#geometry-plane) &#124; [Reference](geometry/#geometry-reference) &#124; Face | — | Plane.XY | Named plane, datum or native face reference.  |
| offset | Scalar | mm | 0 | Signed standard-plane normal displacement.  |
| origin | tuple&#91;Scalar, Scalar, Scalar&#93; &#124; None | mm | None | Explicit owner-local XYZ coordinates.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | deg | None | Fixed owner-axis XYZ rotation.  |

**Returns:** Sketch. The authored object.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/sketch.sketch/3.json)

## Components

### align {#components-align-component}

Translate the receiving occurrence only along the target normal. Retain its orientation and tangential coordinates. The child datum must belong to this exact receiving root, and the support must be another root in the active owner. A nested named group can expose a member datum using child().datum(). Editable translation uses the bounded first-placement contract.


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

**Returns:** Component. The same placed occurrence handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.align-component/1.json)

### align {#components-align-occurrence}

Translate the receiving occurrence only along the target normal. Retain its orientation and tangential coordinates. The child datum must belong to this exact receiving root, and the support must be another root in the active owner. A nested named group can expose a member datum using child().datum(). Editable translation uses the bounded first-placement contract.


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

**Returns:** Occurrence. The same placed occurrence handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.align-occurrence/1.json)

### Assembly {#components-assembly}

Collect only component occurrences and nested assemblies in a named owner. No implicit material union or mechanical joint is created. Named assemblies use existing component placement and linked-copy behavior. Adding sibling components or assemblies produces an unnamed selection; addition chains do not introduce a native folder for each operator. Name a reusable assembly through an explicit scope or the assembly decorator before moving or copying the whole group.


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

**Returns:** Assembly. Named assembly owner.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_context/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.assembly/1.json)

### assembly {#components-assembly-decorator}

Decorate a class with build() that authors local component occurrences. Return None, a single local member, or the complete local composition. The named assembly is a reusable hierarchy boundary. It can contain other named assemblies, and it does not create mechanical joints automatically. Explicit selected local and imported factories share component parameter binding; child defaults stay fixed unless explicitly published. The callable factory also exposes instance() for reusable definitions and immutable with_material()/with_appearance() variants. Each instance starts at identity; copy() retains its source pose. Reuse is local to the authored owner. Presentation defaults do not override independently owned child geometry.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.assembly-decorator/1.json)

### at {#components-at-component}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same placement handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.at-component/1.json)

### at {#components-at-occurrence}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same placement handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.at-occurrence/1.json)

### child {#components-child-component}

Return a read-only child path reference. Ambiguous or absent names fail. Native names and IDs are not used; no model mutation is performed.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.child-component/1.json)

### child {#components-child-occurrence}

Return a read-only child path reference. Ambiguous or absent names fail. Native names and IDs are not used; no model mutation is performed.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.child-occurrence/1.json)

### child {#components-child-reference}

Return a read-only child path reference. Ambiguous or absent names fail. Native names and IDs are not used; no model mutation is performed.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.child-reference/1.json)

### Component {#components-component}

Collect local solids and child components without implicit Boolean union. Independent native sheet roots may coexist with ordinary solids in one component; each sheet retains its own rule, history and flat pattern. One initial occurrence is created at identity placement. The optional occurrence_name is a semantic label; grounding is deferred. Optional material and appearance are defaults for directly owned final bodies.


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
| material | MaterialIR &#124; None | — | None | Optional immutable Material value.  |
| appearance | str &#124; None | — | None | Optional explicit RGB default.  |

**Returns:** Component. The authored component definition.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.component/1.json)

### Composition {#components-compose}

Component, Occurrence and named Assembly members may be composed in their common owner. A chain of unnamed sums stays flat; named assembly boundaries remain nested. Authored copy and placement order is preserved. Raw Shapes use the separate Boolean addition operation.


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

**Returns:** Assembly. Unnamed assembly selection, not a native group or joint.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.compose/1.json)

### configure {#components-configure}

Configure editable parameters and named history features on a completed final component. Linked occurrences share definition history.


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
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Exact parameter and feature handles.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Ordered row values.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox overrides.  |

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.configure/1.json)

### copy {#components-copy}

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Subsequent placement changes are independent. The label is not a native rename.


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
| name | str &#124; None | — | None | Optional unique semantic occurrence name.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.copy/1.json)

### copy {#components-copy-occurrence}

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Subsequent placement changes are independent. The label is not a native rename.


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
| name | str &#124; None | — | None | Optional unique semantic occurrence name.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.copy-occurrence/1.json)

### datum {#components-datum-child}

Select an authored cardinal reference using Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK. A single final body is unambiguous; body= names a final local body when there is more than one. The reference preserves the exact occurrence path, not a native body name or guessed bounding box.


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
| anchor | [Anchor](geometry/#geometry-anchor) | — | Required | Cardinal selector on the authored body.  |
| body | str &#124; None | — | None | Exact local body name when needed.  |

**Returns:** OccurrenceDatum. Exact authored datum with semantic occurrence path.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.datum-child/1.json)

### datum {#components-datum-component}

Select an authored cardinal reference using Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK. A single final body is unambiguous; body= names a final local body when there is more than one. The reference preserves the exact occurrence path, not a native body name or guessed bounding box.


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
| anchor | [Anchor](geometry/#geometry-anchor) | — | Required | Cardinal selector on the authored body.  |
| body | str &#124; None | — | None | Exact local body name when needed.  |

**Returns:** OccurrenceDatum. Exact authored datum with semantic occurrence path.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.datum-component/1.json)

### datum {#components-datum-occurrence}

Select an authored cardinal reference using Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK. A single final body is unambiguous; body= names a final local body when there is more than one. The reference preserves the exact occurrence path, not a native body name or guessed bounding box.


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
| anchor | [Anchor](geometry/#geometry-anchor) | — | Required | Cardinal selector on the authored body.  |
| body | str &#124; None | — | None | Exact local body name when needed.  |

**Returns:** OccurrenceDatum. Exact authored datum with semantic occurrence path.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.datum-occurrence/1.json)

### component {#components-decorator}

Decorate a class with build(). Calling the decorated class authors a fresh Component. Return None for independent roots or the single locally authored final Shape. An explicitly selected model = Plate(...) root exposes reachable public numeric constructor arguments or plain class fields, including when Plate is imported using from module import Plate or import module followed by model = module.Plate() (including import aliases). The same root binding applies through with_material and with_appearance chains. Helper and child calls outside the selected root keep numeric inputs fixed; existing symbolic inputs stay symbolic. Inherited class fields are resolved without changing the class. Explicit Parameter inputs can publish independent child dimensions. Ordinary Python Enum members are create-time choices, including IntEnum. Defaults, overrides and constructors preserve member identity. Only the selected branch authors features; no native enum parameter is created. Optional decorator name sets the definition name; invocation name sets the occurrence label. The decorated callable also exposes instance(), with_material(Material), and with_appearance(color). Repeated instance() calls with compatible arguments and presentation in one authoring owner share one definition; every fresh occurrence starts at identity. copy() instead inherits the source pose. Ordinary Part() calls remain independent definitions. Literal types, defaults, immutable tuples, enums and symbolic binding identities are significant; mutable/custom arguments and variadic constructors are not reusable instance inputs. Explicit model = Part.instance(...) (also imported or variant roots) retains editable parameter binding. A selected standalone editable root is authored independently of any earlier fixed instance. Factory presentation methods return new callable variants without building geometry or mutating the original. Factory colors accept opaque #RRGGBB and Red/Blue (case-insensitive). Completed Component methods retain their original pre-exposure behavior. Separate presentation variants are separate definitions.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.decorator/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.decorator/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.decorator/3.json)

### DrawingDimension {#components-drawing-dimension}

Construct an immutable drawing dimension presentation value.


```python
DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| kind | str | — | Required | Drawing kind.  |
| a | XYZ &#124; None | — | None | First model-space pick.  |
| b | XYZ &#124; None | — | None | Second model-space pick.  |
| edge | XYZ &#124; None | — | None | Circular model-space edge pick.  |
| direction | str | — | aligned | Dimension orientation.  |
| diameter | bool &#124; None | — | None | Drawing diameter.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-dimension/1.json)

### faces {#components-drawing-faces}

Declare a native associative faces dimension from model-space picks.


```python
DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| a | XYZ | — | Required | First model-space pick.  |
| b | XYZ | — | Required | Second model-space pick.  |
| direction | str | — | aligned | Dimension orientation.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-faces/1.json)

### linear {#components-drawing-linear}

Declare a native associative linear dimension from model-space picks.


```python
DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| a | XYZ | — | Required | First model-space pick.  |
| b | XYZ | — | Required | Second model-space pick.  |
| direction | str | — | aligned | Dimension orientation.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-linear/1.json)

### DrawingNote {#components-drawing-note}

Construct an immutable drawing note presentation value.


```python
DrawingNote(content, at, cap_mm=3.5, align='left')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| content | str | — | Required | Drawing content.  |
| at | XY | — | Required | Paper coordinate in millimeters.  |
| cap_mm | float | — | 3.5 | Drawing cap mm.  |
| align | str | — | left | Drawing align.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-note/1.json)

### radial {#components-drawing-radial}

Declare a native associative radial dimension from model-space picks.


```python
DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Drawing view.  |
| edge | XYZ | — | Required | Circular model-space edge pick.  |
| diameter | bool &#124; None | — | None | Drawing diameter.  |
| offset_mm | float | — | 10 | Drawing offset mm.  |
| override_text | str &#124; None | — | None | Drawing override text.  |
| decimals | int | — | 2 | Drawing decimals.  |
| line_through_mm | XY &#124; None | — | None | Drawing line through mm.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-radial/1.json)

### DrawingRevision {#components-drawing-revision}

Construct an immutable drawing revision presentation value.


```python
DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| revision | str &#124; None | — | None | Drawing revision.  |
| description | str &#124; None | — | None | Drawing description.  |
| designer | str &#124; None | — | None | Drawing designer.  |
| checker | str &#124; None | — | None | Drawing checker.  |
| date | str &#124; None | — | None | Drawing date.  |
| hidden | bool | — | False | Drawing hidden.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-revision/1.json)

### DrawingView {#components-drawing-view}

Construct an immutable drawing view presentation value.


```python
DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| at | XY &#124; None | — | None | Paper coordinate in millimeters.  |
| scale | str &#124; None | — | None | Paper to model scale.  |
| visual_style | str &#124; None | — | None | Drawing visual style.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.drawing-view/1.json)

### feature {#components-feature-component}

Read-only semantic reference to an exact local history cut. Linked occurrences share the same definition feature.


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
| name | str | — | Required | Exact local authored feature name.  |

**Returns:** Feature. Exact named history reference.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.feature-component/1.json)

### feature {#components-feature-occurrence}

Read-only semantic reference to an exact local history cut. Linked occurrences share the same definition feature.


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
| name | str | — | Required | Exact local authored feature name.  |

**Returns:** Feature. Exact named history reference.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.feature-occurrence/1.json)

### feature {#components-feature-reference}

Read-only semantic reference to an exact local history cut. Linked occurrences share the same definition feature.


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
| name | str | — | Required | Exact local authored feature name.  |

**Returns:** Feature. Exact named history reference.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.feature-reference/1.json)

### Material {#components-material}

Create a reusable design-owned material value without publishing a CAD parameter or creating native geometry. Use a distinct authored name, not the name of a built-in native material.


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
| name | str | — | Required | Design-owned material name.  |
| density_g_cm3 | float | — | Required | Density in g/cm³.  |
| color | str &#124; None | — | None | Optional opaque RGB default.  |

**Returns:** MaterialIR. Immutable material value for reuse by component definitions.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.material/1.json)

### move {#components-move-component}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |

**Returns:** Component. The same placement handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.move-component/1.json)

### move {#components-move-occurrence}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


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
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |

**Returns:** Occurrence. The same placement handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.move-occurrence/1.json)

### on {#components-on-component}

Place the receiver's local bottom on the target datum, with optional offsets in the target tangent plane. A named assembly may supply an explicit member bottom datum using child=. The operation changes placement only; no native joint or material union is created. Editable translation uses the bounded first-placement contract.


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

**Returns:** Component. The same placed occurrence handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.on-component/1.json)

### on {#components-on-occurrence}

Place the receiver's local bottom on the target datum, with optional offsets in the target tangent plane. A named assembly may supply an explicit member bottom datum using child=. The operation changes placement only; no native joint or material union is created. Editable translation uses the bounded first-placement contract.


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

**Returns:** Occurrence. The same placed occurrence handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.on-occurrence/1.json)

### rotate {#components-rotate-component}

Rotate about its own origin in parent X, Y, Z order, in degrees. Use either a principal Axis and its angle, or keyword-only XYZ degrees. The two forms are equivalent; do not combine them. The component definition remains unchanged; returns the same handle. Unlike Shape.rotate, this changes placement, not body geometry.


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

**Returns:** Component. The same placement handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.rotate-component/1.json)

### rotate {#components-rotate-occurrence}

Rotate about its own origin in parent X, Y, Z order, in degrees. Use either a principal Axis and its angle, or keyword-only XYZ degrees. The two forms are equivalent; do not combine them. The component definition remains unchanged; returns the same handle. Unlike Shape.rotate, this changes placement, not body geometry.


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

**Returns:** Occurrence. The same placement handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.rotate-occurrence/1.json)

### set {#components-set}

Apply one final-model batch after geometry has been constructed. Numeric values use declared units; symbolic values retain native dependencies. The source construction values remain intact.


```python
component.set(**changes)
```

**Usage**

Construct at 250 mm, then change the same native input.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/model_set_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/model_set_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/model_set_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.set/1.json)

### with_appearance {#components-with-appearance}

Set before exposing the definition. Explicit body appearance overrides the default color. Density and mass remain unchanged.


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

**Returns:** Component. The same component handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.with-appearance/1.json)

### with_drawing {#components-with-drawing}

Declare a drawing on a completed final occurrence. Execute geometry first, then explicitly create the sheet using Forge.create_drawings(model).


```python
component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence &#124; None | — | None | Exact final root occurrence.  |
| name | str &#124; None | — | None | Drawing name.  |
| template | str | — | iso-a4-part | Drawing template.  |
| sheet_name | str | — | Sheet 1 | Drawing sheet name.  |
| scale | str &#124; None | — | None | Paper to model scale.  |
| gap_mm | float | — | 20 | Drawing gap mm.  |
| views | dict&#91;str, DrawingView&#93; &#124; None | — | None | Drawing views.  |
| properties | dict&#91;str, str&#93; &#124; None | — | None | Drawing properties.  |
| title_block | dict&#91;str, str &#124; None&#93; &#124; None | — | None | Drawing title block.  |
| title_block_style | str &#124; None | — | None | Drawing title block style.  |
| revision | DrawingRevision &#124; None | — | None | Drawing revision.  |
| notes | Iterable&#91;DrawingNote&#93; &#124; None | — | None | Drawing notes.  |
| dimensions | Iterable&#91;DrawingDimension&#93; &#124; None | — | None | Drawing dimensions.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for the drawing; None preserves the template setting.  |

**Returns:** Component. The Component value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.with-drawing/1.json)

### with_material {#components-with-material}

Set after build and before copying, placing or exposing the component. Explicit body material takes precedence. Nested definitions remain independent.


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

**Returns:** Component. The same component handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/components.with-material/1.json)

## Features

### Boss {#features-boss}

Target-dependent native feature. Apply a placed feature with + to one receiving body. Absolute support position is literal; dimensions may be symbolic. Use on() for a Boss on the explicit shell inner bottom with literal owner XY coordinates.


```python
Boss(*, d, h, hole_d=None, direction=None)
```

**Usage**

Create a native screw boss.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | d.  |
| h | Scalar | — | Required | h.  |
| hole_d | Scalar &#124; None | — | None | hole d.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native screw boss.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.boss/1.json)

### chamfer {#features-chamfer}

Uses the same semantic owner-local selection as fillet. distance2 specifies a second adjacent-face setback. The neutral flip intent is retained but SolidCraft 0.50.0 rejects flip=True pending native orientation qualification (#184). Exact edges by default; opt in to native tangent propagation with tangent_chain=True.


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
| flip | bool | — | False | Request reversed setback order; not yet qualified on SolidCraft 0.50.0.  |
| edges | [Edges](geometry/#geometry-edges) &#124; [Anchor](geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include native tangent continuations of selected edges.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.chamfer/2.json)

### contour_flange {#features-contour-flange}

Consume the exact completed open chain after leaving the Sketch context. One standalone sheet root; explicit named rule. No ordinary extrusion fallback.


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

**Returns:** Shape. The authored Shape result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.contour-flange/1.json)

### extrude {#features-extrude}

Create a solid Shape from the original planar intent. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. No public coordinate-based region pick. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.


```python
profile.extrude(distance, *, dir=None, name=None, taper_deg=0)
```

**Usage**

Extrude the source into a solid.

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

**Complete examples**

**extrude_positive**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**extrude_negative**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

**extrude_symmetric**

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

**extrude_interval**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

**extrude_cut**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

**extrude_union**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

**extrude_intersection**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude/8.json)

### extrude {#features-extrude-sketch}

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact support body; no independent infinite solid. Explicit Face support remains unchanged. The bounded cardinal datum path preserves its authored frame, with native face history when equivalent or an associative explicit datum plane when qualified. See the Step0073 design log. Finite joins and cuts on a supported extrusion's historical datum use its original associative frame and the current exact material receiver. Exact simple-profile side datums, literal rotation and bounded union supports follow the Sketch contract. This is distinct from through-all. General cut/intersection extrema and arbitrary contour-side support are not inferred from initial native geometry. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. Explicit profiles select the closed material region containing each local XY point; a point is not a radius or a selection area. Nested boundaries divide the sketch into distinct regions. In a centered 60 x 40 rectangle with a centered diameter-8 circle, (-20, 0) selects the outer region (plate with hole), (0, 0) selects the disk, and both points select the entire rectangle. Pattern handles select fixed initial grid identities; unlike suppress, they do not change the sketch. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Keep a through-all cut extrusion in a variable, subtract it from its receiver, then pass that exact variable to the body pattern to repeat the native cut. A finite cut can apply multiple independent closed regions from one detached explicit standard-plane sketch directly to the receiver, when the tool is unnamed, unshifted, not copied and has no sketch patterns. Standalone multi-body extrusion, named/copied tools, and split receiver results are not implied by this contract. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)
```

**Usage**

Extrude the source into a solid.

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
| through_all | bool | — | False | Native through cut in exact source subtraction; no distance or dir.  |
| dir | [Direction](geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Exact local XY points or a fixed owner-local grid subset.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. An extrusion Shape or deferred through-all tool.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**extrude_tube**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**extrude_xz**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.extrude-sketch/7.json)

### feature {#features-feature}

A Feature is an optional semantic history label, not a body or a requirement for patterns. Prefer direct applied Hole/cutter references for patterns. This context retains explicit naming for configuration columns. A cut may start suppressed via suppressed=True; native history remains available to restore it. Completed component definitions expose exact named cuts with feature(name). Exactly one cut is permitted.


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
| suppressed | bool | — | False | Initial native suppression state for cuts.  |

**Returns:** Feature. Named history context.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.feature/1.json)

### fillet {#features-fillet}

Select owner-relative vertical, horizontal, parallel or all edges, a cardinal pair, face boundaries or explicit XYZ picks. Curved horizontal membership requires exact native planar evidence. Exact edges by default; opt in to native tangent propagation with tangent_chain=True.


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
| tangent_chain | bool | — | False | Include native tangent continuations of selected edges.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.fillet/3.json)

### flange {#features-flange}

Use fixed XYZ picks on the sheet edges and positive height. Native edge angles must be positive in this qualified backend slice; signed production parity remains under investigation. Unprovided options retain native defaults.


```python
shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)
```

**Usage**

Add an edge flange.

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; | — | Required | Fixed XYZ edge picks.  |
| height | Scalar | mm | Required | Positive flange height.  |
| angle | Scalar | deg | 90 | Bend angle.  |
| height_from | str &#124; None | — | None | Outer, inner or tangent.  |
| position | str &#124; None | — | None | Inside, outside, middle, material_outside or tangent.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its native edge flange history.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.flange/1.json)

### fold {#features-fold}

Consume a completed standalone Sketch.line or two fixed XY/XYZ points. Retain the native sheet rule and exact source body; angle is editable. Each sheet retains its own linear history, including direct flat cuts with independent linear sketch patterns or the existing rectangular feature pattern. General Boolean combinations of sheet bodies remain deferred.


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

**Returns:** Shape. The sheet with its native fold history.

**Complete examples**

**Native fold**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.fold/1.json)

### hem {#features-hem}

Use fixed XYZ edge picks and positive length. The optional gap is twice the inner bend radius; omitted gap retains the native sheet rule default.


```python
shape.hem(*, edges, length, gap=None, flip=False)
```

**Usage**

Hem a native sheet.

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; | — | Required | Fixed XYZ edge picks.  |
| length | Scalar | mm | Required | Positive hem length.  |
| gap | Scalar &#124; None | mm | None | Optional positive gap.  |
| flip | bool | — | False | Reverse hem direction.  |

**Returns:** Shape. The sheet with its native hem history.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.hem/1.json)

### Lip {#features-lip}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Lip(*, width, height)
```

**Usage**

Create a native shell rim lip.

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native shell rim lip.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.lip/1.json)

### Loft {#features-loft}

Pass two distinct completed sketches from the same owner, on parallel principal planes at distinct signed normal offsets. Each must define a single closed region. Authored section order and symbolic offsets remain editable. An unnamed untransformed tool can join or cut an exact receiver using + or -. No rails, open sections or sampled extrusions.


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

**Returns:** Shape. The authored loft shape.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.loft/1.json)

### path_flange {#features-path-flange}

Consume the exact completed owned line-only open Sketch chain. The native backend supports 1 to 64 connected straight lines; arcs are not supported. Omitted radius uses the native sheet rule.


```python
shape.path_flange(*, edge, path, radius=None)
```

**Usage**

Path flange a native sheet.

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

**Returns:** Shape. The sheet with its native path flange history.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.path-flange/1.json)

### perforate {#features-perforate}

The production default annotate operation affects the flat pattern, DXF and reported net material volume, not the physical 3D boundary representation. Native pitch must exceed diameter. Physical model cuts are not exposed by this parity API.


```python
shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')
```

**Usage**

Perforate a native sheet.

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

**Returns:** Shape. The sheet with its native perforate history.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.perforate/1.json)

### at {#features-plastic-at}

Literal XYZ point on the actual receiver surface; dimensions remain editable. For the shell inner-bottom Boss placement, use on().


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
| x | float | — | Required | Support X coordinate in mm.  |
| y | float | — | Required | Support Y coordinate in mm.  |
| z | float | — | Required | Support Z coordinate in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply with +.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.plastic-at/1.json)

### on {#features-plastic-on}

Select the exact receiving shell's Faces.INNER_BOTTOM. Literal X and Y are owner XY coordinates; the native floor height and unique face membership are observed at execution. The native support follows saved shell wall edits. Other faces, features and symbolic position coordinates are outside this contract.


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
| target | Face | — | Required | Exact current receiver's inner-bottom Face.  |
| x | float | — | 0 | Literal owner X in mm.  |
| y | float | — | 0 | Literal owner Y in mm.  |

**Returns:** PlacedPlasticFeature. Placed Boss; apply with + to its exact receiver.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.plastic-on/1.json)

### Rest {#features-rest}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Rest(*, width, height, length=None, along=None, direction=None)
```

**Usage**

Create a native support pad.

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |
| length | Scalar &#124; None | — | None | length.  |
| along | XYZ &#124; None | — | None | along.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native support pad.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.rest/1.json)

### revolve {#features-revolve}

Create an exact native editable solid. A completed standalone Sketch must contain one closed profile. A shifted plane requires an explicit AxisLine with matching symbolic normal coordinate. Positive angle up to 360 degrees; sym splits the total sweep. Apply an unnamed untransformed tool with + or - for one native join or cut on the receiver. The existing pattern source can select a direct applied revolve cut or join.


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

**Returns:** Shape. The authored revolution shape.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.revolve/1.json)

### circular_pattern {#features-shape-circular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole or cut tool as the first argument to repeat that native operation. A named feature context is not required. The source must be in the current Hole/Boolean history; arbitrary modifier, copied-body or multiple-source histories and per-instance suppression are not qualified. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | Scalar | — | Required | Original-inclusive count.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shape-circular-pattern/1.json)

### linear_pattern {#features-shape-linear-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original; one retains the editable native pattern with no additional copies. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole or cut tool as the first argument to repeat that native operation. A named feature context is not required. The source must be in the current Hole/Boolean history; arbitrary modifier, copied-body or multiple-source histories and per-instance suppression are not qualified. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | Scalar | — | Required | Original-inclusive count.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) | — | Axis.X | Owner-local direction.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shape-linear-pattern/2.json)

### path_pattern {#features-shape-path-pattern}

Path must be a completed principal-plane Sketch with one unrounded closed Polygon2D or Path2D contour. Native curves are bound in authored order. Copies keep identical orientation. Count includes the original. Omit source for whole-body copies; pass an exact applied cut in the current Hole/Boolean history to repeat that operation. Arbitrary modifier and multiple-source histories are deferred. Open paths and other orientation modes are deferred. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Native pattern result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shape-path-pattern/1.json)

### rectangular_pattern {#features-shape-rectangular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original; one retains the editable native pattern with no additional copies. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole, cut tool or supported additive tool as the first argument to repeat that native operation. A named feature context is not required. Immediate direct cylinder joins and exact face-attached sketch extrusion joins are qualified; no temporary tool bodies are created. A selected unnamed union of Cylinder and Cone cutters with relative moves is lowered as ordered direct cuts and patterned together, preserving symbolic placement, dimensions, count and pitch. Other composed tools are not qualified. A direct multi-profile cut on an original flat sheet can be repeated before native folding; use one sketch for disjoint physical openings. Legacy cut sources use the existing Hole/Boolean history. New additive sources must be the immediate applied join. Arbitrary intervening modifier, copied-body or independently selected multiple-source histories and per-instance suppression are not qualified. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


```python
shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat an applied native hole directly, without a feature context.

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

Repeat a joined annular sketch extrusion as a native feature.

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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Counts along plane letters.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared or paired pitches.  |
| plane | [Plane](geometry/#geometry-plane) | — | Plane.XY | Owner-local grid plane.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shape-rectangular-pattern/2.json)

### sheet_metal {#features-sheet-metal}

Create a sheet body with its explicit native sheet rule, not an ordinary solid extrusion. Use a completed unrotated and unshifted XY Sketch with one closed profile and no patterns, as a standalone sheet root or an independent local sheet root of a component. A component may own multiple native sheets and ordinary solids. Thickness and bend radius are positive lengths; K-factor is a unitless ratio strictly between zero and one. Rule dimensions preserve editable parameters. Fold and other continuation features are separate capabilities. Standard Hole and CounterboreHole operations and direct finite sketch and cylinder cuts can be applied in the qualified linear sheet history; the native sheet is retained. Independent linear sketch patterns in full-depth XY cuts on the flat blank use the ordinary cut API; each count includes its original. Final body move/rotate is supported in a component, without further forming.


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

**Returns:** Shape. The authored sheet blank.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.sheet-metal/1.json)

### shell {#features-shell}

Remove one or more distinct cardinal faces and retain a constant native inward wall thickness. Openings must resolve to unique actual planar faces.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.shell/1.json)

### SnapFit {#features-snap-fit}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

**Usage**

Create a native cantilever snap fit.

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | length.  |
| thickness | Scalar | — | Required | thickness.  |
| width | Scalar | — | Required | width.  |
| catch_depth | Scalar | — | Required | catch depth.  |
| catch_length | Scalar | — | Required | catch length.  |
| hook | XYZ | — | Required | hook.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native cantilever snap fit.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/features.snap-fit/1.json)

## Transformations

### align {#transformations-align}

Translate only along the target normal. Retain the child's orientation and tangential coordinates. Parallel and antiparallel normals are supported; nonparallel normals and noncardinal references are rejected. The target need not be realized as a body. Symbolic relative reference coordinates are not yet qualified; the backend reports a placement limitation rather than invalid dimensions.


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
| child | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference on this exact child shape.  |

**Returns:** Shape. A newly positioned child, without an implicit Boolean.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/align_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/align_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/align_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_align_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.align/1.json)

### at {#transformations-at}

Place the local origin at the requested XYZ position. For a primitive an explicit anchor selects another bounds datum without changing the local origin. A Boolean result inherits the authored left operand's origin, regardless of the native target body. Composite at emits a body move from that origin; explicit composite anchors are deferred. Unspecified coordinates are zero. Shape-to-shape alignment is deferred. Symbolic coordinates or angles retain native parameter dependencies. Primitive absolute placement (including an explicit alternate anchor) and ordered moves/rotations preserve the authored origin and its dependencies. Numeric-only relative reference frames remain a separate limitation.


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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str &#124; None | — | None | Primitive datum; None uses the inherited local origin.  |

**Returns:** Shape. A positioned shape preserving its local datum.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/absolute_composite/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/absolute_composite/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/absolute_composite/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_absolute_composite/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.at/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.at/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.at/3.json)

### attach {#transformations-attach}

A primitive supplies named local references: origin, center, top, bottom, left, right, front and back. They follow the object's authored orientation and position. Unlike Anchor.BOTTOM, cylinder.bottom remains the original cylinder end when its axis changes.

Attach returns the child with its selected point coincident with the target point, outward normals opposed and X tangents aligned. The inputs are unchanged. Use Boolean operators separately to join or cut. A cutter can use its center to straddle the target surface.

Current proof covers primitives and Cartesian box rotations. References retain immutable owner snapshots in IR. SolidCraft resolves the placement and axis at command generation. Symbolic relative reference coordinates are not yet qualified; valid intent may report a backend translation limitation. Persistent native reference constraints, composite references, custom handles and offsets are not established.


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
| child | [Reference](geometry/#geometry-reference) | — | Required | Named reference on this exact child shape.  |

**Returns:** Shape. A new oriented and positioned child; no implicit Boolean operation.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/attach_side/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/attach_side/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/attach_side/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_attach_side/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.attach/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.attach/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.attach/3.json)

### mirror {#transformations-mirror}

Reflect one body across a plane through its owning component's origin. The source remains in native feature history but not in final geometry. Component and occurrence placements are not reflected.


```python
shape.mirror(plane)
```

**Usage**

Reflect an asymmetric shape across YZ.

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](geometry/#geometry-plane) | — | Required | Owner-local reflection plane. XY XZ or YZ. |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.mirror/1.json)

### move {#transformations-move}

Translate any primitive or composite shape in millimeters. Each offset defaults to zero. The original shape is unchanged.

A primitive move changes initial placement. A nonzero move of a composite preserves an ordered body translation in IR and creates a SolidCraft Move feature after the source operations. Repeated body moves remain separate. A zero move is a no-op. No earlier geometry is rewritten. Symbolic coordinates or angles retain native parameter dependencies. Primitive absolute placement (including an explicit alternate anchor) and ordered moves/rotations preserve the authored origin and its dependencies. Numeric-only relative reference frames remain a separate limitation.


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

**Returns:** Shape. A translated shape preserving the original geometry intent.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/moved_join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/moved_join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/moved_join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_moved_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.move/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.move/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.move/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.move/4.json)

### move {#transformations-move2d}

Move a planar value or an entity inside its owning sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. Symbolic offsets retain their parameter dependencies in sketch coordinates. No solid is produced.


```python
entity.move(x=0, y=0)
```

**Usage**

Author one plate sketch.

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

**Returns:** Shape2D. A new independent value, or the same active sketch entity handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.move2d/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.move2d/2.json)

### on {#transformations-on}

Mate the child's local bottom to the target cardinal datum. Apply x and y along the target's local tangent axes. The child rotates as with attach; no implicit Boolean. Origin and center targets are unsupported. For a composite TOP datum, actual support resolution is deferred to the backend. The bounded native case supports a Cartesian Box or Cylinder on an exact live same-owner receiver, including a join. Other composite references remain unsupported. Symbolic dimensions and offsets are supported in the bounded native Box TOP/BOTTOM case when the exact target is an earlier separate root in the same owner. The native composite TOP path also preserves symbolic dimensions and offsets. Other relative placement paths remain numeric-only and report backend capability limits.


```python
shape.on(target, *, x=0, y=0)
```

**Usage**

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

**Returns:** Shape. A newly positioned child, without an implicit Boolean.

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

**on center**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/on_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/on_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/on_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_on_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.on/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.on/3.json)

### rotate {#transformations-rotate}

Rotate about the Shape's own origin (including its constructor anchor and previous placement), using the owner's X, Y and Z axes in that order. The pivot stays fixed. The returned shape retains its name and native body identity; source history remains intact. Within authoring contexts the new shape replaces the source among final roots. Use either one principal Axis and its angle, or keyword-only XYZ degrees. The two forms are equivalent; do not combine them. Zero angles are a no-op. Chained calls preserve their order. Unlike Component.rotate and Occurrence.rotate, this changes geometry, not occurrence placement. Explicit pivot and rotated face references are deferred. Production Forge uses a different transform API. Symbolic coordinates or angles retain native parameter dependencies. Primitive absolute placement (including an explicit alternate anchor) and ordered moves/rotations preserve the authored origin and its dependencies. Numeric-only relative reference frames remain a separate limitation.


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

**Returns:** Shape. The rotated shape, with its authored origin unchanged.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/rotate_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/rotate_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/rotate_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_rotate_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.rotate/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/transformations.rotate/2.json)

## Body operations

### configure {#body-configure}

One final body, ordered parameter and named Feature columns, rows and independent drives. Numeric cells use declared units; expression text is validated by the native backend. True suppresses a feature. The active row is applied after native geometry is built.


```python
shape.configure(*, active, columns, rows, drives=None)
```

**Usage**

Define a native size table.

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Exact editable model parameters and completed named features.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Ordered row values.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox overrides.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_body/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_body/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/configured_body/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.configure/1.json)

### copy {#body-copy}

Create an independent copy of the exact source body and retain the source in an active authoring context. The new shape can be moved or cut independently. This is not a linked occurrence. Use explicit model selection to keep only the returned copy. Source must be a current body root in its active owner.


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
| name | str &#124; None | — | None | Optional authored copy name.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.copy/1.json)

### face {#body-face}

Return a neutral reference to the exact Shape snapshot, not a native face index or a bounds datum. Resolution requires one planar match in the owning component frame. Ambiguous and missing matches fail. Unlike a local TOP datum (body.top), this selector does not choose the highest of multiple parallel faces. Use as Sketch(plane=plate.face(Faces.TOP)) for exact native attachment. After an inward shell, INNER_* identifies the offset of the original source face, OUTER_* its surviving exterior, and RIM_* the opening rim. These require observed exact native lineage; missing or changed lineage fails rather than falling back to an arbitrary parallel face.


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
| selector | [Faces](geometry/#geometry-faces) | — | Required | Cardinal outward normal or explicit shell-relative lineage.  |

**Returns:** Face. An unresolved native topology reference.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Native planar face selection**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.face/2.json)

### feature_suppress_when {#body-feature-suppress-when}

Pass the exact previously applied cutter or placed Hole, just as for applied feature patterns. No explicit feature context or name is needed. On an ordinary solid, the cut must be the final direct operation and active in the nominal design. On native sheet metal, an ordinary full-depth XY cut on flat stock may precede folds; declare the switch on the completed sheet, including within a reusable component. Initially absent sheet cuts are recorded suppressed at the requested length. One automatic switch per document is supported; linked occurrences share its definition. The threshold is in the existing editable parameter's declared unit. Below it the cut is suppressed; at or above it the same native cut is restored. Keep pattern counts positive. SolidCraft stores complementary native rules and a nominal row; normal edits rebuild without Python replay. Combined with set, the final edit happens after the rules are installed. General configuration combinations and multiple automatic switches remain deferred.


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
| source | Shape &#124; PlacedHole | — | Required | Exact previously applied cutter or placed Hole.  |
| parameter | Parameter | — | Required | Existing editable input.  |
| below | float | — | Required | Threshold in the input's declared unit.  |

**Returns:** Shape. The same final body.

**Complete examples**

**Optional native cut**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/optional_cut_set/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/optional_cut_set/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/optional_cut_set/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.feature-suppress-when/1.json)

### name {#body-name}

Read the explicitly authored body name, or None when no name was provided. Native automatically assigned body identities remain backend-owned.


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

**Returns:** str &#124; None. The authored name, or None.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.name/1.json)

### rename {#body-rename}

Return a new immutable handle with a different name. Within authoring contexts the new handle replaces the source among final roots. Assign the result when using it in subsequent Python expressions.


```python
shape.rename(name)
```

**Usage**

Rename a body and use its new handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.rename/1.json)

### segments {#body-segments}

Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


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

**Returns:** NamedReferences&#91;SegmentReference&#93;. Named read-only collection of authored references.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.segments/1.json)

### set {#body-set}

Apply one final-model batch after geometry has been constructed. Numeric values use declared units; symbolic values retain native dependencies. The source construction values remain intact.


```python
shape.set(**changes)
```

**Usage**

Construct at 250 mm, then change the same native input.

```python
from cbpf import Box

length_mm = 250
model = Box(length_mm, 27, 4)
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Named numeric or symbolic parameter values.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/model_set_literal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/model_set_literal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/model_set_literal/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.set/1.json)

### vertices {#body-vertices}

Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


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

**Returns:** NamedReferences&#91;VertexReference&#93;. Named read-only collection of authored references.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.vertices/1.json)

### with_appearance {#body-with-appearance}

Apply an opaque RGB hex color without modifying physical material or geometry. Apply after geometry; explicit appearance wins over the material default.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.with-appearance/1.json)

### with_material {#body-with-material}

Define a design-owned material with fixed density and optional default color. Apply after geometry. Explicit body appearance overrides the material color.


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
| name | str | — | Required | Design-owned material name.  |
| density_g_cm3 | float | — | Required | Density in g/cm³.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/body.with-material/1.json)

## Booleans

### Addition {#booleans-add}

For two Shapes, + forms a Boolean union, with the same solid semantics as &#124;. For a placed Hole, + applies the native drilling operation to its receiver; this is not a Boolean union. The hole must be placed before application. Placed Boss, Lip, Rest and SnapFit features also apply directly to the receiver. The entire Hole family is documented under Primitives 3D.


```python
a + b
```

**Usage**

Join two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Apply a native hole.

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10)
model = plate + Hole(r=3).on(plate.top)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left solid receiver.  |
| b | Shape &#124; Hole &#124; PlacedHole &#124; PlasticFeature &#124; PlacedPlasticFeature | — | Required | Right solid or placed native feature; an unplaced feature is rejected.  |

**Returns:** Shape. New authored shape retaining the operation history.

**Complete examples**

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Face-attached native hole**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.add/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.add/2.json)

### Cut {#booleans-cut}

Subtract the right shape from the left shape. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.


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
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right solid shape.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.cut/5.json)

### Cut 2D {#booleans-cut2d}

Remove the right planar material from the left. Use independent 2D values, not an active Sketch context. The operands remain unchanged. S11 preserves the authored Boolean tree; native material realization is deferred to S12 extrusion.


```python
a - b
```

**Usage**

Compose independent planar material.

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

**Returns:** Shape2D. An independent planar material expression.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.cut2d/1.json)

### Intersect {#booleans-intersect}

Keep only the geometry shared by both shapes. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.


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
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.intersect/4.json)

### Intersect 2D {#booleans-intersect2d}

Retain the planar material shared by both operands. Use independent 2D values, not an active Sketch context. The operands remain unchanged. S11 preserves the authored Boolean tree; native material realization is deferred to S12 extrusion.


```python
a & b
```

**Usage**

Compose independent planar material.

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

**Returns:** Shape2D. An independent planar material expression.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.intersect2d/1.json)

### Union {#booleans-union}

Use &#124; between two Shapes to form a Boolean union. The result is a new composite Shape; neither original operand is changed. The + operator also joins two Shapes, and additionally applies placed hole primitives. The &#124; operator accepts solid operands only.

Chain multiple unions to build one part. Parentheses specify the composition order. The result can be moved like a primitive.

Composite operands retain their Boolean relationships in the native plan. For a + b + c, create a, then join b, then c. For a + (b + c), create b, join c, then join a. The completed right union is the native target in the latter case; the IR retains the authored operand order.

Current implementation limitation: the S8 Forge SolidCraft backend supports connected unions with one surviving native body. Review of empty and multi-body results is tracked in design issue #44. This is not a group of independent objects or an assembly.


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
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new joined shape preserving operand order and nesting.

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

**Right-nested union followed by a native body move**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.union/5.json)

### Union 2D {#booleans-union2d}

Combine both planar material areas. A contained circle does not create a hole. Use independent 2D values, not an active Sketch context. The operands remain unchanged. S11 preserves the authored Boolean tree; native material realization is deferred to S12 extrusion.


```python
a + b
a | b
```

**Usage**

Compose independent planar material.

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

**Returns:** Shape2D. An independent planar material expression.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/booleans.union2d/1.json)

## Parameters

### half {#parameters-half}

This helper preserves symbolic parameter relationships when the input is symbolic.


```python
half(value)
```

**Usage**

Return half without flattening a dependency.

```python
from cbpf import half, Parameter

width_mm = Parameter("width_mm", 60)
_value = half(width_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/parameters.half/1.json)

### midpoint {#parameters-midpoint}

This helper preserves symbolic parameter relationships when the input is symbolic.


```python
midpoint(a, b)
```

**Usage**

Return the arithmetic mean of two scalars.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/parameters.midpoint/1.json)

### num {#parameters-num}

Use num() for Python control flow or an intentional concrete snapshot. The result is a plain Python number in canonical mm/degrees; it has no symbolic dependency. The input parameter is not modified. A native CAD edit never reruns Python. Forge reports concrete-only or mixed uses. Assign to a leading-underscore or uppercase name to avoid declaring a new, independent automatic parameter. Use an unsuffixed uppercase name or a leading underscore for a plain snapshot; an uppercase name with a dimension suffix binds a new non-editable dimensioned literal in module scope.


```python
num(value)
```

**Usage**

Read the current numeric value explicitly.

```python
from cbpf import num, Parameter

width_mm = Parameter("width_mm", 60)
_value = num(width_mm)
print(_value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar.  |

**Returns:** int &#124; float. Concrete Python numeric value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/parameters.num/1.json)

### Parameter {#parameters-parameter}

Direct public numeric assignments in a model script loaded by Forge become named input parameters. A symbolic right-hand side remains an unnamed expression; assigning an existing Parameter does not create an alias in the native table. Use Parameter explicitly to publish a named dependent expression, or for programmatic construction. Leading underscores suppress automatic publication, not symbolic dependencies. A lowercase name is public; uppercase constants and leading underscores are not automatically published. Only geometry-reachable declarations become native parameters. Direct uppercase numeric module assignments with a recognized length or angle suffix (for example PITCH_MM = 100) retain their unit as non-editable literals, never as native parameters. Suffix matching ignores case; unsuffixed or unitless uppercase constants remain plain Python values. Module constants can be used inside functions and classes; automatic wrapping of local variables and class attributes is not part of this contract. Geometry uses canonical mm and degrees; an explicit display unit or suffix (mm, cm, m, in, ft, deg, rad) is retained in the native parameter table. A numeric declaration uses its declared unit, whereas arithmetic literals in dimensional expressions are canonical mm or degrees. num() returns the canonical value. Unitless scaling factors use an empty unit. A plain Python model function explicitly selected by model = function(...) has its public numeric arguments bound once, including defaults and overrides. Local functions, direct imports, aliases and qualified module calls use the same binding, including supported presentation chains. Forge library primitives retain their existing argument semantics. Symbolic arguments retain their existing identity or expression rather than creating named dependent declarations. Helper calls outside the selected root, local assignments, bare calls and imported module assignments stay ordinary Python; no special import syntax is needed. An explicitly selected local or imported @component class also exposes its public numeric constructor inputs or class fields. Ordinary child calls retain literal defaults and passed symbolic inputs; use an explicit named Parameter for an independent child-local dimension.


```python
Parameter(name, value, *, unit=None)
```

**Usage**

Declare an editable length explicitly.

```python
from cbpf import Box, Parameter

width_mm = Parameter("width_mm", 60)
Box(width_mm, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Public identifier.  |
| value | Scalar | — | Required | Numeric default or symbolic dependency.  |
| unit | str &#124; None | — | None | Explicit unit or infer from suffix and use.  |

**Returns:** Parameter. Named symbolic scalar, not a native geometry object.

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

**Dimensioned constant in native pattern count and spacing**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/stub_parameter_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/parameters.parameter/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/parameters.parameter/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/parameters.parameter/3.json)

## CADMath

### cadmath.abs {#cadmath-abs}

Return the magnitude, preserving the dimensional role. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.abs(value)
```

**Usage**

Return the magnitude, preserving the dimensional role.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", -4)
_result = cadmath.abs(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.abs/1.json)

### cadmath.atan {#cadmath-atan}

Return the inverse tangent of a unitless value in degrees. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.atan(value)
```

**Usage**

Return the inverse tangent of a unitless value in degrees.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.atan(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.atan/1.json)

### cadmath.floor {#cadmath-floor}

Round a unitless value down to an integer. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.floor(value)
```

**Usage**

Round a unitless value down to an integer.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.floor(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.floor/1.json)

### cadmath.max {#cadmath-max}

Return the largest of at least two compatible values. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.max(*values)
```

**Usage**

Return the largest of at least two compatible values.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.max(value, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| values | Scalar | — | Required | At least two compatible scalar inputs.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.max/1.json)

### cadmath.min {#cadmath-min}

Return the smallest of at least two compatible values. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.min(*values)
```

**Usage**

Return the smallest of at least two compatible values.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.min(value, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| values | Scalar | — | Required | At least two compatible scalar inputs.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.min/1.json)

### cadmath.round {#cadmath-round}

Round a unitless value to the nearest integer. Unlike Python's built-in round(), CADMath rounds 2.5 to 3 and -2.5 to -3. This matches the native expression evaluator. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.round(value)
```

**Usage**

Round a unitless value to the nearest integer.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.round(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.round/1.json)

### cadmath.sqrt {#cadmath-sqrt}

Return the square root of a unitless value. Numeric inputs return a number. Symbolic inputs retain an expression tree and native parameter dependencies.


```python
cadmath.sqrt(value)
```

**Usage**

Return the square root of a unitless value.

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.sqrt(value)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| value | Scalar | — | Required | Numeric or symbolic scalar input.  |

**Returns:** Scalar. Numeric value or symbolic scalar expression.

**Complete examples**

**Native mathematical dependencies**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/examples/parameter_math/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/21418f5f5433977f45dc785c005a1b4513c8b684/step0116/api-examples/cadmath.sqrt/1.json)

## Geometry

### Anchor {#geometry-anchor}

**Type:** Enum

Select the minimum, midpoint or maximum of the oriented bounds on each axis. Primitive placement preserves this datum for literal and symbolic dimensions. Associative shape-to-shape references are a separate contract.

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

### Axis {#geometry-axis}

**Type:** Enum

Select the positive Cartesian direction in the applicable frame.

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

### AxisLine {#geometry-axisline}

**Type:** Value object

A fixed direction through a possibly parametric owner-local point.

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

### Direction {#geometry-direction}

**Type:** Enum

Direction of an extrusion relative to the authored sketch normal.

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

Semantic edge selection in the owning component's coordinates.

```python
Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'&#93; |
| `faces` | tuple&#91;Faces, ...&#93; |
| `points` | tuple&#91;tuple&#91;float, float, float&#93;, ...&#93; |
| `direction` | tuple&#91;float, float, float&#93; &#124; None |
| `names` | tuple&#91;str &#124; VertexReference &#124; SegmentReference, ...&#93; |
| `sides` | Literal&#91;'both'&#93; |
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

Normalize an orthogonal two-direction edge selector.

```python
Edges.from_vertices(cls, names: str | VertexReference) -> Edges
```

Select extrusion edges from named theoretical vertices.

```python
Edges.from_profile(cls, names: str | SegmentReference, sides: Literal['both']) -> Edges
```

Select profile boundary edges at the extrusion's extent ends.

```python
Edges.between(cls, first: str | Faces, second: str | Faces, faces: tuple[Faces, Faces] | None) -> Edges
```

Select an exact boundary between named or explicit planar faces.

With faces, the names identify the original receiver and one separately realized join tool. Each cardinal is scoped to its operand in component coordinates, before the tool is consumed.

```python
Edges.at_start(cls, segment: str) -> Edges
```

Select the extrusion edge at the authored segment start vertex.

```python
Edges.at_end(cls, segment: str) -> Edges
```

Select the extrusion edge at the authored segment end vertex.

```python
Edges.from_operation(cls, name: str, faces: tuple[Faces, ...]) -> Edges
```

Select current generated-face boundaries of a named operation.

```python
Edges.constituents() -> tuple[Edges, ...]
```

Return the flat ordered selectors composing this selection.

```python
Edges.to_dict() -> dict[str, object]
```

Retain the semantic selection for inspection.

Select groups relative to the owning component.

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

Select authored extrusion edges by names or typed references.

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

Named selections follow qualified surviving material edges, not arbitrary 3D topology. Unknown or removed names and ambiguous native lineage fail explicitly.

```python
from cbpf import Cylinder, Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body - Cylinder(d=8, h=30).move(30, 20, 7.5)
model = body.fillet(2, edges=Edges.from_vertices("b"))
```

Select the extrusion edge generated by the unique shared vertex of two named profile segments. Segment order is irrelevant; neither name is a wildcard. Actual surviving edge identity is resolved by the backend.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.between("a", "b"))
```

Select the extrusion edge at a directed segment endpoint. Combine selectors with + for one native feature; overlapping selections resolve to one native edge. Exact names only. Fixed point lists are not composable.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.at_start("a") + Edges.at_end("b"))
```

Select generated cap boundaries of a named modifier operation. The body name stays unchanged.

```python
from cbpf import Box, Edges, Faces, FRONT, RIGHT
body = Box(60, 40, 24).chamfer(4, edges=FRONT + RIGHT, name="outer_corner")
model = body.chamfer(0.5, edges=Edges.from_operation("outer_corner", faces=(Faces.TOP,)))
```

Select actual shared edges between a named modifier's generated faces and the surviving side face of an original profile segment. Both operands must resolve on the same material history; stale, colliding or nonadjacent names fail explicitly.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
model = body.chamfer(0.5, edges=Edges.between("bevel", "a"))
```

Select the single outer rear rim edge of an open shell by exact source-face lineage. Both selectors are Faces values; mixing names and Faces is invalid.

```python
from cbpf import Box, Edges, Faces
tray = Box(95, 66, 24).shell(2, open=Faces.TOP)
model = tray.fillet(1, edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP))
```

Select one exact new join edge using the original named receiver and independently realized named tool. The ordered cardinal directions are scoped to the two operands in component coordinates, not to the final composite. Only an uninterrupted ordered join history of separately realized operands is supported; missing, ambiguous or split lineage fails explicitly.

```python
from cbpf import Edges, Faces, Rectangle2D
base = Rectangle2D(10, 10).move(-5, -5).extrude(20, name="Base")
lip = Rectangle2D(6, 3).move(2, -6.5).extrude(16, name="Lip").move(z=2)
model = (base + lip).fillet(0.8, edges=Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK)))
```

### Faces {#geometry-faces}

**Type:** Enum

Select a planar cardinal surface or an explicit source-face lineage after native Shell.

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

Select a right-handed standard sketch frame. Sketch coordinates are local to the plane.

| Member | Value | Meaning |
| --- | --- | --- |
| `Plane.XY` | XY | Local X = world +X; local Y = world +Y; normal = world +Z. |
| `Plane.XZ` | XZ | Local X = world +X; local Y = world +Z; normal = world -Y. |
| `Plane.YZ` | YZ | Local X = world +Y; local Y = world +Z; normal = world +X. |

Use a standard right-handed sketch plane.

```python
from cbpf import Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    pass
```

Right and Up follow the positive named axes, not camera orientation. Positive XZ extrusion runs toward world -Y; use BOTH for symmetric width.

```python
from cbpf import Close, Direction, Path2D, Plane, Right, Sketch, Start, Up
with Sketch(plane=Plane.XZ) as sketch:
    Path2D([Start(0, 0), Right(20), Up(10), Close()])
model = sketch.extrude(8, dir=Direction.BOTH)
```

### Reference {#geometry-reference}

**Type:** Value object

An object-owned named datum; its frame follows the owner snapshot.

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

Resolve an authored extrusion datum with its scalar dependencies.

```python
Reference.orientation_frame() -> Frame
```

Resolve only the orientation of a named datum.

```python
Reference.primitive_datum() -> tuple[ScalarXYZ, Frame] | None
```

Resolve a qualified bare primitive's symbolic cardinal support.

```python
Reference.frame() -> Frame
```

Resolve the point and outward-facing frame from the owner.

```python
Reference.to_dict() -> dict[str, object]
```

Serialize the semantic reference and its immutable owner.

Use object-owned named references without manually constructing them.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Keep a historical base cap for a finite cut after a later join.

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

A finite Cartesian vector retaining its original magnitude.

Components are not angles. A zero vector is valid, but not a direction.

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

