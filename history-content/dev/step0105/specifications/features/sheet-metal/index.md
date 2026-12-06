---
title: "Native sheet creation"
---

Create native sheet material from one closed blank.

Snapshot **step0105** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Editable sheet blank

```python
from forge import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_blank/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_blank/verification.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_blank/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-sheet-blank" "Blank" >}} | Consume one completed standalone closed XY sketch as a sheet blank. The thickness and default inside radius are positive length expressions; the K-factor is a unitless expression strictly between zero and one.  |
| {{< forge-anchor "spec-sheet-contour" "Contour" >}} | Author one open connected chain with straight segments and tangent arcs after a straight segment. A tangent arc endpoint is fixed numeric. Create a contour flange along the completed chain with positive distance, explicit rule and optional flip or reverse. Do not close the chain or replace the sheet with an ordinary solid extrusion.  |
| {{< forge-anchor "spec-sheet-fold" "Fold" >}} | Fold existing sheet material along a completed one-line sketch or two fixed points, with an editable angle and exact fixed-side intent. Preserve the sheet receiver and native rule.  |
| {{< forge-anchor "spec-sheet-edge-flange" "Edge flange" >}} | Add an edge flange to existing sheet material using fixed XYZ edge picks, positive height and authored angle. Preserve native defaults for omitted options and the exact receiver.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0105**

Qualified source: `c06504385e6d474b3f7a582571847193ea3c0574`

Qualification: **passed**

### Features

#### sheet_metal {#features-sheet-metal}

Create a sheet body with its explicit native sheet rule, not an ordinary solid extrusion. The first parity slice requires a completed standalone unrotated and unshifted XY Sketch with one closed profile, no patterns, and one standalone sheet root. Thickness and bend radius are positive lengths; K-factor is a unitless ratio strictly between zero and one. Rule dimensions preserve editable parameters. Fold and other continuation features are separate capabilities.


```python
sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')
```

**Usage**

Create a rectangular sheet blank.

```python
from forge import Rectangle2D, Sketch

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
from forge import Rectangle2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/features.sheet-metal/1.json)

### Sketch

#### chain {#sketch-chain}

Only one standalone unmixed sketch chain; no explicit origin or rotation. Start inside the Sketch context.


```python
sketch.chain(*, start)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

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
from forge import Plane, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/sketch.chain/1.json)

#### line_to {#sketch-chain-line-to}

Preserve the authored absolute endpoint. The segment begins at the preceding endpoint.


```python
chain.line_to(end)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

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
from forge import Plane, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/sketch.chain-line-to/1.json)

#### tangent_arc_to {#sketch-chain-tangent-arc-to}

The preceding segment must be straight. The endpoint must be fixed numeric geometry; the arc starts at the preceding line endpoint.


```python
chain.tangent_arc_to(end)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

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
from forge import Plane, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/sketch.chain-tangent-arc-to/1.json)

#### finish {#sketch-chain-finish}

Complete inside the active Sketch context. The first and last points must differ; no closing segment is inserted.


```python
chain.finish()
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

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
from forge import Plane, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/sketch.chain-finish/1.json)

### Features

#### contour_flange {#features-contour-flange}

Consume the exact completed open chain after leaving the Sketch context. One standalone sheet root; explicit named rule. No ordinary extrusion fallback.


```python
contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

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
from forge import Plane, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/features.contour-flange/1.json)

### Sketch

#### line {#sketch-line}

Reuse the open chain lifecycle. Finish inside the standalone Sketch context and consume the exact completed sketch in a native fold.


```python
sketch.line(*, start, end)
```

**Usage**

Create a sheet with a sketch-defined fold.

```python
from forge import Rectangle2D, Sketch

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
from forge import Rectangle2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/sketch.line/1.json)

### Features

#### fold {#features-fold}

Consume a completed standalone Sketch.line or two fixed XY/XYZ points. Retain the native sheet rule and exact source body; angle is editable. One standalone linear sheet history; general solid compositions are deferred.


```python
shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)
```

**Usage**

Fold a rectangular sheet.

