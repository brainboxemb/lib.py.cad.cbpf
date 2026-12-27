---
title: "Sketch"
---


## Reference {#modeling-api}

Step: **step0188** · Qualification: **passed**

Source revision: `e0e844959be2e56ce48051c6abbd6fec15f11880`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#sketch--standalone-calls}

#### Sketch {#sketch-sketch}

**Constructor** — Define planar geometry on a sketch plane or body reference.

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
Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Sketch | User-facing name.  |
| plane | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) &#124; [Reference](../geometry/#geometry-reference) &#124; Face | — | Plane.XY | Standard plane, construction plane, body reference or planar face.  |
| offset | Scalar | mm | 0 | Signed standard-plane normal displacement.  |
| origin | tuple&#91;Scalar, Scalar, Scalar&#93; &#124; None | mm | None | Explicit XYZ coordinates in the owning coordinate system.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | deg | None | Fixed XYZ angles about the owning axes.  |

**Returns:** Sketch. A completed planar sketch.

**Behavior and limitations**

Use Sketch with a Python with statement to collect planar curves in a local coordinate system. The sketch may contain profiles, lines or supported pattern operations. It does not create a solid or modify another body until a modeling operation is applied.

**Sketch lifetime.** Create and change the entities inside the with block. Leaving the block successfully completes the sketch. A completed sketch cannot be modified or opened again. Do not nest sketch contexts.

**Plane.** Use Plane.XY, Plane.XZ or Plane.YZ, a ConstructionPlane, a named body reference or a Face. All curve coordinates are local to the selected plane. A standard-plane offset moves the sketch along its positive normal; for XZ this is the negative Y direction. A body reference supplies its coordinate system, whereas a Face attaches the sketch to an actual planar face in SolidCraft.

**Extruded body references.** For finite standard-plane extrusions, the original extent determines the cap references: top and bottom for XY, front and back for XZ, and right and left for YZ. A reference taken from an earlier extrusion retains its original extent and orientation after a later finite join or cut on the same body. It does not automatically select a new exterior face.

Single unpatterned rectangle, rounded rectangle and circle extrusions also support exact side references. Fixed rotations carry the reference coordinate system with the body. For supported joined extrusions with matching support normals, the current outer reference follows the outer extent of both operands. Arbitrary contour-side references, parameter-dependent angular reference frames and general extreme points after cuts are not supported.

**Custom planes.** A reusable ConstructionPlane retains its translations and rotations, including parameter dependencies. Do not combine it with offset, origin or rotation. Alternatively, specify an explicit origin in owning XYZ coordinates and a fixed rotation tuple in degrees, applied X then Y then Z about that origin. These keywords require a standard plane and zero offset.

Explicit coordinate systems support sketching, finite extrusion and revolution around a coplanar axis with fixed rotation. Loft and path patterns remain outside this supported scope.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Face-attached through cut:** {{< forge-example-link "dev" "examples/face_through/model.py" >}}

**Plate sketch:** {{< forge-example-link "dev" "examples/sketch_plate/model.py" >}}

