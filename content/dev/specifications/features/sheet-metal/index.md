---
title: "Native sheet creation"
sidebar:
  exclude: true
excludeSearch: true
---

Create a sheet-metal blank from a closed sketch.

Snapshot **step0195** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Editable sheet blank

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-sheet-blank" "Blank" >}} | Consume one completed standalone closed XY sketch as a sheet blank. The thickness and default inside radius are positive length expressions; the K-factor is a unitless expression strictly between zero and one.  |
| {{< forge-anchor "spec-sheet-contour" "Contour" >}} | Author one open connected chain with straight segments and tangent arcs after a straight segment. A tangent arc endpoint is fixed numeric. Create a contour flange along the completed chain with positive distance, explicit rule and optional flip or reverse. Do not close the chain or replace the sheet with an ordinary solid extrusion.  |
| {{< forge-anchor "spec-sheet-fold" "Fold" >}} | Fold existing sheet material along a completed one-line sketch or two fixed points, with an editable angle and exact fixed-side intent. Preserve the sheet receiver and native rule.  |
| {{< forge-anchor "spec-sheet-edge-flange" "Edge flange" >}} | Add an edge flange to existing sheet material using fixed XYZ edge picks, exact cardinal Anchor/Edges pairs, or original named straight profile segments with explicit top/bottom skin and ordered unions. Resolve each selection to a straight sheet boundary on the current receiver; top/bottom are relative to the original sketch normal. Reject absent, split, ambiguous, opposite-skin or unsupported selection. Preserve positive height, authored angle, native defaults and receiver.  |
| {{< forge-anchor "spec-sheet-hem" "Hem" >}} | Fold existing sheet edges back through 180 degrees with fixed XYZ picks, cardinal pairs or explicit named single-skin profiles under the same boundary-selection contract as an edge flange. Preserve positive length, optional gap, flip and the exact receiver.  |
| {{< forge-anchor "spec-sheet-path-flange" "Path flange" >}} | Consume an exact completed line-only open sketch chain and fixed XYZ edge pick, with optional positive bend radius. Retain the receiver.  |
| {{< forge-anchor "spec-sheet-perforate" "Perforate" >}} | Annotate manufacturing perforations with positive diameter, pitch, optional margin and staggered or square pattern. Preserve the physical boundary representation; report the net material and flat hole field.  |
| {{< forge-anchor "spec-sheet-cut-pattern" "Cut pattern" >}} | Cut physical disjoint through openings in one original flat sheet with one detached XY multi-profile extrusion. Repeat that exact applied cut as a native rectangular feature pattern, then fold the same receiver. Preserve rule, thickness and editable count and pitch; do not replace physical openings by a manufacturing annotation or whole-body copies.  |
| {{< forge-anchor "spec-sheet-component" "Component" >}} | One supported linear sheet history shall be usable as the sole local sheet root of a reusable component. Linked occurrences shall retain the native sheet definition and independent rigid placement.  |
| {{< forge-anchor "spec-sheet-physical-cut" "Physical cut" >}} | Existing ordinary Hole, CounterboreHole and direct cylinder and sketch extrusion cuts shall be usable on native sheet material in qualified sequences before or after forming. Preserve true cut and pocket geometry, the exact native sheet history and receiver ownership.  |
| {{< forge-anchor "spec-sheet-independent-sketch-patterns" "Independent sketch patterns" >}} | Use independent original-inclusive linear sketch patterns in a direct full-depth cut on flat sheet stock. Preserve associative counts and exact physical profiles through later native folds and saved edits. |
| {{< forge-anchor "spec-sheet-mixed-owner" "Mixed owner" >}} | Multiple independent native sheets and ordinary solids may share one functional component. Preserve each sheet's own rule, native linear history, final rigid placement and flat pattern. Linked occurrences share the definition without fusing its bodies. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0195**

Qualified source: `ea1969e10e9b1f842f2fb8b08a6f0df76257216c`

Qualification: **passed**

### Features

#### sheet_metal {#features-sheet-metal}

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

**Returns:** Shape3D. The flat sheet body with its sheet rule.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.sheet-metal/1.json)

### Sketch

#### chain {#sketch-chain}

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

**Returns:** PathBuilder. The active chain for appending more segments.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/sketch.chain/1.json)

