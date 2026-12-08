---
title: "Sheet Metal"
---


## Reference {#modeling-api}

Snapshot: **step0129**

Qualified source: `6d34f389bd88c584d22a1de525b72533b3831adb`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Sheet Metal

#### OpenSketchChain.contour_flange {#features-contour-flange}

**Method** — Create a native sheet contour flange.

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

**Returns:** Shape. The authored Shape result.

**Behavior and limitations**

Consume the exact completed open chain after leaving the Sketch context. One standalone sheet root; explicit named rule. No ordinary extrusion fallback.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.contour-flange/1.json)

#### Shape.flange {#features-flange}

**Method** — Add native edge flanges to existing sheet material.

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

**Returns:** Shape. The sheet with its native edge flange history.

**Behavior and limitations**

Select straight sheet boundaries with a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or combine pairs with Edges.from_anchor. Each pair must resolve to one exact skin/rim edge on the current sheet. Named original straight profile segments use Edges.from_profile with sides="top" or sides="bottom" relative to the source sketch normal. Both skins of the same rim cannot be selected in one operation. Ambiguous or unsupported selections fail; fixed XYZ picks remain valid. Native edge angles must be positive in this qualified backend slice; unprovided options retain native defaults.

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

{{< forge-example-link "dev" "examples/sheet_edge_flange/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.flange/1.json)

#### Shape.fold {#features-fold}

**Method** — Fold existing sheet material along a straight line.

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

**Returns:** Shape. The sheet with its native fold history.

**Behavior and limitations**

Consume a completed standalone Sketch.line or two fixed XY/XYZ points. Retain the native sheet rule and exact source body; angle is editable. Each sheet retains its own linear history, including direct flat cuts with independent linear sketch patterns or the existing rectangular feature pattern. General Boolean combinations of sheet bodies remain deferred.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.fold/1.json)

#### Shape.hem {#features-hem}

**Method** — Fold native sheet edges back through 180 degrees.

**Usage**

Hem a native sheet with fixed XYZ picks.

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

**Returns:** Shape. The sheet with its native hem history.

**Behavior and limitations**

Use fixed XYZ picks or exact straight cardinal sheet boundary selectors, such as Anchor.TOP + Anchor.RIGHT. Each pair must resolve uniquely on the current sheet; ambiguous or unsupported selections fail. Edges.from_profile with an explicit top or bottom skin selects a surviving straight original named profile boundary. The optional gap is twice the inner bend radius; omitted gap retains the native sheet rule default.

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

{{< forge-example-link "dev" "examples/sheet_hem/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.hem/1.json)

#### Shape.path_flange {#features-path-flange}

**Method** — Add a native flange along a completed straight-segment path.

**Usage**

Path flange a native sheet.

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

**Returns:** Shape. The sheet with its native path flange history.

**Behavior and limitations**

Consume the exact completed owned line-only open Sketch chain. The native backend supports 1 to 64 connected straight lines; arcs are not supported. Omitted radius uses the native sheet rule.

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

{{< forge-example-link "dev" "examples/sheet_path_flange/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.path-flange/1.json)

#### Shape.perforate {#features-perforate}

**Method** — Add native sheet manufacturing perforation metadata.

**Usage**

Perforate a native sheet.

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

**Returns:** Shape. The sheet with its native perforate history.

**Behavior and limitations**

The production default annotate operation affects the flat pattern, DXF and reported net material volume, not the physical 3D boundary representation. Native pitch must exceed diameter. Physical model cuts are not exposed by this parity API.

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

{{< forge-example-link "dev" "examples/sheet_perforate/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.perforate/1.json)

#### Sketch.sheet_metal {#features-sheet-metal}

**Method** — Create native sheet material from one closed blank.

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

**Returns:** Shape. The authored sheet blank.

**Behavior and limitations**

Create a sheet body with its explicit native sheet rule, not an ordinary solid extrusion. Use a completed unrotated and unshifted XY Sketch with one closed profile and no patterns, as a standalone sheet root or an independent local sheet root of a component. A component may own multiple native sheets and ordinary solids. Thickness and bend radius are positive lengths; K-factor is a unitless ratio strictly between zero and one. Rule dimensions preserve editable parameters. Fold and other continuation features are separate capabilities. Standard Hole and CounterboreHole operations and direct finite sketch and cylinder cuts can be applied in the qualified linear sheet history; the native sheet is retained. Independent linear sketch patterns in full-depth XY cuts on the flat blank use the ordinary cut API; each count includes its original. Final body move/rotate is supported in a component, without further forming.

**Complete examples**

**Editable sheet blank**

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

{{< forge-example-link "dev" "examples/sheet_blank/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b6003539051e06da91f84ae9856587a15e096b0/current/step0129/api-examples/features.sheet-metal/1.json)