**Explicit oblique sketch frame:** {{< forge-example-link "dev" "examples/construction_plane/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.sketch/3.json)

{{< /forge-details >}}

### Methods and operators {#sketch--methods-and-operators}

#### Sketch.chain {#sketch-chain}

**Method** — Start an open sequence of connected sketch segments.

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

**Syntax**

```python
sketch.chain(*, start)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Initial local XY point in mm.  |

**Returns:** PathBuilder. The active chain for appending more segments.

**Behavior and limitations**

Start an open chain at the specified local XY coordinates in millimeters, inside an active, empty standalone sketch.

Append connected straight lines and supported tangent arcs using line_to and tangent_arc_to. Call finish before leaving the with block. The sketch may contain only one open chain; it cannot contain other curves or patterns. Use a standard plane without explicit origin or rotation.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Contour flange:** {{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.chain/1.json)

{{< /forge-details >}}

#### PathBuilder.finish {#sketch-chain-finish}

**Method** — Complete an open sequence of connected segments.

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

**Syntax**

```python
chain.finish()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Path2D. The completed open chain.

**Behavior and limitations**

Complete the chain while its sketch is active. The starting and ending points must be different. No line is added to close the contour.

The resulting Path2D can be used after the sketch is completed, for example to define a sheet-metal contour flange.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Contour flange:** {{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.chain-finish/1.json)

{{< /forge-details >}}

#### PathBuilder.line_to {#sketch-chain-line-to}

**Method** — Append a straight segment to an open chain.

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

**Syntax**

```python
chain.line_to(end)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute local XY endpoint in mm.  |

**Returns:** PathBuilder. The active chain for appending more segments.

**Behavior and limitations**

Draw a straight segment from the current endpoint to the specified absolute local XY endpoint in millimeters. The segment must have nonzero length. Endpoint coordinates can contain parameter expressions.

The returned chain is the same chain, ready for another segment or finish.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Contour flange:** {{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.chain-line-to/1.json)

{{< /forge-details >}}

#### PathBuilder.tangent_arc_to {#sketch-chain-tangent-arc-to}

**Method** — Append a circular arc tangent to the preceding line.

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

**Syntax**

```python
chain.tangent_arc_to(end)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Fixed local XY endpoint in mm.  |

**Returns:** PathBuilder. The active chain for appending more segments.

**Behavior and limitations**

Draw a circular arc beginning at the current endpoint, tangent to the preceding straight line, and ending at the specified absolute local XY point in millimeters.

The preceding segment must be a line. The new endpoint must be fixed numeric coordinates and must differ from the arc start. Return the same chain for further segments or finish.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Contour flange:** {{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.chain-tangent-arc-to/1.json)

{{< /forge-details >}}

#### Sketch.circular_pattern {#sketch-circular-pattern}

**Method** — Repeat sketch geometry around a center.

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

**Syntax**

```python
sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| center | tuple&#91;float, float&#93; &#124; None | — | None | Fixed local center; omitted means origin.  |
| angle | Scalar | — | 360 | Signed angular extent in degrees.  |
| alignment | str | — | start | Source alignment.  |
| reversed | bool | — | False | Reverse direction.  |

**Returns:** OperationReference. The original geometry and its copies for subsequent sketch operations.

**Behavior and limitations**

Create a circular pattern of earlier geometry in the same sketch. Count includes the original and must evaluate to an integer from 2 to 500. The center is a fixed local XY point; by default it is the sketch origin.

**Angle.** Specify a nonzero signed angular extent in degrees, with magnitude at most 360. For a full circle, the angle between copies is 360 degrees divided by count. For a partial circle, divide the specified extent by count minus one, so the first and last instances span the full extent. For example, four instances over 360 degrees are spaced 90 degrees apart; four over 180 degrees are spaced 60 degrees apart.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

The returned pattern includes the original geometry and its copies.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Create an associative circular sketch pattern.:** {{< forge-example-link "dev" "examples/sketch_pattern_circular/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.circular-pattern/1.json)

{{< /forge-details >}}

#### OperationReference.exclude {#sketch-exclude}

**Method** — Select the initial grid regions except those specified.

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

**Syntax**

```python
grid.exclude(indices)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| indices | list&#91;tuple&#91;int, int&#93;&#93; | — | Required | Initial grid positions.  |

**Returns:** ProfileSelection. Selected regions for Sketch.extrude in the same sketch.

**Behavior and limitations**

Choose every circular region in the initial grid except the positions listed in indices.

The grid must be a rectangular pattern of one circle. Indices (i, j) are zero-based positions in the original grid, along the specified local pattern directions.

The selection identifies the circular regions to extrude. It does not remove or suppress curves in the sketch. Pass the result to the profiles argument of Sketch.extrude.

**Parameter changes.** The selected regions are fixed to the initial set of curves. New grid positions created by a count change are not automatically included. Deleting a selected curve can invalidate the extrusion. SolidCraft 0.74.0 warns when it omits a deleted selected region; it does not select a different curve in its place.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Cut the grid except selected circular regions:** {{< forge-example-link "dev" "examples/profile_grid_exclude/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/profile_grid_exclude/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/profile_grid_exclude/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/profile_grid_exclude/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.exclude/1.json)

{{< /forge-details >}}

#### Sketch.line {#sketch-line}

**Method** — Define a single open line in a sketch.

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

**Syntax**

```python
sketch.line(*, start, end)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Initial local XY point in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Final local XY point in mm.  |

**Returns:** Path2D. The completed open line.

**Behavior and limitations**

Create an open chain consisting of one straight segment from start to end. Both points are absolute local XY coordinates in millimeters and must differ.

This is equivalent to starting a chain, appending one line and finishing it. Complete the standalone Sketch before using the returned line as the fold line of a sheet-metal body.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Sheet-metal fold:** {{< forge-example-link "dev" "examples/sheet_fold/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.line/1.json)

{{< /forge-details >}}

#### Sketch.linear_pattern {#sketch-linear-pattern}

**Method** — Repeat sketch geometry along a straight row.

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

Distribute four circles over a fixed span of 90 mm.

```python
from cbpf import Circle2D, Sketch

with Sketch("Row") as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(seed, count=4, extent=90)
```

Repeat circles with a cyclic list of gaps.

```python
from cbpf import Circle2D, Sketch

with Sketch("Row") as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(seed, count=5, spacing_list=[10, 20, 30])
```

Fit a circle row in 80 mm with a copy at the exact end.

```python
from cbpf import Circle2D, Sketch

with Sketch("Row") as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(seed, spacing=30, extent=80, copy_at_end=True)
```

**Syntax**

```python
sketch.linear_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar &#124; None | — | None | Number including the original; omit only with spacing and extent.  |
| spacing | Scalar &#124; None | — | None | Signed nonzero pitch with count; positive pitch with extent, in mm.  |
| extent | Scalar &#124; None | — | None | Positive total first-to-last distance in mm.  |
| spacing_list | list&#91;Scalar&#93; &#124; None | — | None | Positive cyclic gaps in mm with count.  |
| copy_at_end | bool | — | False | Add the exact end position with spacing and extent.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Local in-plane direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse the row direction.  |
| auto_suppress | bool | — | False | Suppress the exclusive applied cut when a later count becomes zero.  |

**Returns:** OperationReference. The original geometry and its copies for subsequent sketch operations.

**Behavior and limitations**

Repeat earlier geometry in the same sketch along one direction. Count includes the original and must initially evaluate to an integer from 1 to 500. Count one retains the editable original.

**Distance choices.** Use count with signed nonzero spacing, positive extent, or a cyclic spacing_list of positive gaps. Alternatively, omit count and specify positive spacing and extent to derive the number of copies. Set copy_at_end=True to add an exact endpoint when the span is not divisible by the pitch. Centered rows use half the span on each side and restart cyclic gaps at the original on each side. Distances are in millimeters and can be parameter expressions. Negative spacing reverses travel independently of reversal in the count and spacing form.

**Direction.** Use Axis.X, Axis.Y or a nonzero in-plane Vector(x, y, 0). The direction is relative to the sketch, independent of its orientation in the owning coordinate system. Use rectangular_pattern for a grid with two directions.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Automatic suppression.** Set auto_suppress=True to switch off the cut made exclusively from this row when a later count change reaches zero, and restore it when the count becomes positive. The initial count must still be positive. Automatic suppression is supported only with count and scalar spacing. Supported cases are a final ordinary cut or an eligible cut on flat sheet metal before folding. Mixed sketches, chained patterns and explicit profile selections are not supported for automatic suppression.

The returned pattern includes the original geometry and its copies.

{{< forge-details "Complete examples" >}}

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

**Linear holes over a fixed extent**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 4
extent_mm = 90

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        extent=extent_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

{{< /forge-details >}}

**Linear holes:** {{< forge-example-link "dev" "examples/sketch_pattern_linear/model.py" >}}

**Linear holes over a fixed extent:** {{< forge-example-link "dev" "examples/sketch_pattern_extent/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.linear-pattern/2.json)

{{< /forge-details >}}

#### Sketch.mirror {#sketch-mirror}

**Method** — Create linked reflected copies of sketch geometry.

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

**Syntax**

```python
sketch.mirror(source, axis)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| axis | [Axis](../geometry/#geometry-axis) | — | Required | Local X or Y axis.  |

**Returns:** OperationReference. The reflected curves for subsequent sketch operations.

**Behavior and limitations**

Reflect earlier geometry in the same sketch across its local X or Y axis. The reflected curves are linked to the source by symmetry constraints, and the original curves remain in the sketch.

The returned pattern refers only to the reflected copies. Unlike a linear, rectangular or circular pattern, it excludes the original source. Mirroring the result of an earlier mirror therefore does not mirror that earlier original again.

**Parameter changes.** When a mirror or another pattern uses an earlier pattern, it refers to that pattern's initial set of curves. Curves newly created by a later count change are not automatically included.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Create linked reflected sketch curves.:** {{< forge-example-link "dev" "examples/sketch_pattern_mirror/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.mirror/1.json)

{{< /forge-details >}}

#### Sketch.rectangular_pattern {#sketch-rectangular-pattern}

**Method** — Repeat sketch geometry in a rectangular grid.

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

Use different distance choices in two directions.

```python
from cbpf import Circle2D, Sketch

with Sketch("Grid") as sketch:
    seed = Circle2D(d=4)
    sketch.rectangular_pattern(
        seed, count=(5, None), spacing=(None, 30),
        spacing_list=([10, 20, 30], None),
        extent=(None, 80), copy_at_end=(False, True),
    )
```

**Syntax**

```python
sketch.rectangular_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, alignment='start', reversed=False, suppress=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| count | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Original-inclusive counts; None for a derived-count direction.  |
| spacing | Scalar &#124; tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Shared pitch or independent pitches in mm.  |
| extent | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Independent total spans in mm.  |
| spacing_list | tuple&#91;list&#91;Scalar&#93; &#124; None, list&#91;Scalar&#93; &#124; None&#93; &#124; None | — | None | Independent cyclic gap lists in mm.  |
| copy_at_end | bool &#124; tuple&#91;bool, bool&#93; | — | False | Add exact endpoints to spacing and extent directions.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Shared or X/Y original alignment.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Shared or X/Y reversal.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial generated circle positions to suppress.  |

**Returns:** OperationReference. The original geometry and its copies for subsequent sketch operations.

**Behavior and limitations**

Create a grid of copies of earlier geometry along the sketch's local X and Y directions.

**Distance choices.** Each direction independently accepts count and signed nonzero spacing, count and positive extent, count and a cyclic list of positive gaps, or positive spacing and extent without count. Use None in a pair for an input that does not apply to that axis. A scalar spacing broadcasts to both axes. With spacing and extent, copy_at_end adds the exact endpoint if the pitch does not divide the span. Centered directions use half the span on each side for spacing and extent, and restart cyclic gaps at the original on both sides. Negative spacing reverses travel independently of reversal in the count and spacing form. All distances are in millimeters and may be expressions. Each count includes the original and the initial product must not exceed 500.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can each be supplied once for both axes or as an X/Y pair.

**Omitting instances.** Use suppress with a list of zero-based (i, j) indices to change selected generated circles to construction geometry. Indices refer to the initial grid along the specified directions. The original circle cannot be suppressed, and a suppressed grid cannot be chained into another pattern.

Surviving instances retain their construction status when parameters change. Deleted and later recreated instances lose that status. Suppression is not a dynamic complement of the selected positions. Later pattern operations refer to the initial set of curves.

The returned pattern includes the original geometry and its copies.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Create an associative rectangular sketch pattern.:** {{< forge-example-link "dev" "examples/sketch_pattern_rectangular/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/sketch_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.rectangular-pattern/1.json)

{{< /forge-details >}}

#### OperationReference.select {#sketch-select}

**Method** — Select specified regions from the initial grid.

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

**Syntax**

```python
grid.select(indices)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| indices | list&#91;tuple&#91;int, int&#93;&#93; | — | Required | Initial grid positions.  |

**Returns:** ProfileSelection. Selected regions for Sketch.extrude in the same sketch.

**Behavior and limitations**

Choose the circular regions at the specified initial grid indices. Other regions are not selected.

The grid must be a rectangular pattern of one circle. Indices (i, j) are zero-based positions in the original grid, along the specified local pattern directions.

The selection identifies the circular regions to extrude. It does not remove or suppress curves in the sketch. Pass the result to the profiles argument of Sketch.extrude.

**Parameter changes.** The selected regions are fixed to the initial set of curves. New grid positions created by a count change are not automatically included. Deleting a selected curve can invalidate the extrusion. SolidCraft 0.74.0 warns when it omits a deleted selected region; it does not select a different curve in its place.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Cut only two selected circular regions:** {{< forge-example-link "dev" "examples/profile_grid_select/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/profile_grid_select/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/profile_grid_select/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/profile_grid_select/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/sketch.select/1.json)

{{< /forge-details >}}