#### line_to {#sketch-chain-line-to}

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

**Returns:** PathBuilder. The active chain for appending more segments.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/sketch.chain-line-to/1.json)

#### tangent_arc_to {#sketch-chain-tangent-arc-to}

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

**Returns:** PathBuilder. The active chain for appending more segments.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/sketch.chain-tangent-arc-to/1.json)

#### finish {#sketch-chain-finish}

Complete the chain while its sketch is active. The starting and ending points must be different. No line is added to close the contour.

The resulting Path2D can be used after the sketch is completed, for example to define a sheet-metal contour flange.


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

**Returns:** Path2D. The completed open chain.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/sketch.chain-finish/1.json)

### Features

#### contour_flange {#features-contour-flange}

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

**Returns:** Shape3D. The formed sheet body.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.contour-flange/1.json)

### Sketch

#### line {#sketch-line}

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

**Returns:** Path2D. The completed open line.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/sketch.line/1.json)

### Features

#### fold {#features-fold}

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
| line | Path2D &#124; tuple&#91;FixedPoint, FixedPoint&#93; &#124; list&#91;FixedPoint&#93; | — | Required | Exact sketch line or two fixed points.  |
| angle | Scalar | deg | 90 | Nonzero signed bend angle below 180 degrees.  |
| fixed | FixedPoint &#124; None | — | None | Fixed-side XY or XYZ point.  |
| position | str | — | centerline | Centerline, start, end or mould.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape3D. The sheet with its added bend.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.fold/1.json)

#### flange {#features-flange}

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
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](../../../api/geometry/#geometry-anchor) &#124; [Edges](../../../api/geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| height | Scalar | mm | Required | Positive flange height.  |
| angle | Scalar | deg | 90 | Bend angle.  |
| height_from | str &#124; None | — | None | Outer, inner or tangent.  |
| position | str &#124; None | — | None | Inside, outside, middle, material_outside or tangent.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape3D. The sheet with its added edge flanges.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.flange/1.json)

#### hem {#features-hem}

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
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](../../../api/geometry/#geometry-anchor) &#124; [Edges](../../../api/geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| length | Scalar | mm | Required | Positive hem length.  |
| gap | Scalar &#124; None | mm | None | Optional positive gap.  |
| flip | bool | — | False | Reverse hem direction.  |

**Returns:** Shape3D. The sheet with its added hems.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.hem/1.json)

#### path_flange {#features-path-flange}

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
| path | Path2D | — | Required | Completed owned line-only chain.  |
| radius | Scalar &#124; None | mm | None | Optional positive bend radius.  |

**Returns:** Shape3D. The sheet with its added path flange.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.path-flange/1.json)

#### perforate {#features-perforate}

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

