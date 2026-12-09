---
title: "Primitives 2D"
---

Create geometry here. For methods on existing objects, see [Shape2D operations](../shape2d/).


## Reference {#modeling-api}

Snapshot: **step0125**

Qualified source: `1c91243805caa6aa73c0ac0fa922b3a1c00809fc`

Qualification: **passed**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Primitives 2D

#### ArcBy {#primitives2d-arc-by}

**Constructor** — Define an exact three-point arc with through and end points relative to the arc start.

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

**Syntax**

```python
ArcBy(*, through, end, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Point on arc.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Arc endpoint.  |
| name | str &#124; None | — | None | Optional semantic arc name.  |

**Returns:** ArcBy. The authored path element.

**Behavior and limitations**

Define an exact three-point arc with through and end points relative to the arc start. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.arc-by/1.json)

#### ArcTo {#primitives2d-arc-to}

**Constructor** — Define an exact three-point arc with through and end points absolute in sketch coordinates.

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

**Syntax**

```python
ArcTo(*, through, end, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Point on arc.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Arc endpoint.  |
| name | str &#124; None | — | None | Optional semantic arc name.  |

**Returns:** ArcTo. The authored path element.

**Behavior and limitations**

Define an exact three-point arc with through and end points absolute in sketch coordinates. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_absolute/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.arc-to/1.json)

#### Circle2D {#primitives2d-circle}

**Constructor** — Create a centered circle independently or in the active sketch.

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

**Syntax**

```python
Circle2D(*, d=None, r=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |

**Returns:** Circle2D. The authored object.

**Behavior and limitations**

Create a centered circle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. Supply exactly one of d (diameter) or r (radius). Both preserve symbolic dependencies. No solid is produced. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/sketch_plate/model.py" >}}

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

{{< forge-example-link "main" "examples/parameter_plate/model.py" >}}

**Plate sketch with radius and diameter circles**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(r=4).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

{{< forge-example-link "main" "examples/sketch_plate_radius/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.circle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.circle/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.circle/3.json)

#### Close {#primitives2d-close}

**Constructor** — Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius.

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

**Syntax**

```python
Close(*, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Close. The authored path element.

**Behavior and limitations**

Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.close/1.json)

#### Down {#primitives2d-down}

**Constructor** — Draw a positive-length line down along a local sketch axis.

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

**Syntax**

```python
Down(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Down. The authored path element.

**Behavior and limitations**

Draw a positive-length line down along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_absolute/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.down/1.json)

#### Ellipse2D {#primitives2d-ellipse}

**Constructor** — Create a centered exact ellipse with independent local X and Y diameters.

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

**Returns:** Ellipse2D. The authored planar primitive.

**Behavior and limitations**

Create a centered exact ellipse with independent local X and Y diameters. Use independently or inside Sketch; move and extrude follow Shape2D semantics. No named contour references are promised for these new primitives. Dimensions may be specified in either order; the initially longer axis is used as the native major axis. Edits that swap axes or collapse them to equality are not qualified; use Circle2D for equal dimensions.

**Complete examples**

**Ellipse2D**

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

{{< forge-example-link "main" "examples/ellipse2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/ellipse2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/ellipse2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/ellipse2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.ellipse/1.json)

#### Left {#primitives2d-left}

**Constructor** — Draw a positive-length line left along a local sketch axis.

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

**Syntax**

```python
Left(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Left. The authored path element.

**Behavior and limitations**

Draw a positive-length line left along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.left/1.json)

#### LineBy {#primitives2d-line-by}

**Constructor** — Draw a straight line by relative displacement.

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

**Syntax**

