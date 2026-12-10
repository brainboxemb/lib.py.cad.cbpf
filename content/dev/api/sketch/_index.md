---
title: "Sketch"
---


## Reference {#modeling-api}

Snapshot: **step0137**

Qualified source: `8a2337a31e9a4fe2fd70e69caf13a53ecd5f2d90`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Sketch — Standalone calls

#### Sketch {#sketch-sketch}

**Constructor** — Collect ordered 2D geometry on a plane, datum or native face.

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
Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Sketch | User-facing name.  |
| plane | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) &#124; [Reference](../geometry/#geometry-reference) &#124; Face | — | Plane.XY | Named plane, datum or native face reference.  |
| offset | Scalar | mm | 0 | Signed standard-plane normal displacement.  |
| origin | tuple&#91;Scalar, Scalar, Scalar&#93; &#124; None | mm | None | Explicit owner-local XYZ coordinates.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | deg | None | Fixed owner-axis XYZ rotation.  |

**Returns:** Sketch. The authored object.

**Behavior and limitations**

Collect ordered 2D geometry on a named plane. Sketch coordinates are local to the selected plane. A cardinal Shape datum supplies a construction frame; Shape.face(Faces.TOP) supplies an actual native support. Face sketch coordinates use the native attachment frame. No implicit modification or Boolean. For finite standard-plane extrusions, the normal-axis cap datums retain the authored scalar extent: XY top/bottom, XZ front/back, YZ right/left. A historical cap remains owned by the original extrusion when a later finite join or cut modifies the exact same material history. It does not select a current outer face. Single unpatterned rectangle, rounded rectangle and circle extrusions also retain exact side extrema. Literal rigid rotation carries the authored cardinal frame with the body. For extrusion-derived unions of supported operands with matching support normals, the current datum uses the exact symbolic outer support of both operands. Arbitrary contour sides, symbolic angular bases and general cut extrema remain unsupported. Entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced. Standard-plane offset follows the right-handed normal (XZ normal is -Y). Reusable transformed Plane values retain authored XYZ moves and rotation dependencies; do not combine them with the legacy offset, origin or rotation keywords. Explicit origin is an owner-local XYZ length tuple; rotation is a fixed XYZ degree tuple applied X then Y then Z about that origin. Both require a standard plane and zero offset. Explicit frames support sketch, finite extrusion and revolution with fixed rotation and a coplanar axis. Loft and path patterns are deferred.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "dev" "examples/face_through/model.py" >}}

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

{{< forge-example-link "dev" "examples/sketch_plate/model.py" >}}

**Explicit oblique sketch frame**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Tilted", plane=Plane.XY, origin=(2, 3, 8), rotation=(0, 45, 0)) as sketch:
    Rectangle2D(12, 6)

model = sketch.extrude(4, name="Prism")
```

{{< forge-example-link "dev" "examples/construction_plane/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.sketch/3.json)

### Sketch — Methods and operators

#### Sketch.chain {#sketch-chain}

**Method** — Start an open connected sketch chain.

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

**Returns:** SketchChain. The authored SketchChain result.

**Behavior and limitations**

Only one standalone unmixed sketch chain; no explicit origin or rotation. Start inside the Sketch context.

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

{{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.chain/1.json)

#### SketchChain.finish {#sketch-chain-finish}

**Method** — Complete the open connected chain.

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

**Returns:** OpenSketchChain. The authored OpenSketchChain result.

**Behavior and limitations**

Complete inside the active Sketch context. The first and last points must differ; no closing segment is inserted.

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

{{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.chain-finish/1.json)

#### SketchChain.line_to {#sketch-chain-line-to}

**Method** — Append a connected straight segment.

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

**Returns:** SketchChain. The authored SketchChain result.

**Behavior and limitations**

Preserve the authored absolute endpoint. The segment begins at the preceding endpoint.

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

{{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.chain-line-to/1.json)

#### SketchChain.tangent_arc_to {#sketch-chain-tangent-arc-to}

**Method** — Append a tangent arc after a line.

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

**Returns:** SketchChain. The authored SketchChain result.

**Behavior and limitations**

The preceding segment must be straight. The endpoint must be fixed numeric geometry; the arc starts at the preceding line endpoint.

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

{{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.chain-tangent-arc-to/1.json)

#### Sketch.circular_pattern {#sketch-circular-pattern}

**Method** — Create an associative circular sketch pattern.

**Usage**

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
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Original-inclusive count.  |
| center | tuple&#91;float, float&#93; &#124; None | — | None | Fixed local center; omitted means origin.  |
| angle | Scalar | — | 360 | Signed angular extent in degrees.  |
| alignment | str | — | start | Source alignment.  |
| reversed | bool | — | False | Reverse direction.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

**Behavior and limitations**

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. The original is included. Full rotations divide the angle by count; partial rotations divide it by count minus one. Center is fixed XY.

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

{{< forge-example-link "dev" "examples/sketch_pattern_circular/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.circular-pattern/1.json)

#### SketchPattern.exclude {#sketch-exclude}

**Method** — Select the complement of initial grid positions.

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

**Returns:** SketchProfileSelection. Owner-local profile selection for Sketch.extrude.

**Behavior and limitations**

Select exact normal disk regions from a rectangular single-circle grid. Indices are zero-based in the initial grid along authored directions. This selects fixed native curve identities, not pattern suppression. Newly generated positions are not added after edits. Deleting selected curves can invalidate the extrusion.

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

{{< forge-example-link "dev" "examples/profile_grid_exclude/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/profile_grid_exclude/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/profile_grid_exclude/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/profile_grid_exclude/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.exclude/1.json)

#### Sketch.line {#sketch-line}

**Method** — Create a finished straight open sketch line.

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

**Returns:** OpenSketchChain. The exact finished owner-local line.

**Behavior and limitations**

Reuse the open chain lifecycle. Finish inside the standalone Sketch context and consume the exact completed sketch in a native fold.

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

{{< forge-example-link "dev" "examples/sheet_fold/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.line/1.json)

#### Sketch.linear_pattern {#sketch-linear-pattern}

**Method** — Create an associative row of sketch geometry.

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

**Syntax**

```python
sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Local in-plane direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse the row direction.  |
| auto_suppress | bool | — | False | Suppress the exclusive applied cut when a later count becomes zero.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

