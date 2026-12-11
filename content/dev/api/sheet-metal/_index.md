---
title: "Sheet Metal"
---


## Reference {#modeling-api}

Step: **step0137** · Qualification: **passed (adopted)**

Source revision: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#sheet-metal}

#### OpenSketchChain.contour_flange {#features-contour-flange}

**Method** — Create sheet metal by sweeping an open sketch contour.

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
contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)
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

**Returns:** Shape. The formed sheet body.

**Behavior and limitations**

Complete an open sketch chain and leave the Sketch context before applying this operation. The chain defines the contour of the sheet, and distance is the positive sweep length in millimeters.

**Sheet rule.** Specify positive material thickness and inside bend radius, together with a K-factor strictly between zero and one. The K-factor defines the neutral-axis distance from the inside surface as a fraction of sheet thickness. Supply a rule name.

**Orientation.** Flip places the material on the other side of the chain; reverse changes the sweep direction.

The completed chain is used to create one standalone sheet body with its sheet rule. It is not converted into an ordinary solid extrusion.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.contour-flange/1.json)

{{< /forge-details >}}

#### Shape.flange {#features-flange}

**Method** — Add bent flanges along straight edges of a sheet.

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

**Syntax**

```python
shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](../geometry/#geometry-anchor) &#124; [Edges](../geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| height | Scalar | mm | Required | Positive flange height.  |
| angle | Scalar | deg | 90 | Bend angle.  |
| height_from | str &#124; None | — | None | Outer, inner or tangent.  |
| position | str &#124; None | — | None | Inside, outside, middle, material_outside or tangent.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its added edge flanges.

**Behavior and limitations**

Select straight boundaries on the current sheet, then specify the positive flange height in millimeters and the bend angle. The supported SolidCraft bend angle is greater than zero and less than 180 degrees. Flip reverses the bend direction.

**Edge selection.** Use a fixed XYZ point, a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or Edges.from_anchor to combine pairs. Each selection must identify exactly one straight boundary. Edges.from_profile can select a surviving named straight segment of the original sketch, with sides="top" or sides="bottom" relative to the sketch normal. Do not select both surfaces of the same rim in one operation.

**Height and position.** Choose outer, inner or tangent for the height reference. Position controls the placement relative to the original boundary; the accepted values are inside, outside, middle, material_outside and tangent. Omitted options retain the SolidCraft defaults. Ambiguous or unsupported edge selections are rejected.

{{< forge-details "Complete examples" >}}

**Edge flange**

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

{{< /forge-details >}}

**Edge flange:** {{< forge-example-link "dev" "examples/sheet_edge_flange/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.flange/1.json)

{{< /forge-details >}}

#### Shape.fold {#features-fold}

**Method** — Bend a sheet along a straight fold line.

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

**Syntax**

```python
shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| line | OpenSketchChain &#124; tuple&#91;FixedPoint, FixedPoint&#93; &#124; list&#91;FixedPoint&#93; | — | Required | Exact sketch line or two fixed points.  |
| angle | Scalar | deg | 90 | Nonzero signed bend angle below 180 degrees.  |
| fixed | FixedPoint &#124; None | — | None | Fixed-side XY or XYZ point.  |
| position | str | — | centerline | Centerline, start, end or mould.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its added bend.

**Behavior and limitations**

Supply a completed standalone Sketch.line or two distinct fixed XY or XYZ points to define the fold line. The sheet retains its original sheet rule and operation history. Angle is a signed, nonzero bend angle in degrees with magnitude less than 180; it may depend on parameters.

**Fixed side.** Supply a fixed XY or XYZ point on the side that should remain in place. Position selects the bend-zone reference: centerline, start, end or mould. Flip reverses the bend direction.

**Supported history.** Each sheet retains its own sequence of cuts and forming operations, including supported direct flat cuts with independent linear sketch patterns or a rectangular feature pattern. General Boolean combinations of sheet bodies are not supported.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.fold/1.json)

{{< /forge-details >}}

#### Shape.hem {#features-hem}

**Method** — Fold a straight sheet edge back through 180 degrees.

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

**Syntax**