```python
LineBy(dx, dy, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| dx | Scalar | — | Required | Relative X displacement.  |
| dy | Scalar | — | Required | Relative Y displacement.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** LineBy. The authored path element.

**Behavior and limitations**

Draw a straight line by relative displacement. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_absolute/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.line-by/1.json)

#### LineTo {#primitives2d-line-to}

**Constructor** — Draw a straight line to an absolute sketch-local endpoint.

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

**Syntax**

```python
LineTo(x, y, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Local X coordinate.  |
| y | Scalar | — | Required | Local Y coordinate.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** LineTo. The authored path element.

**Behavior and limitations**

Draw a straight line to an absolute sketch-local endpoint. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_absolute/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.line-to/1.json)

#### Path2D {#primitives2d-path}

**Constructor** — Create a closed contour from an ordered list of connected Start, line/arc and Close elements.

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

**Syntax**

```python
Path2D(elements)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| elements | Sequence&#91;PathElement&#93; | — | Required | Ordered path authoring elements.  |

**Returns:** Path2D. The authored closed contour.

**Behavior and limitations**

Create a closed contour from an ordered list of connected Start, line/arc and Close elements.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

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

{{< forge-example-link "main" "examples/parameter_path_radius/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.path/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.path/2.json)

#### Polygon2D {#primitives2d-polygon}

**Constructor** — Create a closed ordered straight-sided profile.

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

**Returns:** Polygon2D. The authored closed profile.

**Behavior and limitations**

Vertices are sketch-local (x, y) or (x, y, radius) tuples. Closure is implicit. A radius rounds the theoretical vertex using a native tangent fillet. Independent radii remain independent dimensions. Each segment and theoretical vertex receives a semantic name. Named tuples label both the vertex and its outgoing edge. Named and unnamed rows may be mixed freely. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/polygon/model.py" >}}

**Individual native corner radii**

```python
from cbpf import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

{{< forge-example-link "main" "examples/rounded_rectangle/model.py" >}}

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

