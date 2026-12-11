---
title: "Solid body and feature patterns"
sidebar:
  exclude: true
excludeSearch: true
---

Repeat a body or applied feature along a straight line.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## linear pattern

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-solpat-body" "Body" >}} | Omitting the feature source copies the entire body as distinct terminal bodies, including the original in the count. |
| {{< forge-anchor "spec-solpat-placement" "Placement" >}} | Preserve the original and arrange linear, rectangular and circular copies with authored direction or plane, alignment and reversal. Circular copies use the authored axis through the owner origin. |
| {{< forge-anchor "spec-solpat-path" "Path" >}} | A path pattern uses a completed principal-plane sketch with one unrounded closed Polygon2D or Path2D contour in authored order. Copies keep identical orientation. |
| {{< forge-anchor "spec-solpat-source" "Source" >}} | Select exactly one previously applied material cut or join, or an exact fillet or chamfer result, on the current receiver. Use the authored operand or exact applied result; retain legacy named feature selection. Reject unrelated equal objects, unapplied or multiply applied sources, and sources across independent body boundaries. Shell, sheet forming, intersection, transforms and prior pattern results are not eligible seeds. Selection does not imply backend support. |
| {{< forge-anchor "spec-solpat-composed" "Composed" >}} | A selected unnamed union of relatively moved Cylinder and Cone cutters supports rectangular feature patterns as an ordered set of applied cuts. Other composed histories are not implied. |
| {{< forge-anchor "spec-solpat-edit" "Edit" >}} | Supported native patterns retain authored parameter expressions and update the body or applied feature geometry after saved count, pitch and source dimension edits. |
| {{< forge-anchor "spec-solpat-additive" "Additive" >}} | Repeat a supported previously joined additive tool as a feature on the same receiver, without requiring a named feature context or native identity from the author. Backend capability limits are explicit. |
| {{< forge-anchor "spec-solpat-count-one" "Count one" >}} | Linear and rectangular pattern quantities include the original. One original with zero added copies retains editable native pattern intent; zero original-inclusive quantity remains invalid.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Qualification: **passed (adopted)**

### Features

#### linear_pattern {#features-shape-linear-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and pitch.** Count includes the original and must evaluate to an integer from 1 to 500. A count of one retains an editable pattern with no additional copies. Spacing is a positive center-to-center pitch in millimeters. Direction is relative to the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat a previously applied cutter directly.

```python
from cbpf import Box, Cylinder

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
plate = plate - cutter
plate = plate.linear_pattern(cutter, count=4, spacing=30)
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Positive center-to-center pitch in mm.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) | — | Axis.X | Direction in the owning component.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**linear pattern**

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

**Legacy explicitly named cut pattern**

```python
from cbpf import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.shape-linear-pattern/2.json)

#### rectangular_pattern {#features-shape-rectangular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source. An eligible applied additive tool may also be selected.

**Grid.** Count is a pair of positive integers for the two named axes of plane, with at most 500 total instances including the original. A count of one on an axis introduces no additional copies along that axis. Use one positive pitch in millimeters for both axes or supply a pair of pitches.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can be set independently for the two axes.

**Supported additive features.** The immediate direct join of a cylinder or a sketch extrusion attached to an actual face can be repeated without creating temporary tool bodies. Other intervening operations are not covered by this support.

**Supported cutting features.** In addition to holes and direct cuts, an unnamed union of relatively moved Cylinder and Cone cutters can be applied as ordered cuts and repeated together, retaining parameter-dependent placement, dimensions, counts and pitches. Other compound tools have not been verified. A direct cut of multiple profiles in one sketch can be repeated on the original flat sheet before folding; use separate closed regions in that sketch for disjoint openings.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat an applied hole directly without a feature context.

```python
from cbpf import Box, Hole

plate = Box(100, 60, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
```

Repeat a reusable composed tapered blind cutter.

