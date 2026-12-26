---
title: "Primitives 2D"
---

For Start, line, arc, direction and closure helpers, see [Path elements](../path-elements/).

Create geometry here. For methods on existing objects, see [Shape2D operations](../shape2d/).


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed**

Source revision: `b2411b5fe5d6088bc716c7a2d14ead891e1748a9`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#primitives-2d}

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Plate sketch:** {{< forge-example-link "main" "examples/sketch_plate/model.py" >}}

**Editable plate with movable hole:** {{< forge-example-link "main" "examples/parameter_plate/model.py" >}}

**Plate sketch with radius and diameter circles:** {{< forge-example-link "main" "examples/sketch_plate_radius/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.circle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.circle/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.circle/3.json)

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

{{< forge-details "Complete examples" >}}

**Ellipse2D**

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

{{< /forge-details >}}

**Ellipse2D:** {{< forge-example-link "main" "examples/ellipse2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/ellipse2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/ellipse2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/ellipse2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.ellipse/1.json)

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

{{< /forge-details >}}

**Connected profile:** {{< forge-example-link "main" "examples/path_mixed/model.py" >}}

**Editable path width and corner radius:** {{< forge-example-link "main" "examples/parameter_path_radius/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/path_mixed/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/path_mixed/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/path_mixed/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_path_mixed/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.path/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.path/2.json)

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Named polygon:** {{< forge-example-link "main" "examples/polygon/model.py" >}}

**Individual corner radii:** {{< forge-example-link "main" "examples/rounded_rectangle/model.py" >}}

**Editable polygon width and corner radius:** {{< forge-example-link "main" "examples/parameter_polygon_radius/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.polygon/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.polygon/3.json)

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

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Plate sketch:** {{< forge-example-link "main" "examples/sketch_plate/model.py" >}}

**Editable plate with movable hole:** {{< forge-example-link "main" "examples/parameter_plate/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.rectangle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.rectangle/2.json)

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

**Limitations.** The side count must be a fixed integer. Parameter-driven center coordinates and size remain editable after saving, retaining the selected size convention and orientation. Named contour references are not supported by this definition.

{{< forge-details "Complete examples" >}}

**RegularPolygon2D**

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

{{< /forge-details >}}

**RegularPolygon2D:** {{< forge-example-link "main" "examples/regular_polygon2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/regular_polygon2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/regular_polygon2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/regular_polygon2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.regular-polygon/1.json)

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

{{< forge-details "Complete examples" >}}

**RoundedRectangle2D**

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

{{< /forge-details >}}

**RoundedRectangle2D:** {{< forge-example-link "main" "examples/rounded_rectangle2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/rounded_rectangle2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/rounded_rectangle2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/rounded_rectangle2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.rounded-rectangle/1.json)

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

**Parameter changes.** With a fixed center, a start point on its positive X radius and an explicit sweep, the radius and sweep can depend on parameters. The specified width remains constant during radius changes unless the width itself is edited. Other parameter-driven point coordinates and placements are not supported.

{{< forge-details "Complete examples" >}}

**SlotArcCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

{{< /forge-details >}}

**SlotArcCenter2D cut in plate:** {{< forge-example-link "main" "examples/arc_center_slot/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/arc_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/arc_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/arc_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.slot-arc-center/1.json)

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

{{< forge-details "Complete examples" >}}

**SlotArcThreePoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

{{< /forge-details >}}

**SlotArcThreePoint2D cut in plate:** {{< forge-example-link "main" "examples/arc_three_point_slot/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/arc_three_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/arc_three_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/arc_three_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.slot-arc-three-point/1.json)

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

**Parameter changes.** Fixed points can define a slot in any direction. Either or both defining points can depend on parameters, including changes in direction. A fixed point retains its authored coordinates. Keep the defining points distinct and all dimensions within their valid ranges.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)

{{< forge-details "Complete examples" >}}

**SlotCenterPoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< /forge-details >}}

**SlotCenterPoint2D cut in plate:** {{< forge-example-link "main" "examples/center_point_slot/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/center_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/center_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/center_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.slot-center-point/1.json)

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

**Parameter changes.** Fixed points can define a slot in any direction. Either or both defining points can depend on parameters, including changes in direction. A fixed point retains its authored coordinates. Keep the defining points distinct and all dimensions within their valid ranges.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)

{{< forge-details "Complete examples" >}}

**SlotCenterToCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< /forge-details >}}

**SlotCenterToCenter2D cut in plate:** {{< forge-example-link "main" "examples/center_to_center_slot/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/center_to_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/center_to_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/center_to_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.slot-center-to-center/1.json)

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

**Parameter changes.** Fixed points can define a slot in any direction. Either or both defining points can depend on parameters, including changes in direction. A fixed point retains its authored coordinates. Keep the defining points distinct and all dimensions within their valid ranges.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)

{{< forge-details "Complete examples" >}}

**SlotOverall2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

{{< /forge-details >}}

**SlotOverall2D cut in plate:** {{< forge-example-link "main" "examples/overall_slot/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/overall_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/overall_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/overall_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.slot-overall/1.json)

{{< /forge-details >}}

#### Text2D {#primitives2d-text}

**Constructor** — Create editable lettering in a sketch.

**Usage**

Create five standalone letters, 20 mm high and 3 mm thick.

```python
from cbpf import Plane, Sketch, Text2D

with Sketch("Letters", plane=Plane.XY) as text:
    Text2D("HELLO", height=20, font="DejaVu Sans Bold")

model = text.extrude(3)
```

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

Place a single line of text on a standard sketch plane or a planar body face. Extrude it on an independent plane to create separate letter solids, or on a face to raise or engrave lettering. Enclosed openings in letters such as O remain open.

**Size and position.** Height is the capital-letter height in millimeters, not the overall font size. The move method offsets the text baseline. Choose a font family installed in the CAD execution environment.

**Independent letters.** Use one Text2D entity in the sketch, then Sketch.extrude with a finite one-sided distance. Each disconnected material region forms a closed solid; for example, the dot of a lowercase i is separate. Spaces retain their layout without producing solids. Position the lettering in the sketch before extrusion. Height, baseline position and extrusion depth can be parameter driven. The independent lettering is a final result; do not assign one body name, body material or appearance, or use it as an operand of another single-body operation.

**Limitations.** Text must contain 1 to 1000 printable ASCII characters and must not consist only of spaces. Height must be greater than 0.000001 mm and less than 100000 mm. Mixed sketch geometry, multiline or curved text, and symmetric or through-all text extrusions are not supported.

{{< forge-details "Complete examples" >}}

**Independent extruded letters**

```python
from cbpf import Plane, Sketch, Text2D

with Sketch("Letters", plane=Plane.XY) as text:
    Text2D("HELLO", height=20, font="DejaVu Sans Bold")

model = text.extrude(3)
```

**Raised editable text**

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

{{< /forge-details >}}

**Independent extruded letters:** {{< forge-example-link "main" "examples/text2d_independent/model.py" >}}

**Raised editable text:** {{< forge-example-link "main" "examples/text2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/text2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/text2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/text2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.text/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives2d.text/2.json)

{{< /forge-details >}}


## Path element compatibility links

- {{< forge-anchor "primitives2d-arc-by" "" >}} [ArcBy](../path-elements/#primitives2d-arc-by)
- {{< forge-anchor "primitives2d-arc-to" "" >}} [ArcTo](../path-elements/#primitives2d-arc-to)
- {{< forge-anchor "primitives2d-close" "" >}} [Close](../path-elements/#primitives2d-close)
- {{< forge-anchor "primitives2d-down" "" >}} [Down](../path-elements/#primitives2d-down)
- {{< forge-anchor "primitives2d-left" "" >}} [Left](../path-elements/#primitives2d-left)
- {{< forge-anchor "primitives2d-line-by" "" >}} [LineBy](../path-elements/#primitives2d-line-by)
- {{< forge-anchor "primitives2d-line-to" "" >}} [LineTo](../path-elements/#primitives2d-line-to)
- {{< forge-anchor "primitives2d-right" "" >}} [Right](../path-elements/#primitives2d-right)
- {{< forge-anchor "primitives2d-start" "" >}} [Start](../path-elements/#primitives2d-start)
- {{< forge-anchor "primitives2d-up" "" >}} [Up](../path-elements/#primitives2d-up)
