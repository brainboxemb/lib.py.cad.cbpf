---
title: "Primitives 2D"
---

Create geometry here. For methods on existing objects, see [Shape2D operations](../shape2d/).


## Reference {#modeling-api}

Step: **step0136**

Source revision: `abdc54a59f9f547993c561757684d5685411c2f9`

Qualification: **Candidate — passed; not an accepted release**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Primitives 2D

#### ArcBy {#primitives2d-arc-by}

**Constructor** — Draw a circular arc through relative XY points.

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

**Syntax**

```python
ArcBy(*, through, end, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Relative XY point on the arc in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Relative XY endpoint in mm.  |
| name | str &#124; None | — | None | Optional name of the arc.  |

**Returns:** ArcBy. A path element for use in Path2D.

**Behavior and limitations**

Define a circular arc beginning at the current path point. The through and end arguments are XY offsets from that same starting point, not successive offsets. The three points determine the arc.

For example, from (60, 0), through=(5, 10) and end=(0, 20) define an arc passing through (65, 10) and ending at (60, 20).

Coordinates may contain parameter expressions. The optional name identifies the arc for later geometry selection.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.arc-by/1.json)

{{< /forge-details >}}

#### ArcTo {#primitives2d-arc-to}

**Constructor** — Draw a circular arc through absolute XY points.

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

**Syntax**

```python
ArcTo(*, through, end, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute XY point on the arc in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute XY endpoint in mm.  |
| name | str &#124; None | — | None | Optional name of the arc.  |

**Returns:** ArcTo. A path element for use in Path2D.

**Behavior and limitations**

Define a circular arc beginning at the current path point. The through and end arguments specify absolute XY points in the sketch coordinate system. The three points determine the arc.

For example, from (60, 0), through=(65, 10) and end=(60, 20) define the arc through those two points. Use ArcBy when the points should be relative to the arc start instead.

Coordinates may contain parameter expressions. The optional name identifies the arc for later geometry selection.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.arc-to/1.json)

{{< /forge-details >}}

#### Circle2D {#primitives2d-circle}

**Constructor** — Create a circle centered at the local origin.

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

**Syntax**

```python
Circle2D(*, d=None, r=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |

**Returns:** Circle2D. A closed planar profile.

**Behavior and limitations**

Create a circle with its center initially at (0, 0). Specify either the diameter d or the radius r, but not both. The dimension must be positive and is measured in millimeters. For example, d=8 and r=4 describe the same circle.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Dimensions and position coordinates can be numbers or parameter expressions. Use move to position the circle within the sketch.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.circle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.circle/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.circle/3.json)

{{< /forge-details >}}

#### Close {#primitives2d-close}

**Constructor** — Finish a closed path and add a closing line if needed.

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

**Syntax**

```python
Close(*, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Close. A path element for use in Path2D.

**Behavior and limitations**

Finish Path2D. If the current point differs from the initial point, add a straight line to the initial point. Use radius to round the corner at the start of this closing line. The optional name identifies the closing line.

If the path is already closed, no line is created and neither name nor radius may be specified on Close. Coincident endpoints defined by parameters must have identical expressions. Use Start to round the initial vertex.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.close/1.json)

{{< /forge-details >}}

#### Down {#primitives2d-down}

**Constructor** — Draw a line in the negative local Y direction.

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

**Syntax**

```python
Down(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Down. A path element for use in Path2D.

**Behavior and limitations**

Draw a straight line downward from the current point along local negative Y. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.down/1.json)

{{< /forge-details >}}

#### Ellipse2D {#primitives2d-ellipse}

**Constructor** — Create an ellipse with specified X and Y diameters.

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

**Syntax**

```python
Ellipse2D(length, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive local X dimension in mm.  |
| width | Scalar | — | Required | Positive local Y dimension in mm.  |

**Returns:** Ellipse2D. A planar profile that can be used in a sketch or extruded.

**Behavior and limitations**

Create an ellipse centered at the local origin. Length and width are the full diameters along X and Y, not the semiaxes. Both must be positive and unequal. Either may be larger; use Circle2D for equal diameters.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

**Parameter changes.** The initially longer diameter defines the major axis. Changes that exchange the major and minor axes or make them equal have not yet been verified. Named contour references are not supported by this definition.

**Complete examples**

**Ellipse2D**

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/ellipse2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/ellipse2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/ellipse2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.ellipse/1.json)