```python
from cbpf import Anchor, Axis, Box, Cone, Cylinder, Plane

plate = Box(100, 10, 40)
hole = Cylinder(d=3, h=1.5, axis=Axis.Y, anchor=Anchor.FRONT) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=1.5)
bore = hole.move(x=-30, y=-5, z=-10)
plate = plate - bore
plate = plate.rectangular_pattern(
    bore, count=(3, 2), spacing=20, plane=Plane.XZ
)
```

Repeat a joined annular sketch extrusion.

```python
from cbpf import Anchor, Box, Circle2D, Faces, Sketch

plate = Box(100, 60, 2, anchor=Anchor.BOTTOM)
with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=6).move(x=-20, y=-10)
    Circle2D(d=2.5).move(x=-20, y=-10)
post = sketch.extrude(4)
plate = plate + post
plate = plate.rectangular_pattern(post, count=(2, 2), spacing=(40, 20))
```

Pattern a body.

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Instance counts along the two plane axes.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared pitch or two pitches in mm.  |
| plane | [Plane](../../../api/geometry/#geometry-plane) | — | Plane.XY | Grid plane in the owning component.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default), center or end position of the original.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**rectangular pattern**

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

**Direct consumer Plate**

```python
from cbpf import Anchor, Box, Edges, Hole, half

length_mm = 100
width_mm = 60
thickness_mm = 10
fillet_mm = 2

hole_diameter_mm = 8
hole_spacing_x_mm = 70
hole_spacing_y_mm = 30

body = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM)
body = body.fillet(fillet_mm, edges=Edges.VERTICAL)

hole = Hole(d=hole_diameter_mm, through_all=True).on(
    body.top,
    x=-half(hole_spacing_x_mm),
    y=-half(hole_spacing_y_mm),
)
body = body + hole
body = body.rectangular_pattern(
    hole,
    count=(2, 2),
    spacing=(hole_spacing_x_mm, hole_spacing_y_mm),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.shape-rectangular-pattern/2.json)

#### circular_pattern {#features-shape-circular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and angle.** Count includes the original and must evaluate to an integer from 2 to 500. Angle is a nonzero signed angular extent with magnitude at most 360 degrees. The axis passes through the origin of the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)
```

**Usage**

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**circular pattern**

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.shape-circular-pattern/1.json)

#### path_pattern {#features-shape-path-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Path.** Supply a completed sketch on a principal plane containing exactly one closed Polygon2D or Path2D contour without corner rounding, explicit origin, rotation or sketch patterns. Its curves are followed in definition order. All copies retain the original orientation.

**Count and pitch.** Count includes the original and must evaluate to an integer from 2 to 500. Spacing is a positive distance in millimeters measured along the path.

