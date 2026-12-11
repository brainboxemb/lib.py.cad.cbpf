---
title: "Path elements"
---

These elements describe an ordered path. They do not create independent planar geometry. Use them with [Path2D](../primitives2d/#primitives2d-path).


## Reference {#modeling-api}

Step: **step0137** · Qualification: **passed**

Source revision: `269c2ba9fcc64a343ec54f6918c6a42934d9eee0`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#path-elements}

#### ArcBy {#primitives2d-arc-by}

**Path element** — Draw a circular arc through relative XY points.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.arc-by/1.json)

{{< /forge-details >}}

#### ArcTo {#primitives2d-arc-to}

**Path element** — Draw a circular arc through absolute XY points.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_absolute/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.arc-to/1.json)

{{< /forge-details >}}

#### Close {#primitives2d-close}

**Path element** — Finish a closed path and add a closing line if needed.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.close/1.json)

{{< /forge-details >}}

#### Down {#primitives2d-down}

**Path element** — Draw a line in the negative local Y direction.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_absolute/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.down/1.json)

{{< /forge-details >}}

#### Left {#primitives2d-left}

**Path element** — Draw a line in the negative local X direction.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.left/1.json)

{{< /forge-details >}}

#### LineBy {#primitives2d-line-by}

**Path element** — Draw a straight line using relative XY displacements.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_absolute/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.line-by/1.json)

{{< /forge-details >}}

#### LineTo {#primitives2d-line-to}

**Path element** — Draw a straight line to an absolute XY point.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_absolute/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_absolute/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.line-to/1.json)

{{< /forge-details >}}

#### Right {#primitives2d-right}

**Path element** — Draw a line in the positive local X direction.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.right/1.json)

{{< /forge-details >}}

#### Start {#primitives2d-start}

**Path element** — Set the starting point of a closed path.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.start/1.json)

{{< /forge-details >}}

#### Up {#primitives2d-up}

**Path element** — Draw a line in the positive local Y direction.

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/935c0a8e4bda8bae86fac9097eaa6a7e105af6d6/current/step0137/api-examples/primitives2d.up/1.json)

{{< /forge-details >}}