{{< /forge-details >}}

#### Left {#primitives2d-left}

**Constructor** — Draw a line in the negative local X direction.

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

**Syntax**

```python
Left(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Left. A path element for use in Path2D.

**Behavior and limitations**

Draw a straight line leftward from the current point along local negative X. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.left/1.json)

{{< /forge-details >}}

#### LineBy {#primitives2d-line-by}

**Constructor** — Draw a straight line using relative XY displacements.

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

**Syntax**

```python
LineBy(dx, dy, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| dx | Scalar | — | Required | Relative X displacement in mm.  |
| dy | Scalar | — | Required | Relative Y displacement in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** LineBy. A path element for use in Path2D.

**Behavior and limitations**

Draw a straight line from the current point by adding dx and dy to its local X and Y coordinates. Both displacements are in millimeters and may be positive or negative. For example, from (10, 20), LineBy(5, -3) ends at (15, 17).

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.line-by/1.json)

{{< /forge-details >}}

#### LineTo {#primitives2d-line-to}

**Constructor** — Draw a straight line to an absolute XY point.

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

**Syntax**

```python
LineTo(x, y, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Local X coordinate in mm.  |
| y | Scalar | — | Required | Local Y coordinate in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** LineTo. A path element for use in Path2D.

**Behavior and limitations**

Draw a straight line from the current point to the specified absolute X and Y coordinates in the local sketch coordinate system. Coordinates are in millimeters. Unlike LineBy, the arguments are not offsets from the previous point.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.line-to/1.json)

{{< /forge-details >}}

#### Path2D {#primitives2d-path}

**Constructor** — Create a closed profile from connected lines and circular arcs.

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

**Syntax**

```python
Path2D(elements)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| elements | Sequence&#91;PathElement&#93; | — | Required | Ordered Start, line or arc elements, and Close.  |

**Returns:** Path2D. A closed planar profile.

**Behavior and limitations**

Construct one closed outline from an ordered sequence of path elements. Begin with Start, add line and arc elements, and finish with Close. Each segment starts where the previous segment ends. All points and distances are measured in the local sketch coordinate system.

**Lines and arcs.** LineTo and ArcTo use absolute XY coordinates. LineBy and ArcBy use offsets from the current point. Right, Left, Up and Down draw along local coordinate axes using positive distances.

**Corner rounding.** The radius on a line rounds the corner at its start, not its end. Start can specify the radius at the junction between the closing and first segments. Do not specify two radii for the same corner.

**Closure.** Close adds a straight segment back to the start when needed. If the last segment already ends at the starting point, Close adds no geometry and must not specify a name or radius. Coincident endpoints defined by parameters must use identical expressions.

**Names.** Give segments meaningful names to select them in later operations. Start can name the initial vertex. Unnamed geometry receives generated names.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.path/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.path/2.json)

{{< /forge-details >}}

#### Polygon2D {#primitives2d-polygon}

**Constructor** — Create a closed profile from an ordered list of vertices.

**Usage**

Create a polygon and extrude it.

```python
from cbpf import Polygon2D
model = Polygon2D([("bottom", (0, 0)), (60, 0), (60, 20), (0, 20)]).extrude(10)
```

**Syntax**