{{< forge-example-link "main" "examples/parameter_polygon_radius/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.polygon/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.polygon/3.json)

#### Rectangle2D {#primitives2d-rectangle}

**Constructor** — Create a centered rectangle independently or in the active sketch.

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

**Syntax**

```python
Rectangle2D(length, width)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Positive local X dimension.  |
| width | Scalar | mm | Required | Positive local Y dimension.  |

**Returns:** Rectangle2D. The authored object.

**Behavior and limitations**

Create a centered rectangle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced. Coordinates and dimensions accept symbolic scalars. For rounded corners use RoundedRectangle2D.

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

{{< forge-example-link "main" "examples/sketch_plate/model.py" >}}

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

{{< forge-example-link "main" "examples/parameter_plate/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.rectangle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.rectangle/2.json)

#### RegularPolygon2D {#primitives2d-regular-polygon}

**Constructor** — Create a centered regular polygon from exactly one opposing flats or corners dimension.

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
| sides | int | — | Required | Even side count, 4 to 200; fixed topology.  |
| across_flats | Scalar &#124; None | — | None | Opposing flat-to-flat distance; mutually exclusive with across_corners.  |
| across_corners | Scalar &#124; None | — | None | Opposing vertex-to-vertex distance; mutually exclusive with across_flats.  |

**Returns:** RegularPolygon2D. The authored planar primitive.

**Behavior and limitations**

Create a centered regular polygon from exactly one opposing flats or corners dimension. Use independently or inside Sketch; move and extrude follow Shape2D semantics. No named contour references are promised for these new primitives. The first side midpoint points along +Y. Across corners is converted to the native associative apothem dimension. Side count is a literal even integer; symbolic center movement is not qualified.

**Complete examples**

**RegularPolygon2D**

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

{{< forge-example-link "main" "examples/regular_polygon2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/regular_polygon2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/regular_polygon2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/regular_polygon2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.regular-polygon/1.json)

#### Right {#primitives2d-right}

**Constructor** — Draw a positive-length line right along a local sketch axis.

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

**Syntax**

```python
Right(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Right. The authored path element.

**Behavior and limitations**

Draw a positive-length line right along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.right/1.json)

#### RoundedRectangle2D {#primitives2d-rounded-rectangle}

**Constructor** — Create a centered rectangle with four equal exact circular corner radii.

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

**Returns:** RoundedRectangle2D. The authored planar primitive.

**Behavior and limitations**

Create a centered rectangle with four equal exact circular corner radii. Use independently or inside Sketch; move and extrude follow Shape2D semantics. No named contour references are promised for these new primitives. Use Rectangle2D when the radius is zero.

**Complete examples**

**RoundedRectangle2D**

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

{{< forge-example-link "main" "examples/rounded_rectangle2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/rounded_rectangle2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/rounded_rectangle2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/rounded_rectangle2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.rounded-rectangle/1.json)

#### SlotArcCenter2D {#primitives2d-slot-arc-center}

**Constructor** — Create a native curved slot profile.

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
| width | Scalar | mm | Required | Full slot width.  |
| end | tuple&#91;Scalar, Scalar&#93; &#124; None | — | None | Optional end direction.  |
| sweep | Scalar &#124; None | deg | None | Optional counter-clockwise angle in degrees.  |

**Returns:** SlotArcCenter2D. One closed native profile.

**Behavior and limitations**

Center and start define radius; supply exactly one of end direction or positive counter-clockwise sweep in degrees. Width is full cap diameter. Symbolic support is limited to qualified native expressions.

Equivalent half-circle centerline of radius 20 mm and width 6 mm: SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) and SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6). In the center form the first point is the arc center, not a point on the slot. In the three-point form all three points lie on the centerline. The inner and outer radii of this example are 17 and 23 mm.

**Complete examples**

**SlotArcCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "main" "examples/arc_center_slot/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/arc_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/arc_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/arc_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.slot-arc-center/1.json)

#### SlotArcThreePoint2D {#primitives2d-slot-arc-three-point}

**Constructor** — Create a native curved slot profile.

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
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Start point.  |
| through | tuple&#91;Scalar, Scalar&#93; | — | Required | Intermediate centreline point.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | End point.  |
| width | Scalar | — | Required | Full slot width.  |

**Returns:** SlotArcThreePoint2D. One closed native profile.

**Behavior and limitations**

Three fixed local points define the centreline arc, including valid major and clockwise arcs. Width may be symbolic.

Equivalent half-circle centerline of radius 20 mm and width 6 mm: SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) and SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6). In the center form the first point is the arc center, not a point on the slot. In the three-point form all three points lie on the centerline. The inner and outer radii of this example are 17 and 23 mm.

**Complete examples**

**SlotArcThreePoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "main" "examples/arc_three_point_slot/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/arc_three_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/arc_three_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/arc_three_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.slot-arc-three-point/1.json)

#### SlotCenterPoint2D {#primitives2d-slot-center-point}

**Constructor** — Create a native straight slot profile.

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
| width | Scalar | mm | Required | Positive full slot width.  |

**Returns:** SlotCenterPoint2D. One closed native profile.

**Behavior and limitations**

The first point is the slot midpoint and the second is one semicircle center. Width is the full cap diameter. Fixed endpoints may have arbitrary direction; symbolic endpoints are limited to a shared horizontal or vertical axis. The native sketch preserves the intended length, center and width during edits. Use the existing Shape2D and Sketch workflows.

Equivalent straight-slot definitions (width 8 mm, total length 28 mm, cap radius 4 mm): SlotCenterPoint2D((0, 0), (10, 0), 8); SlotCenterToCenter2D((-10, 0), (10, 0), 8); SlotOverall2D((-14, 0), (14, 0), 8). The cap centers are at x=-10 and x=10; the slot midpoint is x=0; the outer endpoints are x=-14 and x=14. The three constructors differ in which of these dimensions is authored, not in the resulting outline.

**Complete examples**

**SlotCenterPoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "main" "examples/center_point_slot/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/center_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/center_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/center_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.slot-center-point/1.json)

#### SlotCenterToCenter2D {#primitives2d-slot-center-to-center}

**Constructor** — Create a native straight slot profile.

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
| width | Scalar | mm | Required | Positive full slot width.  |

