---
title: "Primitives 2D"
---


# Modeling API

Snapshot: **step0028**

Qualified source: `cf7b39eb85d8a7e9fad4e6e83d8e5b1ab9dbe28a`

Qualification: **passed**

## Primitives 2D

### ArcBy {#primitives2d-arc-by}

Define an exact three-point arc with through and end points relative to the arc start.


```python
ArcBy(*, through, end, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
| through | tuple&#91;float, float&#93; | — | Required | Point on arc.  |
| end | tuple&#91;float, float&#93; | — | Required | Arc endpoint.  |
| name | str &#124; None | — | None | Optional semantic arc name.  |

**Returns:** ArcBy. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.arc-by/1.json)

### ArcTo {#primitives2d-arc-to}

Define an exact three-point arc with through and end points absolute in sketch coordinates.


```python
ArcTo(*, through, end, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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
| through | tuple&#91;float, float&#93; | — | Required | Point on arc.  |
| end | tuple&#91;float, float&#93; | — | Required | Arc endpoint.  |
| name | str &#124; None | — | None | Optional semantic arc name.  |

**Returns:** ArcTo. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.arc-to/1.json)

### Circle2D {#primitives2d-circle}

Create a centered circle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Circle2D(*, d)
```

**Usage**

Author one plate sketch.

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | float | mm | Required | Positive diameter.  |

**Returns:** Circle2D. The authored object.

**Complete examples**

**Plate sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.circle/1.json)

### Close {#primitives2d-close}

Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius.


```python
Close(*, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Close. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.close/1.json)

### Down {#primitives2d-down}

Draw a positive-length line down along a local sketch axis.


```python
Down(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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
| distance | float | — | Required | Positive distance in mm.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Down. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.down/1.json)

### Left {#primitives2d-left}

Draw a positive-length line left along a local sketch axis.


```python
Left(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
| distance | float | — | Required | Positive distance in mm.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Left. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.left/1.json)

### LineBy {#primitives2d-line-by}

Draw a straight line by relative displacement.


```python
LineBy(dx, dy, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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
| dx | float | — | Required | Relative X displacement.  |
| dy | float | — | Required | Relative Y displacement.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** LineBy. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.line-by/1.json)

### LineTo {#primitives2d-line-to}

Draw a straight line to an absolute sketch-local endpoint.


```python
LineTo(x, y, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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
| x | float | — | Required | Local X coordinate.  |
| y | float | — | Required | Local Y coordinate.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** LineTo. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.line-to/1.json)

### Path2D {#primitives2d-path}

Create a closed contour from an ordered list of connected Start, line/arc and Close elements.


```python
Path2D(elements)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.path/1.json)

### Polygon2D {#primitives2d-polygon}

Vertices are sketch-local (x, y) or (x, y, radius) tuples. Closure is implicit. A radius rounds the theoretical vertex using a native tangent fillet. Independent radii remain independent dimensions. Each segment and theoretical vertex receives a semantic name. Named tuples label both the vertex and its outgoing edge. Named and unnamed rows may be mixed freely.


```python
Polygon2D(points)
```

**Usage**

Create a polygon and extrude it.

```python
from forge import Polygon2D
model = Polygon2D([("bottom", (0, 0)), (60, 0), (60, 20), (0, 20)]).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| points | Sequence&#91;tuple&#91;float, float&#93; &#124; tuple&#91;float, float, float&#93; &#124; tuple&#91;str, tuple&#91;float, float&#93; &#124; tuple&#91;float, float, float&#93;&#93;&#93; | — | Required | Ordered XY or XY-radius points, optionally named.  |

**Returns:** Polygon2D. The authored closed profile.

**Complete examples**

**Named polygon**

```python
from forge import Polygon2D, Sketch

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
from forge import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.polygon/2.json)

### Rectangle2D {#primitives2d-rectangle}

Create a centered rectangle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Rectangle2D(length, width)
```

**Usage**

Author one plate sketch.

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | float | mm | Required | Positive local X dimension.  |
| width | float | mm | Required | Positive local Y dimension.  |

**Returns:** Rectangle2D. The authored object.

**Complete examples**

**Plate sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.rectangle/1.json)

### Right {#primitives2d-right}

Draw a positive-length line right along a local sketch axis.


```python
Right(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
| distance | float | — | Required | Positive distance in mm.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Right. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.right/1.json)

### segment_names {#primitives2d-segment-names}

Return semantic names in contour order without a backend.


```python
profile.segment_names()
```

**Usage**

Inspect a polygon's authored names.

```python
from forge import Polygon2D
profile = Polygon2D([(0, 0), (10, 0), (0, 10)])
print(profile.segment_names())
model = profile.extrude(5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** tuple&#91;str, ...&#93;. Immutable ordered semantic names.

**Complete examples**

**Named polygon**

```python
from forge import Polygon2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.segment-names/1.json)

### Start {#primitives2d-start}

Set the initial point; its radius rounds the final-to-first transition.


```python
Start(x, y, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
| x | float | — | Required | Local X coordinate.  |
| y | float | — | Required | Local Y coordinate.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Start. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.start/1.json)

### Up {#primitives2d-up}

Draw a positive-length line up along a local sketch axis.


```python
Up(distance, *, radius=None, name=None)
```

**Usage**

Author a connected contour.

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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
| distance | float | — | Required | Positive distance in mm.  |
| radius | float &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Up. The authored path element.

**Complete examples**

**Connected profile**

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.up/1.json)

### vertex_names {#primitives2d-vertex-names}

Return semantic names in contour order without a backend.


```python
profile.vertex_names()
```

**Usage**

Inspect a polygon's authored names.

```python
from forge import Polygon2D
profile = Polygon2D([(0, 0), (10, 0), (0, 10)])
print(profile.vertex_names())
model = profile.extrude(5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** tuple&#91;str, ...&#93;. Immutable ordered semantic names.

**Complete examples**

**Named polygon**

```python
from forge import Polygon2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/950e170ae11ebf0d97a1ac055aa0d60a13fa9aee/step0028/api-examples/primitives2d.vertex-names/1.json)

<span id="primitives2d-move"></span>

[2D transformations](../transformations/#primitives2d-move)