```python
Polygon2D(points)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| points | Sequence&#91;tuple&#91;Scalar, Scalar&#93; &#124; tuple&#91;Scalar, Scalar, Scalar&#93; &#124; tuple&#91;str, tuple&#91;Scalar, Scalar&#93; &#124; tuple&#91;Scalar, Scalar, Scalar&#93;&#93;&#93; | — | Required | Ordered XY or XY-radius points, optionally named.  |

**Returns:** Polygon2D. A closed planar profile.

**Behavior and limitations**

Create a closed profile by connecting the supplied vertices in order with straight lines. Coordinates are local to the sketch plane and measured in millimeters. The last vertex is connected to the first automatically.

**Corner rounding.** Supply (x, y) for a sharp corner or (x, y, radius) for a tangent circular fillet at that corner. The XY coordinates describe the theoretical intersection of the straight sides before rounding. Each corner radius is an independent dimension. Coordinates and radii can be numbers or parameter expressions.

**Names.** A row such as ("bottom", (0, 0)) names both the theoretical vertex and its outgoing edge. Named and unnamed rows may be mixed. Unnamed vertices and edges receive generated names. These names can be used to select geometry in later modeling operations.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.polygon/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.polygon/3.json)

{{< /forge-details >}}

#### Rectangle2D {#primitives2d-rectangle}

**Constructor** — Create a rectangle centered at the local origin.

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

**Syntax**

```python
Rectangle2D(length, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Positive local X dimension.  |
| width | Scalar | mm | Required | Positive local Y dimension.  |

**Returns:** Rectangle2D. A closed planar profile.

**Behavior and limitations**

Create a rectangle with its center initially at (0, 0). Length is the full dimension along local X; width is the full dimension along local Y. Both dimensions must be positive and are measured in millimeters. For example, a 60 by 40 mm rectangle spans X from -30 to 30 and Y from -20 to 20.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Dimensions and position coordinates can be numbers or parameter expressions. For rounded corners, use RoundedRectangle2D.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.rectangle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.rectangle/2.json)

{{< /forge-details >}}

#### RegularPolygon2D {#primitives2d-regular-polygon}

**Constructor** — Create a regular polygon from a flat-to-flat or corner-to-corner dimension.

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

**Syntax**

```python
RegularPolygon2D(*, sides, across_flats=None, across_corners=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sides | int | — | Required | Fixed even integer from 4 to 200.  |
| across_flats | Scalar &#124; None | — | None | Opposing flat-to-flat distance; mutually exclusive with across_corners.  |
| across_corners | Scalar &#124; None | — | None | Opposing vertex-to-vertex distance; mutually exclusive with across_flats.  |

**Returns:** RegularPolygon2D. A planar profile that can be used in a sketch or extruded.

**Behavior and limitations**

Create a centered polygon with equal side lengths and equal angles. Specify an even number of sides from 4 to 200. The midpoint of the first side lies along positive Y.

**Size.** Supply exactly one positive dimension: across_flats is the distance between opposite parallel sides; across_corners is the distance between opposite vertices. For example, a six-sided profile with across_flats=13 has a 13 mm distance between opposite flats. The selected size remains an editable dimension, including when a corner-to-corner size is converted to the distance from the center to a side.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

**Limitations.** The side count must be a fixed integer. Position changes driven by parameters have not yet been verified. Named contour references are not supported by this definition.

**Complete examples**

**RegularPolygon2D**

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/regular_polygon2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/regular_polygon2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/regular_polygon2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.regular-polygon/1.json)

{{< /forge-details >}}

#### Right {#primitives2d-right}

**Constructor** — Draw a line in the positive local X direction.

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

**Syntax**

```python
Right(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Right. A path element for use in Path2D.

**Behavior and limitations**

Draw a straight line rightward from the current point along local positive X. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.right/1.json)

{{< /forge-details >}}

#### RoundedRectangle2D {#primitives2d-rounded-rectangle}

**Constructor** — Create a rectangle with four equal corner radii.

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

**Syntax**