**Returns:** Shape3D. The sheet with its manufacturing perforation pattern.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/api-examples/features.perforate/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native {#bks-sc-sheet-native}

Use native sheet.manage_rules and sheet.flange, with explicit rule and observed sketch identity. For a contour, bind the ordered observed curve IDs and resolve tangent arcs from the observed preceding line. Validate the rule and exact new-body transition. A component-owned sheet uses the observed active definition. Separate physical rules on document-name collisions without changing existing rules. 

Realizes: [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour)

#### solidcraft · Continuation {#bks-sc-sheet-continuation}

Use native sheet.fold or sheet.flange(type=edge) with the observed receiver and observed fold sketch curve if applicable. Retain the original rule and require exactly one changed receiver with valid native feature identity; no created or removed body. Cardinal sheet selections bind exact adjacent skin/rim faces and straight edge midpoints on one current, body-qualified topology snapshot; resolve ordered unions before mutation and reject ambiguous or invalid observations. Named selections reuse observed native sketch curve IDs and exact original skin/rim edge identities. Rebind the surviving exact unsplit identity on the current receiver before the operation. The native flange owns the persistent edge identities. 

Realizes: [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange)

#### solidcraft · Additional continuation {#bks-sc-sheet-additional-continuation}

Use native sheet.hem and sheet.path_flange on the exact receiver, retaining the original rule. Path flange binds the observed sketch and 1 to 64 distinct straight curves. Hem reuses the same exact cardinal and named boundary binding as an edge flange; path flange remains fixed-pick only. Validate exactly one changed receiver and native feature identity, without created or removed bodies. 

Realizes: [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`SPEC-SHEET-PATH-FLANGE`](#spec-sheet-path-flange)

#### solidcraft · Perforation {#bks-sc-sheet-perforation}

Use native sheet.perforate in default annotate mode. Reject pitch not greater than diameter before execution. Require retained body inventory, no geometric effects, and one new flat-pattern field with exact feature identity and dimensions before recording the transition. 

Realizes: [`SPEC-SHEET-PERFORATE`](#spec-sheet-perforate)

#### solidcraft · Cut pattern {#bks-sc-sheet-cut-pattern}

Reuse the direct native solid.extrude cut and exact observed feature identity for one rectangular feature pattern, then sheet.fold on the same linear receiver. Preserve the existing single-body response gates. Reject unrelated Boolean, detached tool body and whole-body histories. 

Realizes: [`SPEC-SHEET-CUT-PATTERN`](#spec-sheet-cut-pattern)

#### solidcraft · Component {#bks-sc-sheet-component}

Native sheet creation shall bind its explicit rule and observed sketch in the active component definition. Verify exact native body membership, preserve independent document rules on collisions, and retain the same body through cut, feature pattern, fold and linked occurrences. 

Realizes: [`SPEC-SHEET-COMPONENT`](#spec-sheet-component)

#### solidcraft · Physical cut {#bks-sc-sheet-physical-cut}

Reuse the ordinary native solid.hole, solid.cylinder and solid.extrude cut commands with the exact observed sheet target and existing feature identity gates. Require one changed receiver and no created or removed body; retain sheet rule, formed and flat geometry and parameter edits. 

Realizes: [`SPEC-SHEET-PHYSICAL-CUT`](#spec-sheet-physical-cut)

#### solidcraft · Independent sketch patterns {#bks-sc-sheet-independent-sketch-patterns}

Reuse the native sketch pattern translator and direct all-profile cut on the exact flat sheet receiver. No detached tool or whole-body copy.

Realizes: [`SPEC-SHEET-INDEPENDENT-SKETCH-PATTERNS`](#spec-sheet-independent-sketch-patterns)

#### solidcraft · Mixed owner {#bks-sc-sheet-mixed-owner}

Validate per-sheet receiver chains and native component membership. Retain explicit rules on collisions; final native rigid move and rotate preserve the sheet receiver. Reject unqualified cross-body sheet operations and forming after final placement.

Realizes: [`SPEC-SHEET-MIXED-OWNER`](#spec-sheet-mixed-owner)

{{< /forge-details >}}

## Verification evidence

**22 verification obligations** · 12 functional specifications · 9 backend specifications

Snapshot: **step0195** · Qualification: **passed**

Qualified source: `ea1969e10e9b1f842f2fb8b08a6f0df76257216c`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.79.0.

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

Test: **[TEST-SC-SHEET-BLANK-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/forge/test_sheet_metal_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_sheet_blank_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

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

Test: **[TEST-SC-SHEET-CONTOUR-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/forge/test_sheet_metal_native.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_sheet_contour_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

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

Test: **[TEST-SC-SHEET-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/forge/test_sheet_metal_native.py#L103)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_documented_sheet_example&#91;sheet_blank&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_sheet_metal_native.py::test_documented_sheet_example&#91;sheet_contour&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-fold-edit" "Sheet fold edit" "SolidCraft native" "ok" "2 passed" >}}

Native fixed and associative fold with independent saved edits.

**Acceptance criteria**

- One exact receiver and one rule, no synthetic solid.
- Formed bounds, volume, flat size and bend allowance match independent geometry.
- Saved angle and sketch-line edits remain associative.

Verification ID: `VER-SC-SHEET-FOLD-EDIT`

Verifies: [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-FOLD-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L293)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_fold_saved_edits&#91;fixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_fold_saved_edits&#91;sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-edge-edit" "Sheet edge edit" "SolidCraft native" "ok" "1 passed" >}}

Native full-width edge flange with saved height and angle edits.

**Acceptance criteria**

- Preserve the receiver and explicit original rule.
- Formed bounds, volume, flat size, radius and bend allowance match independent geometry.

Verification ID: `VER-SC-SHEET-EDGE-EDIT`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-EDGE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L358)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_edge_flange_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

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

Test: **[TEST-SC-SHEET-CONTINUATION-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/forge/test_public_sheet_continuation.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_sheet_continuation&#91;sheet_edge_flange&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_sheet_continuation&#91;sheet_fold&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-hem-edit" "Sheet hem edit" "SolidCraft native" "ok" "1 passed" >}}

Native hem with saved length and gap edits.

**Acceptance criteria**

- Preserve receiver, one rule and closed geometry.
- Formed bounds, net volume, flat size and 180 degree bend agree.
- Gap changes inner radius and developed length independently.

Verification ID: `VER-SC-SHEET-HEM-EDIT`

Verifies: [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`BKS-SC-SHEET-ADDITIONAL-CONTINUATION`](#bks-sc-sheet-additional-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-HEM-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L494)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_hem_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-path-edit" "Sheet path edit" "SolidCraft native" "ok" "1 passed" >}}

Native path flange with saved endpoint and radius edits.

**Acceptance criteria**

- Exact observed sketch and curve IDs bind to the existing receiver.
- Formed bounds, volume, flat size, radius and bend allowance agree.

Verification ID: `VER-SC-SHEET-PATH-EDIT`

Verifies: [`SPEC-SHEET-PATH-FLANGE`](#spec-sheet-path-flange), [`BKS-SC-SHEET-ADDITIONAL-CONTINUATION`](#bks-sc-sheet-additional-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-PATH-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L533)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_path_flange_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-perforate-edit" "Sheet perforate edit" "SolidCraft native" "ok" "1 passed" >}}

Native manufacturing annotation with saved hole-field edits.

**Acceptance criteria**

- Physical body identity, bounds and six B-rep faces are retained.
- Perforation field count, diameter and independent open area agree.
- Net material volume follows saved diameter, pitch and margin edits.

Verification ID: `VER-SC-SHEET-PERFORATE-EDIT`

Verifies: [`SPEC-SHEET-PERFORATE`](#spec-sheet-perforate), [`BKS-SC-SHEET-PERFORATION`](#bks-sc-sheet-perforation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-PERFORATE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L590)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_perforate_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-additional-example" "Sheet additional example" "Forge native" "ok" "3 passed" >}}

Execute the three canonical public native sheet examples.

**Acceptance criteria**

- Authored IR matches the independently committed expected intent.
- Native body and manufacturing measurements match independent geometry.
- Retain model, execution, verification, saved design and preview.

Verification ID: `VER-SC-SHEET-ADDITIONAL-EXAMPLE`

Verifies: `features.hem`, `features.path-flange`, `features.perforate`, [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`SPEC-SHEET-PATH-FLANGE`](#spec-sheet-path-flange), [`SPEC-SHEET-PERFORATE`](#spec-sheet-perforate)

Owner: integration.forge

Test: **[TEST-SC-SHEET-ADDITIONAL-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/forge/test_public_sheet_continuation.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_additional_sheet_continuation&#91;sheet_hem&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_additional_sheet_continuation&#91;sheet_path_flange&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_sheet_continuation.py::test_documented_additional_sheet_continuation&#91;sheet_perforate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-cut-pattern-edit" "Sheet cut pattern edit" "SolidCraft native" "ok" "1 passed" >}}

Native physical mixed openings, rectangular feature pattern, fold and saved count/pitch edits.

**Acceptance criteria**

- One exact sheet receiver, one direct cut and one observed feature source; no annotation or tool bodies.
- Independent mixed-profile volume and every round/slot cylinder station agree.
- Native thickness, rule, bend and developed dimensions remain valid through saved edits.

Verification ID: `VER-SC-SHEET-CUT-PATTERN-EDIT`

Verifies: [`SPEC-SHEET-CUT-PATTERN`](#spec-sheet-cut-pattern), [`BKS-SC-SHEET-CUT-PATTERN`](#bks-sc-sheet-cut-pattern)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-CUT-PATTERN-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L646)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_cut_pattern_fold_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-component-edit" "Sheet component edit" "SolidCraft native" "ok" "7 passed" >}}

Native assembly with two independent sheet definitions, a linked copy, cut/pattern/fold and saved count edits.

**Acceptance criteria**

- Exact component membership, linked definition and independent physical rules.
- Three closed physical occurrences with analytic volumes and world bounds.
- Native thickness, developed dimensions and bend remain valid through edit and reopen.

Verification ID: `VER-SC-SHEET-COMPONENT-EDIT`

Verifies: [`SPEC-SHEET-COMPONENT`](#spec-sheet-component), [`BKS-SC-SHEET-COMPONENT`](#bks-sc-sheet-component)

Owner: integration.backend.solidcraft

Test: **[TEST-ASSEMBLY-SHEET-BASE-EFFECTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_assembly_effects.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_assembly_effects.py::test_sheet_base_component_effects | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-ASSEMBLY-SHEET-BASE-REBUILD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_assembly_effects.py#L56)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_assembly_effects.py::test_sheet_after_completed_definitions&#91;material&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_assembly_effects.py::test_sheet_after_completed_definitions&#91;rename&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-ADAPTER-ASSEMBLY-COMPLETED-EFFECTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_assembly_effects.py#L469)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_assembly_effects.py::test_adapter_completed_definition_effects&#91;pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_assembly_effects.py::test_adapter_completed_definition_effects&#91;sheet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-SC-SHEET-COMPONENT-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L730)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_components_saved_edits&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_components_saved_edits&#91;2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-physical-cut-edit" "Sheet physical cut edit" "SolidCraft native" "ok" "2 passed" >}}

Native ordinary underside counterbore before fold, then direct single-profile cut and cylinder cut of formed wall; saved edits.

**Acceptance criteria**

- Exact receiver remains closed and retains native sheet history in standalone and component-owned forms.
- Analytic removed volume, formed bounds, three physical openings and actual underside pocket depth agree.
- Parameter edit and restore, native save and reopen preserve the exact rule and bend.

Verification ID: `VER-SC-SHEET-PHYSICAL-CUT-EDIT`

Verifies: [`SPEC-SHEET-PHYSICAL-CUT`](#spec-sheet-physical-cut), [`BKS-SC-SHEET-PHYSICAL-CUT`](#bks-sc-sheet-physical-cut)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-PHYSICAL-CUT-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1016)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_counterbore_and_formed_cuts&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_counterbore_and_formed_cuts&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-contour-hole-edit" "Sheet contour hole edit" "SolidCraft native" "ok" "2 passed" >}}

Native contour with two rolls, ordinary physical through-hole, saved diameter edits and reopen.

**Acceptance criteria**

- Standalone and component-owned native sheet retains exact rule and two roll dimensions.
- Independent volume and developed opening radius and position follow the diameter edits.

Verification ID: `VER-SC-SHEET-CONTOUR-HOLE-EDIT`

Verifies: [`SPEC-SHEET-PHYSICAL-CUT`](#spec-sheet-physical-cut), [`BKS-SC-SHEET-PHYSICAL-CUT`](#bks-sc-sheet-physical-cut)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-CONTOUR-HOLE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_contour_ordinary_hole&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_sheet_contour_ordinary_hole&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-independent-sketch-patterns" "Sheet independent sketch patterns" "SolidCraft native" "ok" "1 passed" >}}

Native round, longitudinal and transverse sketch patterns, one direct cut and fold, saved count edits.

**Acceptance criteria**

- One exact sheet receiver and one native all-profile cut; no detached tool.
- Independent mixed-profile volume and every round/slot station agree, including original-inclusive count one.
- Flat size, rule and bend persist across reopen.

Verification ID: `VER-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS`

Verifies: [`SPEC-SHEET-INDEPENDENT-SKETCH-PATTERNS`](#spec-sheet-independent-sketch-patterns), [`BKS-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS`](#bks-sc-sheet-independent-sketch-patterns)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1196)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_independent_sheet_sketch_patterns | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-mixed-owner" "Sheet mixed owner" "SolidCraft native" "ok" "1 passed" >}}

Two independent sheets and a cylinder in one definition, final rotation/translation and linked occurrence.

**Acceptance criteria**

- Exact owner, six closed physical occurrence bodies, independent rules and world poses.
- Both flat patterns and analytic volumes persist through saved thickness edits.

Verification ID: `VER-SC-SHEET-MIXED-OWNER`

Verifies: [`SPEC-SHEET-MIXED-OWNER`](#spec-sheet-mixed-owner), [`BKS-SC-SHEET-MIXED-OWNER`](#bks-sc-sheet-mixed-owner)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-MIXED-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1312)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_grouped_sheet_bodies_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-bracket-edge-names" "Sheet bracket edge names" "SolidCraft native" "ok" "1 passed" >}}

Form the retained catalog bracket with original fixed picks, observe each receiver topology and save native JSON.

**Acceptance criteria**

- Original blank side and top edge identities are visible before each continuation.
- Native feature history saves the exact original nonempty edge names.
- Closed body, independent retained volume, bounds and four bend angles agree.

Verification ID: `VER-SC-SHEET-BRACKET-EDGE-NAMES`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-BRACKET-EDGE-NAMES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1762)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_bracket_fixed_edge_names | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-edge-binding" "Sheet edge binding" "Backend unit" "ok" "11 passed" >}}

Scripted projections of the fixed bracket native receiver topology.

**Acceptance criteria**

- Exact owner-local cardinal cap/rim edge midpoint binds once per ordered union member.
- Through-thickness rim/rim edges do not masquerade as sheet boundary edges.
- Missing, ambiguous, malformed, nonexact or foreign observations fail before native mutation.

Verification ID: `VER-SC-SHEET-EDGE-BINDING`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: unit.backend

Test: **[TEST-SC-SHEET-EDGE-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/unit/backend/solidcraft/test_sheet_edge_binding.py#L26)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_bind_observed_sheet_edge&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_bind_observed_sheet_edge&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_bind_observed_sheet_edge&#91;2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |

Test: **[TEST-SC-SHEET-EDGE-BINDING-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/unit/backend/solidcraft/test_sheet_edge_binding.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;ambiguous&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;bad_mid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;foreign&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;nonexact&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;off_edge&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sheet_edge_binding.py::test_sheet_binding_rejects_invalid_observation&#91;unknown&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-bracket-semantic" "Sheet bracket semantic" "SolidCraft native" "ok" "2 passed" >}}

Native cardinal and mixed named/cardinal bracket with saved large blank extensions and thickness edit.

**Acceptance criteria**

- Exact native continuation commands and four persistent source-edge identities agree with the retained fixed-pick control.
- Formed bounds, volume, developed size, bend direction and analytic allowance agree with the retained independent source.
- Width, depth and thickness edits after reopen preserve the original feature IDs and edge names without Python replay.

Verification ID: `VER-SC-SHEET-BRACKET-SEMANTIC`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-BRACKET-SEMANTIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L1844)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_bracket_semantic_edge_names&#91;cardinal&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_bracket_semantic_edge_names&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-edge-owner" "Sheet edge owner" "SolidCraft native" "ok" "2 passed" >}}

Overlapping local sheet definitions, opposite cardinal or named flange picks and linked occurrence.

**Acceptance criteria**

- Native commands, component membership and persisted edge maker identities remain owner-local.
- Independent developed length and analytic volume agree for both definitions and linked occurrence.
- Saved parameter edits affect only the intended definition and its linked occurrence.

Verification ID: `VER-SC-SHEET-EDGE-OWNER`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`SPEC-SHEET-COMPONENT`](#spec-sheet-component), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-EDGE-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L2022)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_semantic_sheet_owner&#91;cardinal&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_semantic_sheet_owner&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-bracket-stub" "Sheet bracket stub" "Source integration" "ok" "3 passed" >}}

Actual retained source through scripted native transport with independent fixed-pick base sketch and topology observations.

**Acceptance criteria**

- Fixed, cardinal and named sources emit identical manufacturing commands with all ten parameter identities.
- Semantic sources query the exact live receiver topology before each operation; the named source additionally observes the original sketch and base boundaries.
- Exact observed native body and feature identities remain bound without CAD execution.

Verification ID: `VER-SC-SHEET-BRACKET-STUB`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation), [`BKS-SC-SHEET-ADDITIONAL-CONTINUATION`](#bks-sc-sheet-additional-continuation)

Owner: integration.source

Test: **[TEST-SC-SHEET-BRACKET-STUB](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/source/test_sheet_bracket_selection_source.py#L68)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_sheet_bracket_selection_source.py::test_actual_bracket_executes_scripted_native&#91;cardinal&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/integration.xml) |
| tests/integration/source/test_sheet_bracket_selection_source.py::test_actual_bracket_executes_scripted_native&#91;fixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/integration.xml) |
| tests/integration/source/test_sheet_bracket_selection_source.py::test_actual_bracket_executes_scripted_native&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-named-skin" "Sheet named skin" "SolidCraft native" "ok" "2 passed" >}}

Form the same original named rim from each explicit source skin.

**Acceptance criteria**

- Native feature records the exact requested source-skin edge identity.
- Opposite skins form opposite directions with independently expected formed bounds.

Verification ID: `VER-SC-SHEET-NAMED-SKIN`

Verifies: [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange), [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHEET-NAMED-SKIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ea1969e10e9b1f842f2fb8b08a6f0df76257216c/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L2150)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_named_sheet_skin_direction&#91;bottom&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py::test_adapter_named_sheet_skin_direction&#91;top&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/316d7e291f18d1866d15abf93ecfc07bab290771/step0195/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SHEET-BLANK`](#spec-sheet-blank) | Blank | — |
| [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour) | Contour | — |
| [`SPEC-SHEET-FOLD`](#spec-sheet-fold) | Fold | — |
| [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange) | Edge flange | — |
| [`SPEC-SHEET-HEM`](#spec-sheet-hem) | Hem | — |
| [`SPEC-SHEET-PATH-FLANGE`](#spec-sheet-path-flange) | Path flange | — |
| [`SPEC-SHEET-PERFORATE`](#spec-sheet-perforate) | Perforate | — |
| [`SPEC-SHEET-CUT-PATTERN`](#spec-sheet-cut-pattern) | Cut pattern | — |
| [`SPEC-SHEET-COMPONENT`](#spec-sheet-component) | Component | — |
| [`SPEC-SHEET-PHYSICAL-CUT`](#spec-sheet-physical-cut) | Physical cut | — |
| [`SPEC-SHEET-INDEPENDENT-SKETCH-PATTERNS`](#spec-sheet-independent-sketch-patterns) | Independent sketch patterns | — |
| [`SPEC-SHEET-MIXED-OWNER`](#spec-sheet-mixed-owner) | Mixed owner | — |
| [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native) | Native | [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour) |
| [`BKS-SC-SHEET-CONTINUATION`](#bks-sc-sheet-continuation) | Continuation | [`SPEC-SHEET-FOLD`](#spec-sheet-fold), [`SPEC-SHEET-EDGE-FLANGE`](#spec-sheet-edge-flange) |
| [`BKS-SC-SHEET-ADDITIONAL-CONTINUATION`](#bks-sc-sheet-additional-continuation) | Additional continuation | [`SPEC-SHEET-HEM`](#spec-sheet-hem), [`SPEC-SHEET-PATH-FLANGE`](#spec-sheet-path-flange) |
| [`BKS-SC-SHEET-PERFORATION`](#bks-sc-sheet-perforation) | Perforation | [`SPEC-SHEET-PERFORATE`](#spec-sheet-perforate) |
| [`BKS-SC-SHEET-CUT-PATTERN`](#bks-sc-sheet-cut-pattern) | Cut pattern | [`SPEC-SHEET-CUT-PATTERN`](#spec-sheet-cut-pattern) |
| [`BKS-SC-SHEET-COMPONENT`](#bks-sc-sheet-component) | Component | [`SPEC-SHEET-COMPONENT`](#spec-sheet-component) |
| [`BKS-SC-SHEET-PHYSICAL-CUT`](#bks-sc-sheet-physical-cut) | Physical cut | [`SPEC-SHEET-PHYSICAL-CUT`](#spec-sheet-physical-cut) |
| [`BKS-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS`](#bks-sc-sheet-independent-sketch-patterns) | Independent sketch patterns | [`SPEC-SHEET-INDEPENDENT-SKETCH-PATTERNS`](#spec-sheet-independent-sketch-patterns) |
| [`BKS-SC-SHEET-MIXED-OWNER`](#bks-sc-sheet-mixed-owner) | Mixed owner | [`SPEC-SHEET-MIXED-OWNER`](#spec-sheet-mixed-owner) |

{{< /forge-details >}}