**Behavior and limitations**

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Count includes the original. Count and pitch may be symbolic. Direction is local to the sketch, independent of its world plane. Axis.X and Axis.Y are principal directions; Vector(x, y, 0) permits arbitrary nonzero in-plane directions. Alignment locates the original. For a two-direction grid use rectangular_pattern instead. With auto_suppress=True, a later zero count suppresses the exclusive applied cut and a positive count restores it. Initial count must be positive. Supports a final ordinary cut or an eligible pre-fold sheet cut only; mixed sketches, chained patterns and explicit profile selections are rejected.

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

{{< forge-example-link "dev" "examples/sketch_pattern_linear/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.linear-pattern/1.json)

#### Sketch.mirror {#sketch-mirror}

**Method** — Mirror sketch curves with native symmetry constraints.

**Usage**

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
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| axis | [Axis](../geometry/#geometry-axis) | — | Required | Local X or Y axis.  |

**Returns:** SketchPattern. Owner-local reflected copies for later sketch operations.

**Behavior and limitations**

Creates constrained copies across local Axis.X or Axis.Y. Source geometry and generated curves remain distinct. The returned handle refers only to the reflected copies; a linear, rectangular or circular pattern handle includes its original source. Mirroring an earlier mirror therefore does not mirror the earlier original again. Native chained operations bind initial observed curve identities; newly added instances after count edits are not implied.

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

{{< forge-example-link "dev" "examples/sketch_pattern_mirror/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.mirror/1.json)

#### Sketch.rectangular_pattern {#sketch-rectangular-pattern}

**Method** — Create an associative rectangular sketch pattern.

**Usage**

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

**Syntax**

```python
sketch.rectangular_pattern(source, *, count, spacing, alignment='start', reversed=False, suppress=None)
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

**Behavior and limitations**

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Count=(nx, ny) follows local X/Y of the existing Sketch plane. Counts include the original and may be symbolic. A scalar spacing uses the same pitch in both directions; spacing=(dx, dy) sets unequal pitches. Alignment and reversal accept a shared value or an X/Y pair. For one direction use linear_pattern. Later operations bind initial curves. suppress omits selected generated circle instances via construction geometry. Initial zero-based indices increase along the authored local directions. Surviving instances retain construction across native edits. Deleted and recreated instances lose suppression. Seed suppression and chaining a suppressed grid are rejected. This is not a dynamic complement.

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

{{< forge-example-link "dev" "examples/sketch_pattern_rectangular/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/sketch_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.rectangular-pattern/1.json)

#### SketchPattern.select {#sketch-select}

**Method** — Select initial grid positions.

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

**Returns:** SketchProfileSelection. Owner-local profile selection for Sketch.extrude.

**Behavior and limitations**

Select exact normal disk regions from a rectangular single-circle grid. Indices are zero-based in the initial grid along authored directions. This selects fixed native curve identities, not pattern suppression. Newly generated positions are not added after edits. Deleting selected curves can invalidate the extrusion.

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

{{< forge-example-link "dev" "examples/profile_grid_select/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/profile_grid_select/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/profile_grid_select/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/examples/profile_grid_select/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4c1af8616343d218bccca31147ede736851fd3c4/current/step0137/api-examples/sketch.select/1.json)