```python
RoundedRectangle2D(length, width, *, radius)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive local X dimension in mm.  |
| width | Scalar | — | Required | Positive local Y dimension in mm.  |
| radius | Scalar | — | Required | Positive radius less than half the shorter side.  |

**Returns:** RoundedRectangle2D. A planar profile that can be used in a sketch or extruded.

**Behavior and limitations**

Create a centered rectangular profile with four circular corner arcs of equal radius. Length and width are the overall X and Y dimensions, including the rounded corners.

**Dimensions.** All three dimensions must be positive. The radius must be less than half the shorter side. Use Rectangle2D for square corners with zero radius.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Named contour references are not supported by this definition.

**Complete examples**

**RoundedRectangle2D**

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/rounded_rectangle2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/rounded_rectangle2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/rounded_rectangle2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.rounded-rectangle/1.json)

{{< /forge-details >}}

#### SlotArcCenter2D {#primitives2d-slot-arc-center}

**Constructor** — Create a curved slot from its arc center, start and sweep.

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

**Syntax**

```python
SlotArcCenter2D(center, start, width, *, end=None, sweep=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| center | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the arc.  |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Start point on the centerline.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; &#124; None | — | None | Point defining the end direction from the arc center; alternative to sweep.  |
| sweep | Scalar &#124; None | deg | None | Positive counterclockwise sweep in degrees; alternative to end.  |

**Returns:** SlotArcCenter2D. One closed planar slot profile.

**Behavior and limitations**

Define the centerline of a curved slot by the center of the circular arc and a start point on the centerline. The distance between these points defines the centerline radius.

Specify exactly one of end or sweep. The end point defines a direction from the arc center; it does not have to lie on the centerline radius. The slot follows the counterclockwise arc from the start toward that direction. Alternatively, supply a positive counterclockwise sweep in degrees.

**Width and limits.** Width is the full slot width, including the diameter of each semicircular end. It must be positive. The centerline radius must exceed half the width so the inner radius remains positive. The sweep must lie strictly between 0 and 360 degrees, and the end caps must not overlap.

**Example.** A semicircular slot with a centerline radius of 20 mm and a width of 6 mm has inner and outer radii of 17 and 23 mm. These two calls define the same outline:

- SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) - SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

**Parameter changes.** Support for parameter-driven coordinates and angles is limited to verified SolidCraft expressions.

**Complete examples**

**SlotArcCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/arc_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/arc_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/arc_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.slot-arc-center/1.json)

{{< /forge-details >}}

#### SlotArcThreePoint2D {#primitives2d-slot-arc-three-point}

**Constructor** — Create a curved slot through three centerline points.

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

**Syntax**

```python
SlotArcThreePoint2D(start, through, end, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | First centerline point in local sketch coordinates.  |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Intermediate point on the centerline in local sketch coordinates.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Last centerline point in local sketch coordinates.  |
| width | Scalar | — | Required | Positive full slot width in mm.  |

**Returns:** SlotArcThreePoint2D. One closed planar slot profile.

**Behavior and limitations**

Define the centerline by three fixed points in local sketch coordinates: the start, an intermediate point on the arc, and the end. The points must not be collinear. Their order determines the arc, which can run clockwise or counterclockwise and can exceed 180 degrees.

The width may be driven by a parameter.

**Width and limits.** Width is the full slot width, including the diameter of each semicircular end. It must be positive. The centerline radius must exceed half the width so the inner radius remains positive. The sweep must lie strictly between 0 and 360 degrees, and the end caps must not overlap.

**Example.** A semicircular slot with a centerline radius of 20 mm and a width of 6 mm has inner and outer radii of 17 and 23 mm. These two calls define the same outline:

- SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) - SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

**Complete examples**

**SlotArcThreePoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/arc_three_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/arc_three_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/arc_three_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.slot-arc-three-point/1.json)

{{< /forge-details >}}

#### SlotCenterPoint2D {#primitives2d-slot-center-point}

**Constructor** — Create a straight slot from its midpoint and one end center.

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Syntax**

```python
SlotCenterPoint2D(center, end, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| center | tuple&#91;Scalar, Scalar&#93; | — | Required | Midpoint of the entire slot, in local sketch coordinates.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of one semicircular cap, not the outer axial endpoint.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotCenterPoint2D. One closed planar slot profile.

**Behavior and limitations**

Define a straight slot by its overall midpoint and the center of one semicircular end. The opposite semicircle center is the reflection of the supplied end center about the midpoint. The end parameter does not specify the outermost endpoint.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Points driven by parameters must lie on the same horizontal or vertical axis. The sketch retains the specified length, position and width when these parameters change.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)

**Complete examples**

**SlotCenterPoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/center_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/center_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/center_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.slot-center-point/1.json)

{{< /forge-details >}}

#### SlotCenterToCenter2D {#primitives2d-slot-center-to-center}

**Constructor** — Create a straight slot between two semicircle centers.

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Syntax**

