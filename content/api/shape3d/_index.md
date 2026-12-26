---
title: "Shape3D"
---

Common 3D geometry interface. Primitives and the results of solid modeling operations are shapes.

## Creating geometry

See [primitives](../primitives3d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [with_material](../materials/#shape3d-with-material) | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to a completed body. |
| [chamfer](../features/#features-chamfer) | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with equal or unequal setbacks. |
| [draft](../features/#features-draft) | `shape.draft(angle_deg, *, faces, neutral_plane, pull=None)` | Tilt selected planar faces around a neutral plane. |
| [fillet](../features/#features-fillet) | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a constant radius. |
| [circular_pattern](../features/#features-shape-circular-pattern) | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature around an axis. |
| [linear_pattern](../features/#features-shape-linear-pattern) | `shape.linear_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature along a straight line. |
| [path_pattern](../features/#features-shape-path-pattern) | `shape.path_pattern(source=None, *, path, count, spacing, feature=None, suppress=None)` | Repeat a body or applied feature along a closed sketch path. |
| [rectangular_pattern](../features/#features-shape-rectangular-pattern) | `shape.rectangular_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, plane=Plane.XY, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature in a rectangular grid. |
| [shell](../features/#features-shell) | `shape.shell(thickness, *, open=Faces.TOP)` | Hollow a solid with a constant inward wall thickness. |
| [flange](../sheet-metal/#features-flange) | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add bent flanges along straight edges of a sheet. |
| [fold](../sheet-metal/#features-fold) | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Bend a sheet along a straight fold line. |
| [hem](../sheet-metal/#features-hem) | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold a straight sheet edge back through 180 degrees. |
| [path_flange](../sheet-metal/#features-path-flange) | `shape.path_flange(*, edge, path, radius=None)` | Add a sheet flange along a connected straight-segment path. |
| [perforate](../sheet-metal/#features-perforate) | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Specify a manufacturing perforation pattern on a sheet. |
| [align](../transformations/#transformations-align) | `shape.align(target, child)` | Translate a body until two parallel reference planes coincide. |
| [at](../transformations/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Position a body at absolute coordinates. |
| [attach](../transformations/#transformations-attach) | `shape.attach(target, child)` | Position and orient a body using two named references. |
| [mirror](../transformations/#transformations-mirror) | `shape.mirror(plane, *, source=None, feature=None)` | Reflect a body or selected applied features across a plane. |
| [move](../transformations/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Translate a body by relative XYZ distances. |
| [on](../transformations/#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the bottom of a body on a target reference. |
| [rotate](../transformations/#transformations-rotate) | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body about its local origin. |
| [scale](../transformations/#transformations-scale) | `shape.scale(factor, *, origin=(0, 0, 0))` | Scale material about a fixed or associative point. |
| [split](../transformations/#transformations-split) | `shape.split(plane, *, keep=Keep.BOTH)` | Partition a solid with an owner-local plane. |
| [configure](../shape3d/#shape3d-configure) | `shape.configure(*, active, columns, rows, drives=None)` | Define editable configurations for a completed body. |
| [copy](../shape3d/#shape3d-copy) | `shape.copy(*, name=None)` | Create an independent copy of a body. |
| [face](../shape3d/#shape3d-face) | `shape.face(selector)` | Select a planar face of a body. |
| [feature_suppress_when](../shape3d/#shape3d-feature-suppress-when) | `shape.feature_suppress_when(source, parameter, *, below)` | Suppress an applied cut when an input is below a threshold. |
| [name](../shape3d/#shape3d-name) | `shape.name` | Read the explicitly assigned body name. |
| [rename](../shape3d/#shape3d-rename) | `shape.rename(name)` | Assign a new name to a body. |
| [segments](../shape3d/#shape3d-segments) | `shape.segments` | Read the names and references of original profile segments. |
| [set](../shape3d/#shape3d-set) | `shape.set(**changes)` | Change existing model parameters after geometry is created. |
| [vertices](../shape3d/#shape3d-vertices) | `shape.vertices` | Read the names and references of original profile vertices. |
| [with_appearance](../shape3d/#shape3d-with-appearance) | `shape.with_appearance(color)` | Set the display color of a completed body. |
| [Addition](../booleans/#booleans-add) | `a + b` | Join two solids or apply a placed feature. |
| [Cut](../booleans/#booleans-cut) | `a - b` | Remove the right solid from the left solid. |
| [Intersect](../booleans/#booleans-intersect) | `a &amp; b` | Keep only the overlapping material of two solids. |
| [Union](../booleans/#booleans-union) | `a &#124; b` | Join two solids into one part. |


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed**

Source revision: `b2411b5fe5d6088bc716c7a2d14ead891e1748a9`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#shape3d}

#### Shape3D.configure {#shape3d-configure}

**Method** — Define editable configurations for a completed body.

**Usage**

Define an editable size table.

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)})
```

**Syntax**

```python
shape.configure(*, active, columns, rows, drives=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Editable parameters and completed named features, in column order.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Named rows with one value per column.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox controls for parameter overrides.  |

**Returns:** Shape3D. The same final shape.

**Behavior and limitations**

Create a table of named design variants for one final body. Each row specifies parameter values and feature suppression states. The active row is applied after SolidCraft builds the geometry.

**Columns and rows.** Supply the actual editable Parameter objects or completed named Feature objects as columns, in the intended order. Each row supplies one value per column. Numeric parameter values use the declared parameter units. Expression strings are validated by SolidCraft. A Boolean True in a feature column suppresses that feature.

**Independent controls.** Use drives to define named checkboxes that override configured parameter values independently of the selected row. The configuration is attached to the completed body; it does not create separate bodies for the different rows.

{{< forge-details "Complete examples" >}}

**Size table**

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(
    active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)}
)
```

{{< /forge-details >}}

**Size table:** {{< forge-example-link "main" "examples/configured_body/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/configured_body/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/configured_body/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/configured_body/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.configure/1.json)

{{< /forge-details >}}

#### Shape3D.copy {#shape3d-copy}

**Method** — Create an independent copy of a body.

**Usage**

Keep both independent bodies.

```python
from cbpf import Box

left = Box(60, 40, 10, name="Left")
right = left.copy(name="Right").move(x=100)
```

**Syntax**

```python
shape.copy(*, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional name of the copied body.  |

**Returns:** Shape3D. A new independent body shape.

**Behavior and limitations**

Copy the current body without rebuilding its source features. The source remains in the model when working inside an active model-building context.

The copied body can be named, positioned and modified independently. It is not a linked component occurrence. For example, left.copy(name="Right").move(x=100) creates a separate copy displaced by 100 mm along X.

The source must be a current body in the active owning context. If only the copied body is required, select it explicitly as the model result.

{{< forge-details "Complete examples" >}}

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

{{< /forge-details >}}

**Independent named copy:** {{< forge-example-link "main" "examples/body_copy/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.copy/1.json)

{{< /forge-details >}}

#### Shape3D.face {#shape3d-face}

**Method** — Select a planar face of a body.

**Usage**

Select the top of a moved plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20)
face = plate.face(Faces.TOP)
```

**Syntax**

```python
shape.face(selector)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| selector | [Faces](../geometry/#geometry-faces) | — | Required | Outward face direction or a shell surface selector.  |

**Returns:** Face. A face reference resolved when the model is evaluated.

**Behavior and limitations**

Select a planar face by its outward direction in the owning component's coordinate system, or by its relationship to an earlier shell operation. The result is a Face reference to the particular body version, not a bounding-box point or a CAD face number.

**Cardinal faces.** A standard Faces selector requires one matching planar face. Missing or ambiguous matches are rejected. Unlike body.top, face(Faces.TOP) does not choose the highest of several parallel faces. Use the reference as the support for a sketch, for example Sketch(plane=plate.face(Faces.TOP)).

**Shell surfaces.** INNER_* selects the offset surface of the corresponding original face; OUTER_* selects its surviving exterior surface; RIM_* selects the opening rim. The relationship to the original face must still be identifiable in SolidCraft. Missing or changed relationships are rejected rather than selecting another parallel face.

{{< forge-details "Complete examples" >}}

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Planar face selection**

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

{{< /forge-details >}}

**Face-attached through cut:** {{< forge-example-link "main" "examples/face_through/model.py" >}}

**Planar face selection:** {{< forge-example-link "main" "examples/face_selection/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.face/2.json)

{{< /forge-details >}}

#### Shape3D.feature_suppress_when {#shape3d-feature-suppress-when}

**Method** — Suppress an applied cut when an input is below a threshold.

**Usage**

Construct with the cut present, then set the length below its threshold.

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

Variable-length mounting rail: construct at 250 mm, then set the final length to 50 mm. The three independent patterns grow from the same fixed start. Count includes the seed; the transverse cut is disabled below 91.7 mm rather than using a zero count. The first complete round hole needs 18.75 mm, and the first longitudinal slot needs 42.5 mm. This example covers the flat web over 50–2000 mm, not the folded assembly. Keep a positive transverse sketch count while its applied cut is suppressed. At exactly the cut threshold the opening may touch the boundary; use clearance if an enclosed opening is required.

```python
from cbpf import (
    Anchor,
    Axis,
    Box,
    Circle2D,
    Faces,
    Sketch,
    SlotOverall2D,
    cadmath,
    num,
)

length_mm = 250

ROUND_PITCH_MM = 50
REPEAT_PITCH_MM = 100
TRANSVERSE_END_MM = 91.7

round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.max(
    1, cadmath.floor((length_mm - TRANSVERSE_END_MM) / REPEAT_PITCH_MM) + 1
)

rail = Box(27, length_mm, 1.25, anchor=Anchor.FRONT_BOTTOM)
with Sketch("Rail openings", plane=rail.face(Faces.TOP)) as openings:
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = SlotOverall2D((0, 32.5), (0, 42.5), 6.4)
    openings.linear_pattern(
        round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y
    )
    openings.linear_pattern(
        longitudinal_slot,
        count=longitudinal_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )
rail = rail - openings.extrude(through_all=True)

# The sketch has at least one source; the physical cut is optional.
with Sketch("Transverse openings", plane=rail.face(Faces.TOP)) as transverse:
    slot = SlotOverall2D((-7.5, 87.5), (7.5, 87.5), 8.4)
    transverse.linear_pattern(
        slot, count=transverse_count, spacing=REPEAT_PITCH_MM, direction=Axis.Y
    )
tool = transverse.extrude(through_all=True)
model = rail - tool

model.feature_suppress_when(tool, length_mm, below=num(TRANSVERSE_END_MM))
model.set(length_mm=50)
```

**Syntax**

```python
shape.feature_suppress_when(source, parameter, *, below)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole | — | Required | Original cutter or placed hole previously applied to the body.  |
| parameter | Scalar | — | Required | Editable input parameter or a fixed sheet length.  |
| below | float | — | Required | Threshold in the editable input's declared unit, or mm for fixed lengths.  |

**Returns:** Shape3D. The same final body.

**Behavior and limitations**

Use this method to switch a cut off automatically when a dimension becomes too small for it. Pass the original cutter or placed Hole that was already applied to the body; no explicit feature name or Feature context is required.

**Threshold.** Below the threshold the cut is suppressed. At or above it the same cut is restored. The threshold uses the editable input's declared unit. Keep pattern counts positive.

**Ordinary solids.** The cut must be the final direct operation and must be active in the nominal design.

**Sheet metal.** A full-depth cut in XY on the flat sheet may precede folds. Declare the switch on the completed sheet, including a sheet defined inside a reusable component. If the cut is initially absent at the requested length, it is stored in the suppressed state. Each independent sheet definition may declare one automatic switch; linked occurrences share that definition.

**Input dimension.** Use an editable input parameter. Derived expressions depending on parameters cannot drive the switch. For sheet metal only, a fixed numeric length or a parameter-free length expression can select the nominal state without creating an editable parameter or a switching rule. The threshold for such a fixed length is in millimeters.

**Model updates.** For editable inputs, SolidCraft stores complementary switching rules and a nominal configuration row. Editing the input updates the cut without rerunning Python. When used with set, the final parameter change occurs after the rules are installed. Combining automatic switches with manual configurations is not yet supported.

{{< forge-details "Complete examples" >}}

**Optional cut**

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

{{< /forge-details >}}

**Optional cut:** {{< forge-example-link "main" "examples/optional_cut_set/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/optional_cut_set/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/optional_cut_set/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/optional_cut_set/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.feature-suppress-when/1.json)

{{< /forge-details >}}

#### Shape3D.name {#shape3d-name}

**Property** — Read the explicitly assigned body name.

**Usage**

Read a body name.

```python
from cbpf import Box

plate = Box(60, 40, 10, name="BasePlate")
assert plate.name == "BasePlate"
```

**Syntax**

```python
shape.name
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** str &#124; None. The assigned name or None.

**Behavior and limitations**

Return the body name specified in the constructor or assigned through rename. If no name was provided, return None.

This property does not query SolidCraft. Names generated automatically by the CAD system are not returned here.

{{< forge-details "Complete examples" >}}

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

{{< /forge-details >}}

**Independent named copy:** {{< forge-example-link "main" "examples/body_copy/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.name/1.json)

{{< /forge-details >}}

#### Shape3D.rename {#shape3d-rename}

**Method** — Assign a new name to a body.

**Usage**

Rename a body and retain the result.

```python
from cbpf import Box

plate = Box(60, 40, 10)
plate = plate.rename("BasePlate")
```

**Syntax**

```python
shape.rename(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Nonempty new body name.  |

**Returns:** Shape3D. A new named shape with unchanged geometry.

**Behavior and limitations**

Return a body with the specified nonempty name and unchanged geometry. The corresponding SolidCraft body name changes when the model is evaluated.

Inside a model-building context, the renamed body replaces the source among the final bodies. Assign the returned value to a variable if it is needed in subsequent Python expressions.

{{< forge-details "Complete examples" >}}

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

{{< /forge-details >}}

**Independent named copy:** {{< forge-example-link "main" "examples/body_copy/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.rename/1.json)

{{< /forge-details >}}

#### Shape3D.segments {#shape3d-segments}

**Property** — Read the names and references of original profile segments.

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(body.segments.names)
reference = body.segments["b"]
model = body
```

**Syntax**

```python
shape.segments
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;SegmentReference&#93;. A read-only collection of named geometry references.

**Behavior and limitations**

Read an ordered, read-only collection of the named segments in the body's original contour. Use body.segments.names to list the names, or body.segments&#91;"name"&#93; to obtain a segment reference for an edge selector or for Draft on a supported direct contour extrusion.

The collection describes the original contour, not the current SolidCraft edge list. A segment can remain listed even if its corresponding edge was removed by a later operation. Such an edge may no longer be selectable.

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

{{< /forge-details >}}

**Named polygon:** {{< forge-example-link "main" "examples/polygon/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.segments/1.json)

{{< /forge-details >}}

#### Shape3D.set {#shape3d-set}

**Method** — Change existing model parameters after geometry is created.

**Usage**

Construct at 250 mm and then change the existing input parameter.

```python
from cbpf import Box

length_mm = 250
model = Box(length_mm, 27, 4)
model.set(length_mm=50)
```

**Syntax**

```python
shape.set(**changes)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Parameter names and their new values or expressions.  |

**Returns:** Shape3D. The same completed model.

**Behavior and limitations**

Specify new values for existing named parameters as keyword arguments. The changes are applied as one batch to the completed model after its geometry has been constructed.

Numeric values use the declared unit of the parameter. Expressions retain their relationships to other parameters. The original construction values remain intact; the edits are stored as final model changes.

This method returns the same completed model. It does not rerun the Python source.

{{< forge-details "Complete examples" >}}

**Post-construction length**

```python
from cbpf import Box

length_mm = 250
width_mm = 27
model = Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

{{< /forge-details >}}

**Post-construction length:** {{< forge-example-link "main" "examples/model_set_literal/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/model_set_literal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/model_set_literal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/model_set_literal/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.set/1.json)

{{< /forge-details >}}

#### Shape3D.vertices {#shape3d-vertices}

**Property** — Read the names and references of original profile vertices.

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(body.vertices.names)
reference = body.vertices["b"]
model = body
```

**Syntax**

```python
shape.vertices
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;VertexReference&#93;. A read-only collection of named geometry references.

**Behavior and limitations**

Read an ordered, read-only collection of the named theoretical vertices in the body's original contour. Use body.vertices.names to list the names, or body.vertices&#91;"name"&#93; to obtain a vertex reference for an edge selector.

The collection describes the original contour before corner rounding and later solid operations, not the current SolidCraft vertex list. An edge generated from a listed vertex may no longer be selectable if later geometry removed it.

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

{{< /forge-details >}}

**Named polygon:** {{< forge-example-link "main" "examples/polygon/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.vertices/1.json)

{{< /forge-details >}}

#### Shape3D.with_appearance {#shape3d-with-appearance}

**Method** — Set the display color of a completed body.

**Usage**

Color a body red.

```python
from cbpf import Box

body = Box(20, 10, 5).with_appearance("#B80D0A")
```

**Syntax**

```python
shape.with_appearance(color)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque RGB hex color.  |

**Returns:** Shape3D. A new shape with unchanged geometry.

**Behavior and limitations**

Assign an opaque RGB color using a hexadecimal string such as "#B80D0A". Apply the appearance after the modeling operations.

An explicitly assigned appearance overrides the material's default color. The physical material, density and body geometry remain unchanged.

{{< forge-details "Complete examples" >}}

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

{{< /forge-details >}}

**Material and independent appearance:** {{< forge-example-link "main" "examples/presentation/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/shape3d.with-appearance/1.json)

{{< /forge-details >}}


## Related API

- {{< forge-anchor "shape3d-with-material" "" >}} [Shape3D.with_material](../materials/#shape3d-with-material)