```python
shape.hem(*, edges, length, gap=None, flip=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](../geometry/#geometry-anchor) &#124; [Edges](../geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| length | Scalar | mm | Required | Positive hem length.  |
| gap | Scalar &#124; None | mm | None | Optional positive gap.  |
| flip | bool | — | False | Reverse hem direction.  |

**Returns:** Shape. The sheet with its added hems.

**Behavior and limitations**

Create a hem of positive length in millimeters on the selected straight sheet boundaries. The gap, when supplied, is positive and equals twice the inner bend radius. If omitted, the sheet rule supplies the default. Flip reverses the hem direction.

**Edge selection.** Use fixed XYZ picks, a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or Edges.from_profile with an explicit top or bottom surface of a surviving straight original sketch segment. Each selection must resolve to one supported edge of the current sheet. Missing or ambiguous edges are rejected.

{{< forge-details "Complete examples" >}}

**Hem**

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

{{< /forge-details >}}

**Hem:** {{< forge-example-link "dev" "examples/sheet_hem/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.hem/1.json)

{{< /forge-details >}}

#### Shape.path_flange {#features-path-flange}

**Method** — Add a sheet flange along a connected straight-segment path.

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

**Syntax**

```python
shape.path_flange(*, edge, path, radius=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edge | XYZ | — | Required | Fixed XYZ edge pick.  |
| path | OpenSketchChain | — | Required | Completed owned line-only chain.  |
| radius | Scalar &#124; None | mm | None | Optional positive bend radius.  |

**Returns:** Shape. The sheet with its added path flange.

**Behavior and limitations**

Select a source sheet edge with a fixed XYZ point. Supply a completed open sketch chain belonging to the same owning context. SolidCraft supports one to 64 connected straight segments in this chain; circular arcs are not supported.

The optional radius is a positive inside bend radius in millimeters. If omitted, the sheet rule supplies the bend radius. The path is consumed by the operation, which adds the flange to the existing sheet.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Path flange:** {{< forge-example-link "dev" "examples/sheet_path_flange/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.path-flange/1.json)

{{< /forge-details >}}

#### Shape.perforate {#features-perforate}

**Method** — Specify a manufacturing perforation pattern on a sheet.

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

**Syntax**

```python
shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| diameter | Scalar | mm | Required | Positive perforation diameter.  |
| pitch | Scalar | mm | Required | Positive center spacing.  |
| margin | Scalar &#124; None | mm | None | Optional positive edge clearance.  |
| pattern | str | — | staggered | Staggered or square pattern.  |

**Returns:** Shape. The sheet with its manufacturing perforation pattern.

**Behavior and limitations**

Define round perforations by their positive diameter and center-to-center pitch in millimeters. The pitch must exceed the diameter. Choose staggered or square spacing and optionally specify a positive edge clearance.

**Manufacturing output.** The operation affects the flat pattern, DXF and reported net material volume. It does not create physical holes in the 3D boundary representation of the sheet. Use supported cutting operations when actual 3D openings are required.

{{< forge-details "Complete examples" >}}

**Perforate**

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

{{< /forge-details >}}

**Perforate:** {{< forge-example-link "dev" "examples/sheet_perforate/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.perforate/1.json)

{{< /forge-details >}}

#### Sketch.sheet_metal {#features-sheet-metal}

**Method** — Create a sheet-metal blank from a closed sketch.

**Usage**

Create a rectangular sheet blank.

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2
with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2)
```

**Syntax**

```python
sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |

**Returns:** Shape. The flat sheet body with its sheet rule.

**Behavior and limitations**

Create sheet material with an explicit sheet rule rather than a solid extrusion. Use a completed, unshifted and unrotated XY sketch containing exactly one closed profile and no sketch patterns.

**Sheet rule.** Thickness and inside bend radius are positive dimensions in millimeters. The K-factor is the ratio of the neutral-axis distance from the inside surface to the material thickness; it must lie strictly between zero and one. These dimensions and the K-factor may depend on parameters. Give the rule an explicit name.

**Body ownership.** A sheet can be a standalone body or one of several independent sheet or solid bodies within a component.

**Subsequent operations.** Standard Hole and CounterboreHole operations and supported direct finite sketch and cylinder cuts retain the sheet body. Full-depth XY cuts on the original flat blank can use independent linear sketch patterns with the original included in each count. Folding and other forming operations are separate methods. A final move or rotation within a component is supported without further forming.

{{< forge-details "Complete examples" >}}

**Editable sheet blank**

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

{{< /forge-details >}}

**Editable sheet blank:** {{< forge-example-link "dev" "examples/sheet_blank/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.sheet-metal/1.json)

{{< /forge-details >}}