```python
SlotCenterToCenter2D(p0, p1, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| p0 | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the first semicircular cap.  |
| p1 | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the second semicircular cap.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotCenterToCenter2D. One closed planar slot profile.

**Behavior and limitations**

Define a straight slot by the centers of its two semicircular ends. The overall length equals the distance between those centers plus the slot width.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Points driven by parameters must lie on the same horizontal or vertical axis. The sketch retains the specified length, position and width when these parameters change.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)

**Complete examples**

**SlotCenterToCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/center_to_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/center_to_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/center_to_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.slot-center-to-center/1.json)

{{< /forge-details >}}

#### SlotOverall2D {#primitives2d-slot-overall}

**Constructor** — Create a straight slot between its outermost endpoints.

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Syntax**

```python
SlotOverall2D(p0, p1, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| p0 | tuple&#91;Scalar, Scalar&#93; | — | Required | First outermost axial endpoint, including the cap radius.  |
| p1 | tuple&#91;Scalar, Scalar&#93; | — | Required | Second outermost axial endpoint, including the cap radius.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotOverall2D. One closed planar slot profile.

**Behavior and limitations**

Define a straight slot by the two outermost points along its longitudinal axis. The distance between these points is the overall length, including both semicircular ends, and must exceed the slot width.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Points driven by parameters must lie on the same horizontal or vertical axis. The sketch retains the specified length, position and width when these parameters change.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)

**Complete examples**

**SlotOverall2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/overall_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/overall_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/overall_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.slot-overall/1.json)

{{< /forge-details >}}

#### Start {#primitives2d-start}

**Constructor** — Set the starting point of a closed path.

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

**Syntax**

```python
Start(x, y, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Local X coordinate in mm.  |
| y | Scalar | — | Required | Local Y coordinate in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the initial vertex in mm.  |
| name | str &#124; None | — | None | Optional name of the initial vertex.  |

**Returns:** Start. A path element for use in Path2D.

**Behavior and limitations**

Set the initial XY point in millimeters in the local sketch coordinate system. Use Start as the first element in Path2D.

The optional radius rounds the theoretical starting vertex where the final segment meets the first segment. The optional name identifies that vertex. Coordinates and radius can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.start/1.json)

{{< /forge-details >}}

#### Text2D {#primitives2d-text}

**Constructor** — Create editable lettering in a sketch attached to a face.

**Usage**

Raise text on a plate.

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

**Syntax**

```python
Text2D(text, *, height=6, font='DejaVu Sans Bold')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| text | str | — | Required | Nonblank printable ASCII single-line text.  |
| height | Scalar | — | 6 | Positive capital height in mm.  |
| font | str | — | DejaVu Sans Bold | Font family installed in the CAD execution environment.  |

**Returns:** Text2D. A text entity in the active sketch.

**Behavior and limitations**

Create a single line of text in a sketch attached to a planar face. Use one text entity for finite engraving or raised lettering. The enclosed openings in letters such as O are retained when the text is extruded.

**Size and position.** Height is the capital-letter height in millimeters, not the overall font size. The move method offsets the text baseline. Choose a font family installed in the CAD execution environment.

**Limitations.** Text must contain 1 to 1000 printable ASCII characters and must not consist only of spaces. Height must be greater than 0.000001 mm and less than 100000 mm. Standalone extrusion into multiple separate text bodies has not yet been verified.

**Complete examples**

**Raised editable text**

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/text2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/text2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/text2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.text/1.json)

{{< /forge-details >}}

#### Up {#primitives2d-up}

**Constructor** — Draw a line in the positive local Y direction.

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

**Syntax**

```python
Up(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional corner radius at the start of this line in mm.  |
| name | str &#124; None | — | None | Optional name of the line.  |

**Returns:** Up. A path element for use in Path2D.

**Behavior and limitations**

Draw a straight line upward from the current point along local positive Y. Distance must be positive and is measured in millimeters.

Use radius to round the corner at the beginning of this line, where it meets the preceding segment. The optional name identifies the line for later geometry selection. Dimensions and radii can be numbers or parameter expressions.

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

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb76671f62c6b2522d718a4abe706cfcb741609a/step0136/api-examples/primitives2d.up/1.json)

{{< /forge-details >}}