```python
from forge import Rectangle2D, Sketch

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
from forge import Rectangle2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/features.fold/1.json)

#### flange {#features-flange}

Use fixed XYZ picks on the sheet edges and positive height. Native edge angles must be positive in this qualified backend slice; signed production parity remains under investigation. Unprovided options retain native defaults.


```python
shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)
```

**Usage**

Add an edge flange.

```python
from forge import Rectangle2D, Sketch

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
from forge import Rectangle2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/api-examples/features.flange/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native {#bks-sc-sheet-native}

Use native sheet.manage_rules and sheet.flange, with explicit rule and observed sketch identity. For a contour, bind the ordered observed curve IDs and resolve tangent arcs from the observed preceding line. Validate the rule and exact new-body transition. Qualify standalone single-sheet roots first; shared document rule ownership remains deferred. 

Realizes: [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour)

#### solidcraft · Continuation {#bks-sc-sheet-continuation}

Use native sheet.fold or sheet.flange(type=edge) with the observed receiver and observed fold sketch curve if applicable. Retain the original rule and require exactly one changed receiver with valid native feature identity; no created or removed body. 

Realizes: [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange)

{{< /forge-details >}}

## Verification evidence

**6 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0105** · Qualification: **passed**

Qualified source: `c06504385e6d474b3f7a582571847193ea3c0574`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.54.1.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-sc-sheet-blank-edit" "Sheet blank edit" "Forge native" "ok" "1 passed" >}}

Save, reopen, edit and restore one rectangular sheet blank.

**Acceptance criteria**

- Native rule and base flange are used rather than solid extrusion.
- Actual thickness, closed body volume, independent bounds and flat size match.
- Flat pattern reports the explicit rule and K-factor and no bends.

Verification ID: `VER-SC-SHEET-BLANK-EDIT`

Verifies: [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native)

Owner: integration.forge

Test: **[TEST-SC-SHEET-BLANK-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c06504385e6d474b3f7a582571847193ea3c0574/tests/integration/forge/test_sheet_metal_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_sheet_blank_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-contour-edit" "Sheet contour edit" "Forge native" "ok" "1 passed" >}}

Save and reopen the production line, tangent arc and line contour.

**Acceptance criteria**

- The exact three observed curves and explicit named rule are consumed.
- Width and height edits give independent geometric volume changes.
- Actual thickness and measured inside bend radius agree with authored geometry.
- Flat inspection confirms rule and thickness; bend allowance remains unqualified.

Verification ID: `VER-SC-SHEET-CONTOUR-EDIT`

Verifies: [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour), [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native)

Owner: integration.forge

Test: **[TEST-SC-SHEET-CONTOUR-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c06504385e6d474b3f7a582571847193ea3c0574/tests/integration/forge/test_sheet_metal_native.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_sheet_contour_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-example" "Sheet example" "Forge native" "ok" "2 passed" >}}

Execute each canonical public sheet example against the native runtime.

**Acceptance criteria**

- Actual neutral intent equals committed expected IR.
- Native sheet geometry and rule observations satisfy the same independent measurements.
- Retain the example source, IR, execution ID, measured verification and preview evidence.

Verification ID: `VER-SC-SHEET-EXAMPLE`

Verifies: `features.sheet-metal`, `features.contour-flange`, [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour)

Owner: integration.forge

Test: **[TEST-SC-SHEET-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c06504385e6d474b3f7a582571847193ea3c0574/tests/integration/forge/test_sheet_metal_native.py#L103)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_documented_sheet_example&#91;sheet_blank&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_sheet_metal_native.py::test_documented_sheet_example&#91;sheet_contour&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-fold-edit" "Sheet fold edit" "integration.backend" "ok" "2 passed" >}}

Native fixed and associative fold with independent saved edits.

**Acceptance criteria**

- One exact receiver and one rule, no synthetic solid.
- Formed bounds, volume, flat size and bend allowance match independent geometry.
- Saved angle and sketch-line edits remain associative.

Verification ID: `VER-SC-SHEET-FOLD-EDIT`

Verifies: [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend

Test: **[TEST-SC-SHEET-FOLD-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c06504385e6d474b3f7a582571847193ea3c0574/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L24)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_fold_saved_edits&#91;fixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_fold_saved_edits&#91;sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-edge-edit" "Sheet edge edit" "integration.backend" "ok" "1 passed" >}}

Native full-width edge flange with saved height and angle edits.

**Acceptance criteria**

- Preserve the receiver and explicit original rule.
- Formed bounds, volume, flat size, radius and bend allowance match independent geometry.

Verification ID: `VER-SC-SHEET-EDGE-EDIT`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend

Test: **[TEST-SC-SHEET-EDGE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c06504385e6d474b3f7a582571847193ea3c0574/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L82)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_edge_flange_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-continuation-example" "Sheet continuation example" "Forge native" "ok" "2 passed" >}}

Execute canonical public fold and edge-flange examples.

**Acceptance criteria**

- Authored IR matches the independently committed expected intent.
- Native closed body and independent geometric reference agree.
- Retain model, execution, verification, saved design and preview.

Verification ID: `VER-SC-SHEET-CONTINUATION-EXAMPLE`

Verifies: `sketch.line`, `features.fold`, `features.flange`, [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange)

Owner: integration.forge

Test: **[TEST-SC-SHEET-CONTINUATION-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c06504385e6d474b3f7a582571847193ea3c0574/tests/integration/forge/test_public_sheet_continuation.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_sheet_continuation&#91;sheet_edge_flange&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_sheet_continuation&#91;sheet_fold&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0105/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SHEET-BLANK`](#spec-sheet-blank) | Blank | `REQ-013`, `REQ-014` |
| [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour) | Contour | `REQ-013`, `REQ-014` |
| [`SPEC-SHEET-FOLD`](#spec-sheet-fold) | Fold | `REQ-013`, `REQ-014` |
| [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange) | Edge flange | `REQ-013`, `REQ-014` |
| [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native) | Native | [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour) |
| [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation) | Continuation | [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange) |

{{< /forge-details >}}