**Returns:** SlotCenterToCenter2D. One closed native profile.

**Behavior and limitations**

The two points are the centers of the semicircular caps. Width is the full cap diameter. Fixed endpoints may have arbitrary direction; symbolic endpoints are limited to a shared horizontal or vertical axis. The native sketch preserves the intended length, center and width during edits. Use the existing Shape2D and Sketch workflows.

Equivalent straight-slot definitions (width 8 mm, total length 28 mm, cap radius 4 mm): SlotCenterPoint2D((0, 0), (10, 0), 8); SlotCenterToCenter2D((-10, 0), (10, 0), 8); SlotOverall2D((-14, 0), (14, 0), 8). The cap centers are at x=-10 and x=10; the slot midpoint is x=0; the outer endpoints are x=-14 and x=14. The three constructors differ in which of these dimensions is authored, not in the resulting outline.

**Complete examples**

**SlotCenterToCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "main" "examples/center_to_center_slot/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/center_to_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/center_to_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/center_to_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.slot-center-to-center/1.json)

#### SlotOverall2D {#primitives2d-slot-overall}

**Constructor** — Create a native straight slot profile.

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
| width | Scalar | mm | Required | Positive full slot width.  |

**Returns:** SlotOverall2D. One closed native profile.

**Behavior and limitations**

The two points are the overall axial endpoints; overall length must exceed width. Width is the full cap diameter. Fixed endpoints may have arbitrary direction; symbolic endpoints are limited to a shared horizontal or vertical axis. The native sketch preserves the intended length, center and width during edits. Use the existing Shape2D and Sketch workflows.

Equivalent straight-slot definitions (width 8 mm, total length 28 mm, cap radius 4 mm): SlotCenterPoint2D((0, 0), (10, 0), 8); SlotCenterToCenter2D((-10, 0), (10, 0), 8); SlotOverall2D((-14, 0), (14, 0), 8). The cap centers are at x=-10 and x=10; the slot midpoint is x=0; the outer endpoints are x=-14 and x=14. The three constructors differ in which of these dimensions is authored, not in the resulting outline.

**Complete examples**

**SlotOverall2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "main" "examples/overall_slot/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/overall_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/overall_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/overall_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.slot-overall/1.json)

#### Start {#primitives2d-start}

**Constructor** — Set the initial point; its radius rounds the final-to-first transition.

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

**Syntax**

```python
Start(x, y, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Local X coordinate.  |
| y | Scalar | — | Required | Local Y coordinate.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Start. The authored path element.

**Behavior and limitations**

Set the initial point; its radius rounds the final-to-first transition. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.start/1.json)

#### Text2D {#primitives2d-text}

**Constructor** — Create editable native text in an attached sketch.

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
| font | str | — | DejaVu Sans Bold | Installed native font family.  |

**Returns:** Text2D. The authored sketch entity.

**Behavior and limitations**

Use one text entity in an attached face sketch for finite engraving or raised text. Height is capital height in mm and move offsets the baseline. Preserves native counters. Standalone multi-body extrusion is deferred (#298).

**Complete examples**

**Raised editable text**

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

{{< forge-example-link "main" "examples/text2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/text2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/text2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/text2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.text/1.json)

#### Up {#primitives2d-up}

**Constructor** — Draw a positive-length line up along a local sketch axis.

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

**Syntax**

```python
Up(distance, *, radius=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive distance in mm.  |
| radius | Scalar &#124; None | — | None | Optional tangent rounding at the theoretical transition.  |
| name | str &#124; None | — | None | Optional contour-local semantic name.  |

**Returns:** Up. The authored path element.

**Behavior and limitations**

Draw a positive-length line up along a local sketch axis. Coordinates, dimensions and corner radii accept symbolic scalars.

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

{{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/04d8551403022249d1c524ac31dfc7990cd165b9/current/step0125/api-examples/primitives2d.up/1.json)