**Limitations.** Open paths and other orientation modes are not supported. Repetition of cuts is restricted to the documented hole and Boolean histories; arbitrary modifiers and multiple selected operations have not been verified. Fillet and chamfer can be selected in the Python definition but cannot be repeated in SolidCraft. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.path_pattern(source=None, *, path, count, spacing, feature=None)
```

**Usage**

Repeat a body along a closed path.

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
seed = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. The repeated bodies or features.

**Complete examples**

**Closed contour pattern**

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.shape-path-pattern/1.json)

#### feature {#features-feature}

Use feature as a context manager to assign a name to exactly one supported operation, such as a Box, cut or revolve join. It returns a Feature reference, not a separate body. Contexts cannot be nested or reused.

**Configurations.** Use the completed Feature as a configuration column. A named Box may be used when it is the component's sole direct body. A completed component also exposes its named features through feature(name).

**Initial state.** Set suppressed=True for a cut that should initially be inactive. Its operation remains in the model so it can be restored. Initial suppression is available only for cuts.

For feature patterns, prefer passing the original applied hole or cutter directly rather than introducing a name solely for repetition.


```python
feature(name, *, suppressed=False)
```

**Usage**

Give one applied cut a stable authored history label.

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |
| suppressed | bool | — | False | Initial suppression state for cuts.  |

**Returns:** Feature. A reference to the named modeling operation.

**Complete examples**

**Legacy named cut pattern**

```python
from cbpf import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/features.feature/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Body {#bks-sc-solpat-body}

Use native solid pattern commands on the observed original body, lower neutral alignment to the native vocabulary and preserve the authored path curve order.

Realizes: [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`SPEC-SOLPAT-PATH`](#spec-solpat-path)

#### solidcraft · Feature {#bks-sc-solpat-feature}

Bind observed native applied feature identities instead of body identities or newly constructed equal tools. Do not expand copies into separate authored cuts.

Realizes: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Composed {#bks-sc-solpat-composed}

Lower the supported composed cutter to direct ordered primitive cuts on the same body, bind distinct observed feature IDs together and preserve symbolic relative placement and grid dimensions.

Realizes: [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Additive {#bks-sc-solpat-additive}

Lower immediate rectangular repetition of a direct cylinder join or exact face-attached sketch extrusion join to one target-bound native join and one feature pattern using its observed feature name, not body copies or a temporary combine. Native Boss repetition is unsupported in 0.54.1; other new source and mode combinations are not qualified.

Realizes: [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Count one {#bks-sc-solpat-count-one}

Emit the native rectangular pattern even for one original, preserve the exact body or feature source, and retain native feature identity and parameter recomputation. 

Realizes: [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one)

{{< /forge-details >}}

## Verification evidence

**31 verification obligations** · 8 functional specifications · 5 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-config-frontend-suppression" "Preserve initially suppressed features" "Frontend unit" "ok" "1 passed" >}}

Construct one initially suppressed named cut.

**Acceptance criteria**

- The exact cut remains the feature target.
- The neutral history retains and serializes the suppression flag.

Verification ID: `VER-CONFIG-FRONTEND-SUPPRESSION`

Verifies: `SPEC-CONFIG-SUPPRESSION`, `features.feature`

Owner: unit.frontend

Test: **[TEST-CONFIG-FRONTEND-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_configuration.py#L60)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_configuration.py::test_initial_suppression_preserves_named_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-component-box" "Preserve independent creation feature handles" "Source integration" "ok" "4 passed" >}}

Compile the display model and compare exact owner paths and four rows.

**Acceptance criteria**

- Both distinct named Box targets retain their exact component owner paths.
- The four boolean rows and active row match the authored intent.
- Reject root Box and dependent Box creation targets and initially suppressed Boxes.

Verification ID: `VER-CONFIG-SOURCE-COMPONENT-BOX`

Verifies: `SPEC-CONFIG-COMPONENT-BOX`, `features.feature`, `components.configure`

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/source/test_configuration_source.py#L428)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_independent_box_creation_columns | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-INVALID-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/source/test_configuration_source.py#L467)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with Component("Part") as model:\n    with feature("Body") as box:\n        body = Box(80, 2, 50)\n    body - Box(4, 4, 4)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with feature("Body") as box:\n    model = Box(80, 2, 50)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with feature("Body", suppressed=True):\n    model = Box(80, 2, 50)-INVALID_FEATURE&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-grid-plane" "Grid plane" "Legacy unit" "ok" "1 passed" >}}

Lower a 3 by 2 rectangular body grid on XZ.

**Acceptance criteria**

- Native first and second directions are X and Z and second count is two.

Verification ID: `VER-SOLPAT-GRID-PLANE`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body)

Owner: unit.legacy

Test: **[TEST-SOLPAT-GRID-PLANE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_shape_patterns.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_grid_plane_and_count | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-named-cut" "Named cut" "Legacy unit" "ok" "1 passed" >}}

Lower a named Boolean cut and bind the observed feature.

**Acceptance criteria**

- The named plan step and feature index are retained; the native features field contains the observed cut and no bodies field.

Verification ID: `VER-SOLPAT-NAMED-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.legacy

Test: **[TEST-SOLPAT-NAMED-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_shape_patterns.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_named_cut_is_distinct_from_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-foreign-feature" "Foreign feature" "Frontend unit" "ok" "1 passed" >}}

Pattern an unrelated named cut on a different body.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-SOLPAT-FOREIGN-FEATURE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-FOREIGN-FEATURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_solid_pattern_validation.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_wrong_feature_owner | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-empty-feature" "Empty feature" "Frontend unit" "ok" "1 passed" >}}

Author an empty named feature context.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-SOLPAT-EMPTY-FEATURE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-EMPTY-FEATURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_solid_pattern_validation.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_empty_feature | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-terminal-body" "Terminal body" "Legacy unit" "ok" "1 passed" >}}

Try translating a move after a linear whole-body pattern.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-SOLPAT-TERMINAL-BODY`

Verifies: [`SPEC-SOLPAT-BODY`](#spec-solpat-body)

Owner: unit.legacy

Test: **[TEST-SOLPAT-TERMINAL-BODY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_shape_patterns.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_terminal_body_pattern | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-alignment" "Alignment" "Legacy unit" "ok" "3 passed" >}}

Lower three public alignments for linear, rectangular and circular patterns.

**Acceptance criteria**

- Neutral alignment is preserved in IR; native alignment agrees with the independent expected vocabulary, including the second grid alignment.

Verification ID: `VER-SOLPAT-ALIGNMENT`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body)

Owner: unit.legacy

Test: **[TEST-SOLPAT-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_shape_patterns.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_solid_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/test_shape_patterns.py::test_solid_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/test_shape_patterns.py::test_solid_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-invalid-alignment" "Invalid alignment" "Frontend unit" "ok" "3 passed" >}}

Author three invalid alignment values.

**Acceptance criteria**

- Each raises ForgeError.

Verification ID: `VER-SOLPAT-INVALID-ALIGNMENT`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement)

Owner: unit.frontend

Test: **[TEST-SOLPAT-INVALID-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_solid_pattern_validation.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_old_solid_alignment_is_rejected&#91;invalid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_old_solid_alignment_is_rejected&#91;left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_old_solid_alignment_is_rejected&#91;right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-exact-hole" "Exact hole" "Legacy unit" "ok" "1 passed" >}}

Select the applied Hole and try a separately authored equal Hole.

**Acceptance criteria**

- The exact operation and plan index are retained without a named feature; equal but distinct operand is rejected.

Verification ID: `VER-SOLPAT-EXACT-HOLE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.legacy

Test: **[TEST-SOLPAT-EXACT-HOLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_direct_pattern_sources.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_exact_hole_not_geometrically_equal_new_operand | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-earlier-cut" "Earlier cut" "Legacy unit" "ok" "1 passed" >}}

Select the first cutter or its cut result after a second cut.

**Acceptance criteria**

- Both resolve the original first cut and mark only its plan step.

Verification ID: `VER-SOLPAT-EARLIER-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.legacy

Test: **[TEST-SOLPAT-EARLIER-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_direct_pattern_sources.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_earlier_cut_not_last_operation_and_explicit_cut_result | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-extrude-cut" "Extrude cut" "Legacy unit" "ok" "1 passed" >}}

Select an applied attached through-all sketch extrusion.

**Acceptance criteria**

- The three-step plan identifies the applied extrusion as the pattern source.

Verification ID: `VER-SOLPAT-EXTRUDE-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.legacy

Test: **[TEST-SOLPAT-EXTRUDE-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_direct_pattern_sources.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_attached_through_all_extrude_is_applied_operation_not_tool_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-all-kinds" "All kinds" "Legacy unit" "ok" "4 passed" >}}

Author linear, rectangular, circular and path patterns of the same applied Hole.

**Acceptance criteria**

- Each plan binds the same exact applied feature step.

Verification ID: `VER-SOLPAT-ALL-KINDS`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.legacy

Test: **[TEST-SOLPAT-ALL-KINDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/test_direct_pattern_sources.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-invalid-sources" "Invalid sources" "Frontend unit" "ok" "1 passed" >}}

Request patterns of unapplied, unrelated and repeatedly applied tools or Holes.

**Acceptance criteria**

- Every request raises ForgeError with the expected exactly-one-applied-cut diagnostic.

Verification ID: `VER-SOLPAT-INVALID-SOURCES`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-INVALID-SOURCES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_solid_pattern_validation.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_unapplied_unrelated_and_multiply_applied_source_are_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-composed-binding" "Composed binding" "Source integration" "ok" "1 passed" >}}

Lower a placed Cylinder/Cone union and bind the observed primitive features.

**Acceptance criteria**

- Both ordered cuts have exact expected bases and one target; two distinct IDs bind and duplicate IDs are rejected.

Verification ID: `VER-SOLPAT-COMPOSED-BINDING`

Verifies: [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed)

Owner: integration.source

Test: **[TEST-SOLPAT-COMPOSED-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/source/test_composed_cut_pattern.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_composed_cut_pattern.py::test_composed_cut_binds_ordered_observed_features | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-composed-symbolic" "Composed symbolic" "Source integration" "ok" "1 passed" >}}

Translate a symbolic placed composed cutter.

**Acceptance criteria**

- Both native base expressions retain depth, and the cone offset and cylinder height retain the straight-length expression.

Verification ID: `VER-SOLPAT-COMPOSED-SYMBOLIC`

Verifies: [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.source

Test: **[TEST-SOLPAT-COMPOSED-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/source/test_composed_cut_pattern.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_composed_cut_pattern.py::test_symbolic_placed_composed_cut_retains_offsets | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-composed-scope" "Composed scope" "Source integration" "ok" "1 passed" >}}

Translate an unpatterned cut, circular composed pattern and mixed Boolean tool.

**Acceptance criteria**

- Unpatterned cut retains native Combine; circular composed and mixed Boolean cases fail early.

Verification ID: `VER-SOLPAT-COMPOSED-SCOPE`

Verifies: [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed)

Owner: integration.source

Test: **[TEST-SOLPAT-COMPOSED-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/source/test_composed_cut_pattern.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_composed_cut_pattern.py::test_composed_cut_scope_does_not_change_other_booleans | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-examples" "Native examples" "Forge native" "ok" "5 passed" >}}

Execute five documented body and feature examples and reopen for count or pitch edits.

**Acceptance criteria**

- Expected IR agrees; body count, closed volumes and linear/rectangular centers are exact; full-circle centers agree at four and six evenly spaced angular positions, with unchanged radius; named feature hole centers and volume are exact; path centers and 10 x 6 x 4 axis-aligned bounds agree at both pitches, including after the turn.

Verification ID: `VER-SOLPAT-NATIVE-EXAMPLES`

Verifies: [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`SPEC-SOLPAT-PATH`](#spec-solpat-path), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_shape_patterns_native.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;feature&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-direct-hole" "Native direct hole" "Forge native" "ok" "3 passed" >}}

Apply one Hole then execute linear, circular and path feature patterns.

**Acceptance criteria**

- One closed body has independent expected volume and hole centers, one native seed Hole and one pattern feature source, not a bodies source.

Verification ID: `VER-SOLPAT-NATIVE-DIRECT-HOLE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-DIRECT-HOLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_direct_hole_pattern_native.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_direct_hole_pattern_native&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_direct_hole_pattern_native&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_direct_hole_pattern_native&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-vent" "Native vent" "Forge native" "ok" "1 passed" >}}

Execute a rectangular feature pattern of a through-all vent and reopen for eight saved edits.

**Acceptance criteria**

- One sketch, extrusion and one native pattern seed are observed; exact cut boundaries, body volume and bounds agree across all edits.

Verification ID: `VER-SOLPAT-NATIVE-VENT`

Verifies: [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-VENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_direct_vent_pattern_native.py#L39)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_vent_pattern_native.py::test_direct_vent_pattern_native | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-composed" "Native composed" "Forge native" "ok" "1 passed" >}}

Execute four rectangular patterns of a reusable composed cutter and edit saved size, depth, pitch and lane.

**Acceptance criteria**

- One closed plate retains independent bounds, volume, cylindrical and conical positions and flat floors; eight distinct feature names and symbolic grid expressions are observed.

Verification ID: `VER-SOLPAT-NATIVE-COMPOSED`

Verifies: [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-COMPOSED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_composed_cut_pattern_native.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_composed_cut_pattern_native.py::test_composed_cut_pattern_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-plate" "Native plate" "Legacy native" "ok" "1 passed" >}}

Execute the documented rectangular Hole-pattern plate and change thickness and both pitches after reopening.

**Acceptance criteria**

- Expected IR, parameter table, exact body bounds, material volume and four hole centers agree; one native Hole and one rectangular pattern are observed.

Verification ID: `VER-SOLPAT-NATIVE-PLATE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: native.legacy

Test: **[TEST-SOLPAT-NATIVE-PLATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/native_legacy/test_consumer_plate_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_consumer_plate_native.py::test_consumer_plate_native | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-linear-alignment" "Native linear alignment" "Legacy native" "ok" "1 passed" >}}

Execute six native body pattern rows with odd/even counts, alignment and reversal.

**Acceptance criteria**

- Exact center set and count, closed body volumes and all six original named centers match independent expectations.

Verification ID: `VER-SOLPAT-NATIVE-LINEAR-ALIGNMENT`

Verifies: [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement)

Owner: native.legacy

Test: **[TEST-SOLPAT-NATIVE-LINEAR-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/native_legacy/test_pattern_alignment_native.py#L198)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_solid_alignment_matrix | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-circular-phase" "Circular phase" "Forge native" "ok" "1 passed" >}}

Measure all native circular body centers for a nontrivial partial angular extent and alignment.

**Acceptance criteria**

- Exact angular positions, original placement and reversal are independently verified; existing radius-only circular body examples do not prove this.

Verification ID: `VER-SOLPAT-CIRCULAR-PHASE`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement)

Owner: integration.forge

Test: **[TEST-SOLPAT-CIRCULAR-PHASE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_shape_patterns_native.py#L73)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_partial_circular_body_phase | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-path-orientation" "Path orientation" "Forge native" "ok" "1 passed" >}}

Measure asymmetric body orientation along a path with a turn before and after a pitch edit.

**Acceptance criteria**

- Each copy has the original orientation and exact centers; existing center and volume checks do not prove orientation independently.

Verification ID: `VER-SOLPAT-PATH-ORIENTATION`

Verifies: [`SPEC-SOLPAT-PATH`](#spec-solpat-path)

Owner: integration.forge

Test: **[TEST-SOLPAT-PATH-ORIENTATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_shape_patterns_native.py#L120)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_asymmetric_path_orientation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-generic-source" "Generic source" "Frontend unit" "ok" "20 passed" >}}

Select an applied additive tool, placed Boss, earlier cut, fillet or chamfer result with each public pattern mode.

**Acceptance criteria**

- The neutral offset identifies the exact applied result; no legacy cut index or label is fabricated.

Verification ID: `VER-SOLPAT-GENERIC-SOURCE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-GENERIC-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_generic_pattern_source.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-modifier-scope" "Modifier scope" "Backend unit" "ok" "2 passed" >}}

Plan an exact applied fillet or chamfer selected in neutral rectangular pattern intent.

**Acceptance criteria**

- The selected result identity is exact; unsupported SolidCraft realization raises BACKEND_UNSUPPORTED_OPERATION in backend translation.

Verification ID: `VER-SOLPAT-MODIFIER-SCOPE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.backend

Test: **[TEST-SOLPAT-MODIFIER-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/backend/test_unqualified_pattern_sources.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_unqualified_pattern_sources.py::test_modifier_source_is_identified_but_not_realized&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_unqualified_pattern_sources.py::test_modifier_source_is_identified_but_not_realized&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-additive-scope" "Additive scope" "Backend unit" "ok" "4 passed" >}}

Translate new selectors for a box join, a linear cylinder pattern, an earlier cylinder after a move and a Boss.

**Acceptance criteria**

- Each raises BACKEND_UNSUPPORTED_OPERATION in backend translation before native execution.

Verification ID: `VER-SOLPAT-ADDITIVE-SCOPE`

Verifies: [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive)

Owner: unit.backend

Test: **[TEST-SOLPAT-ADDITIVE-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/backend/test_unqualified_pattern_sources.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_unqualified_pattern_sources.py::test_new_selector_fails_closed_before_native_lowering&#91;boss&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_unqualified_pattern_sources.py::test_new_selector_fails_closed_before_native_lowering&#91;box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_unqualified_pattern_sources.py::test_new_selector_fails_closed_before_native_lowering&#91;earlier-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_unqualified_pattern_sources.py::test_new_selector_fails_closed_before_native_lowering&#91;linear-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-additive" "Native additive" "Forge native" "ok" "4 passed" >}}

Repeat a direct cylinder, rectangle extrusion, plate annulus and rounded shell inner-floor annulus; reopen and independently edit height and both pitches, plus shell wall thickness.

**Acceptance criteria**

- One native target-bound join and one pattern use the exact observed seed name, not body copies or combine; one closed receiver has exact independent volume, bounds and four stations including blind annular bores; saved edits regenerate and restore.

Verification ID: `VER-SOLPAT-NATIVE-ADDITIVE`

Verifies: [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-ADDITIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_applied_additive_pattern_native.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;extrude&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;tray-annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-result-effect" "Result effect" "Backend unit" "ok" "2 passed" >}}

Validate independent native observations for a three-count body or feature pattern.

**Acceptance criteria**

- Body mode retains the receiver plus two new identities; feature mode retains one receiver; wrong cardinality is rejected in both modes.

Verification ID: `VER-SOLPAT-RESULT-EFFECT`

Verifies: [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.backend

Test: **[TEST-SOLPAT-RESULT-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/backend/test_native_result_contracts.py#L246)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_native_result_contracts.py::test_pattern_result_cardinality_is_defined_by_its_actual_source_mode&#91;feature_sources0-created0-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_native_result_contracts.py::test_pattern_result_cardinality_is_defined_by_its_actual_source_mode&#91;feature_sources1-created1-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-count-one-edit" "Count one edit" "SolidCraft native" "ok" "4 passed" >}}

Execute linear and rectangular patterns of a body or direct applied cut at count one, save, reopen and edit the count.

**Acceptance criteria**

- One SolidCraft pattern uses the named count expression and the exact body or cut source.
- Independent bounds, centers, closed volumes and original identity agree for 1 to 2 to 1.
- The SolidCraft pattern feature keeps its name after saved edits and reopen.

Verification ID: `VER-SOLPAT-COUNT-ONE-EDIT`

Verifies: [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one), [`BKS-SC-SOLPAT-COUNT-ONE`](#bks-sc-solpat-count-one)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-COUNT-ONE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/backend/solidcraft/test_adapter_pattern.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;False-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;False-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;True-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;True-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SOLPAT-BODY`](#spec-solpat-body) | Body | — |
| [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement) | Placement | — |
| [`SPEC-SOLPAT-PATH`](#spec-solpat-path) | Path | — |
| [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source) | Source | — |
| [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed) | Composed | — |
| [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) | Edit | — |
| [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive) | Additive | — |
| [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one) | Count one | — |
| [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body) | Body | [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`SPEC-SOLPAT-PATH`](#spec-solpat-path) |
| [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature) | Feature | [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed) | Composed | [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive) | Additive | [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-COUNT-ONE`](#bks-sc-solpat-count-one) | Count one | [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one) |

{{< /forge-details >}}

