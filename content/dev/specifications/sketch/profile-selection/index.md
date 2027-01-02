---
title: "Sketch profile selection"
sidebar:
  exclude: true
excludeSearch: true
---

Select specified regions from the initial grid.

Snapshot **step0200** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Cut only two selected circular regions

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-profsel-point" "Point" >}} | Explicit finite local XY points select exact closed material regions, not a radius or area. Strictly nested boundaries distinguish the inner disk from surrounding material. |
| {{< forge-anchor "spec-profsel-grid" "Grid" >}} | Select a subset or complement of initial zero-based normal disk positions in a rectangular single-circle grid belonging to the extrusion sketch. Selection does not change sketch construction geometry. |
| {{< forge-anchor "spec-profsel-validation" "Validation" >}} | Reject empty, duplicate or invalid points, foreign sketch selections, invalid or suppressed grid indices and an empty resulting subset. |
| {{< forge-anchor "spec-profsel-edit" "Edit" >}} | Grid selections bind fixed initial native curve identities. Newly created grid positions are not added automatically. Deleting a selected curve can invalidate the extrusion. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0200**

Qualified source: `6d2b76301be9a7c050006934770d679d36d46f5e`

Qualification: **passed**

### Sketch

#### select {#sketch-select}

Choose the circular regions at the specified initial grid indices. Other regions are not selected.

The grid must be a rectangular pattern of one circle. Indices (i, j) are zero-based positions in the original grid, along the specified local pattern directions.

The selection identifies the circular regions to extrude. It does not remove or suppress curves in the sketch. Pass the result to the profiles argument of Sketch.extrude.

**Parameter changes.** The selected regions are fixed to the initial set of curves. New grid positions created by a count change are not automatically included. Deleting a selected curve can invalidate the extrusion. SolidCraft 0.74.0 warns when it omits a deleted selected region; it does not select a different curve in its place.


```python
grid.select(indices)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| indices | list&#91;tuple&#91;int, int&#93;&#93; | — | Required | Initial grid positions.  |

**Returns:** ProfileSelection. Selected regions for Sketch.extrude in the same sketch.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_select/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/sketch.select/1.json)

#### exclude {#sketch-exclude}

Choose every circular region in the initial grid except the positions listed in indices.

The grid must be a rectangular pattern of one circle. Indices (i, j) are zero-based positions in the original grid, along the specified local pattern directions.

The selection identifies the circular regions to extrude. It does not remove or suppress curves in the sketch. Pass the result to the profiles argument of Sketch.extrude.

**Parameter changes.** The selected regions are fixed to the initial set of curves. New grid positions created by a count change are not automatically included. Deleting a selected curve can invalidate the extrusion. SolidCraft 0.74.0 warns when it omits a deleted selected region; it does not select a different curve in its place.


```python
grid.exclude(indices)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| indices | list&#91;tuple&#91;int, int&#93;&#93; | — | Required | Initial grid positions.  |

**Returns:** ProfileSelection. Selected regions for Sketch.extrude in the same sketch.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_exclude/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_exclude/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_grid_exclude/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/sketch.exclude/1.json)

### Features

#### extrude {#features-extrude-sketch}

Extrude a completed sketch along its plane normal. Use the resulting solid on its own, add it to another body with +, or subtract it with -. A through-all extrusion is a cutting tool, not a standalone solid.

**Distance and direction.** Measure the extrusion along the positive normal of the sketch plane. The distance is in millimeters and must be finite and nonzero. A positive value follows the normal; a negative value reverses it. If you specify dir, the distance must be positive.

Measured along the sketch normal, extrude(10) spans 0 to 10 mm, extrude(-10) spans -10 to 0 mm, and extrude(10, dir=Direction.BOTH) spans -5 to 5 mm. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) spans -2 to 8 mm along the normal. Do not combine a tuple with dir. The scalar distance may contain parameter expressions, including independent signed tuple bounds.

**Open and reference bounds.** None inside a tuple is an unbounded side; a zero value is a finite endpoint. Open bounds require subtraction from the exact support body and cannot be named. For a finite reference end use ToObject(plane, offset=0) in the corresponding tuple position. Use a reusable parallel construction plane; offset follows that side's travel direction. A body-face end reference is not included in this initial contract. For example, extrude((0, ToObject(upper))) extends from the sketch to upper.

**Start and next body.** start_offset shifts the start along the sketch normal, independent of extrusion direction. from_object selects a reusable parallel plane as the start of a finite extrusion. The start controls do not combine with open/reference ends or To Next. to_next=True stops at the next body in the chosen direction. Use it without distance or BOTH; it uses earlier material in declaration order. It creates a separate solid or cuts an exact receiver, not an automatic join. These modes do not add support for arbitrary faces, occurrences, taper, independent text or sheet-specific operations.

**Repeating a finite applied extrusion.** An ordinary unnamed finite sketch extrusion selected as an applied feature can use a positioned standard sketch or a scalar start_offset. Its join or cut is applied directly to the exact receiver. Retain the tool variable and use it as the feature mirror source. No construction plane is needed for a scalar start offset. The independent tool and sheet restrictions remain.

**Profile selection.** Use local XY points to select the closed material regions to extrude. Each point identifies a region, not a radius or selection area. Nested boundaries form distinct regions.

For a centered 60 x 40 mm rectangle containing a centered circle of diameter 8 mm, select (-20, 0) for the plate with a hole, (0, 0) for the circular disk, or both points for the entire rectangle.

To extrude only selected members of a sketch pattern, pass a selection from that pattern. The selection refers to positions in the original grid. It does not suppress or remove curves from the sketch.

**Through-all cuts.** Define the sketch on an actual Face or a supported cardinal body reference such as plate.top, not the origin or center reference. Set through_all=True and subtract the resulting tool from that same support body. This creates a through cut, not an independent infinite solid. To repeat the cut with a body pattern, retain the extrusion in a variable and pass that exact variable as the pattern source after subtraction. Omit distance, dir and name when using through_all=True.

**Sketch plane and attached geometry.** An explicit Sketch retains its defined plane. A sketch defined on a Face remains attached to that face. A sketch on a supported top, bottom, front, back, left or right datum retains the coordinate system of that datum. SolidCraft uses the corresponding face or a construction plane linked to the source geometry, where supported.

A finite extrusion used to add or remove material from a body can refer to a supported datum of an earlier extrusion. Its position and orientation follow that datum, while the Boolean operation acts on the current body. This is separate from through-all cutting.

See the Sketch definition for supported side datums on simple profiles, fixed rotations and datums on joined bodies. Forge does not derive arbitrary contour-side datums or general extreme points of a cut or intersection from the initial SolidCraft geometry.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

A finite cut or join may use several separate closed regions in a sketch on a standard plane that is not attached to another body. The extrusion tool must be unnamed, must not be moved or copied, and the sketch may contain supported sketch patterns and mirrors. This does not establish support for standalone extrusion into multiple bodies, named or copied tools with multiple regions, or operations that produce multiple receiver bodies.

**Independent lettering.** A sketch containing one Text2D entity on a standard plane can be extruded into separate closed bodies, one for each disconnected material region. Letter openings remain empty. Use a finite one-sided distance and position the text with its sketch coordinates. The result cannot be given one body name or used as a single-body operand. Existing face-attached raised and engraved lettering remains supported.

**Taper.** Use taper_deg on a finite one-sided extrusion of a closed profile or selected sketch region, independently of its drawing entities. Positive angles expand away from the sketch plane; negative angles contract. Literal zero produces a straight extrusion; a parameter initially equal to zero remains editable. Ordinary region selection and result restrictions still apply. The CAD system must be able to construct the offset geometry; an invalid offset fails. Taper excludes through-all, symmetric, interval and shifted/reference extents. A parameter-driven signed distance must initially be positive. Verified examples cover straight-sided contours, curved boundaries, selected annular regions and joined or cut material. Other combinations depend on the existing extrusion support and CAD geometry validity.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0, start_offset=0, from_object=None, to_next=False)
```

**Usage**

Extrude an annular sketch into a 40 mm long tube.

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

Plate with a hole

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

Only the circular disk

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

Entire rectangle without a hole

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

Terminate at an independently editable plane.

```python
from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

reach_mm = Parameter("reach_mm", 30)
upper = Plane.XY.move(z=reach_mm)
with Sketch("Profile") as sketch:
    Circle2D(d=10)
model = sketch.extrude((0, ToObject(upper)))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;ExtentSide, ExtentSide&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Cut through the entire support body. Use only in subtraction; omit distance, dir and name.  |
| dir | [Direction](../../../api/geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; ProfileSelection &#124; None | — | None | Points in the sketch XY plane identifying closed regions, or a selection from a pattern in the same sketch.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |
| start_offset | Scalar | mm | 0 | Signed start offset along the sketch normal.  |
| from_object | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) &#124; None | — | None | Reusable parallel reference plane defining the finite extrusion start.  |
| to_next | bool | — | False | One-sided termination at the next body; omit distance and do not use BOTH.  |

**Returns:** Shape3D. A Shape3D representing a solid, independent text solids or a cutting tool.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Tube extruded from two concentric circles**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**Extrusion from the XZ sketch plane**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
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

**Plate with a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

**Only the circular disk**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

**Entire rectangle without a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/7.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Point {#bks-sc-profsel-point}

Bind exact local XY points to the native extrusion profile request.

Realizes: [`SPEC-PROFSEL-POINT`](#spec-profsel-point)

#### solidcraft · Grid {#bks-sc-profsel-grid}

Resolve initial grid positions to observed native circle identities and bind the selected boundaries to the extrusion rather than using all profiles or construction suppression.

Realizes: [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit)

{{< /forge-details >}}

## Verification evidence

**10 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0200** · Qualification: **passed**

Qualified source: `6d2b76301be9a7c050006934770d679d36d46f5e`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.79.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-pat-linear-extent-profile" "Linear extent profile" "SolidCraft native" "ok" "2 passed" >}}

Select initial profiles of count-one and four-instance extent rows and edit the saved extent.

**Acceptance criteria**

- The exact selected disk regions retain their logical curve identities and expected bore centers and volume.
- A collapsed row resolves the original without introducing a second profile.

Verification ID: `VER-PAT-LINEAR-EXTENT-PROFILE`

Verifies: `BKS-SC-SKPAT-LINEAR-EXTENT`, [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-EXTENT-PROFILE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L272)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_extent_selected_profiles&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_extent_selected_profiles&#91;4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-point-wire" "Point wire" "Legacy unit" "ok" "1 passed" >}}

Translate an exact point in the outer region of nested rectangle and circle.

**Acceptance criteria**

- The native profile field is exactly the authored point.

Verification ID: `VER-PROFSEL-POINT-WIRE`

Verifies: [`BKS-SC-PROFSEL-POINT`](#bks-sc-profsel-point)

Owner: unit.legacy

Test: **[TEST-PROFSEL-POINT-WIRE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/test_profile_selection.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_point_selection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-invalid-points" "Invalid points" "Legacy unit" "ok" "4 passed" >}}

Request empty, duplicate, nonfinite or boolean point coordinates.

**Acceptance criteria**

- All four invalid inputs raise ForgeError.

Verification ID: `VER-PROFSEL-INVALID-POINTS`

Verifies: [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation)

Owner: unit.legacy

Test: **[TEST-PROFSEL-INVALID-POINTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/test_profile_selection.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-grid-intent" "Grid intent" "Legacy unit" "ok" "1 passed" >}}

Resolve subset and complement of a three-position grid.

**Acceptance criteria**

- The selected index tuples are exactly the requested first index and its two-index complement.

Verification ID: `VER-PROFSEL-GRID-INTENT`

Verifies: [`SPEC-PROFSEL-GRID`](#spec-profsel-grid)

Owner: unit.legacy

Test: **[TEST-PROFSEL-GRID-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/test_profile_selection.py#L38)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_pattern_subset_and_complement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-foreign-grid" "Foreign grid" "Legacy unit" "ok" "1 passed" >}}

Extrude a second sketch with a selection owned by the first.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-PROFSEL-FOREIGN-GRID`

Verifies: [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation)

Owner: unit.legacy

Test: **[TEST-PROFSEL-FOREIGN-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/test_profile_selection.py#L63)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_other_sketch_is_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-native-grid-count" "Native grid count" "Legacy native" "ok" "2 passed" >}}

Execute both select and exclude examples, reopen and increase plate width from 70 to 85 cm.

**Acceptance criteria**

- Expected IR agrees and material volume proves two or 61 cut disks respectively both before and after the edit. The measured result does not independently establish each boundary identity.
- One closed body has bounds (-350,-270,-7.5) to (350,270,7.5) mm initially and (-425,-270,-7.5) to (425,270,7.5) mm after the edit, with absolute tolerance 1e-6 mm.

Verification ID: `VER-PROFSEL-NATIVE-GRID-COUNT`

Verifies: [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit)

Owner: native.legacy

Test: **[TEST-PROFSEL-NATIVE-GRID-COUNT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/native_legacy/test_profile_selection_native.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_profile_selection_native.py::test_grid_selection&#91;exclude-61&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_profile_selection_native.py::test_grid_selection&#91;select-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-native-nested-points" "Native nested points" "Legacy native" "ok" "3 passed" >}}

Execute outer, inner and combined nested point selections and edit the saved circle diameter.

**Acceptance criteria**

- Expected IR, closed bodies and total independent material volumes agree for all three regions at both diameters.
- Exactly one body spans Z = 0 to 10 mm; inside XY bounds are ±4 mm initially and ±6 mm after the edit, while outside and both retain X = ±30 mm and Y = ±20 mm, with absolute tolerance 1e-6 mm.

Verification ID: `VER-PROFSEL-NATIVE-NESTED-POINTS`

Verifies: [`SPEC-PROFSEL-POINT`](#spec-profsel-point), [`BKS-SC-PROFSEL-POINT`](#bks-sc-profsel-point)

Owner: native.legacy

Test: **[TEST-PROFSEL-NATIVE-NESTED-POINTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/native_legacy/test_profile_selection_native.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_profile_selection_native.py::test_exact_nested_points&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_profile_selection_native.py::test_exact_nested_points&#91;inside&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_profile_selection_native.py::test_exact_nested_points&#91;outside&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-invalid-grid" "Invalid grid" "Frontend unit" "ok" "7 passed" >}}

Extrude a grid with invalid index requests or an empty complement.

**Acceptance criteria**

- Seven invalid requests raise ForgeError before backend execution.

Verification ID: `VER-PROFSEL-INVALID-GRID`

Verifies: [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation)

Owner: unit.frontend

Test: **[TEST-PROFSEL-INVALID-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_profile_selection_validation.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;boolean-index&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;empty-complement&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;empty-request&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;out-of-range&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;suppressed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-native-identities" "Native identities" "Forge native" "ok" "1 passed" >}}

Observe selected boundary identities across grid growth and deletion of a selected curve.

**Acceptance criteria**

- Initial selected IDs match independently observed positions and remain fixed during growth. On SolidCraft 0.74.0, deletion of a selected curve retains its ID in the feature definition, explicitly warns that the region is omitted, and cuts only the surviving selected bore. Its exact position and independent volume agree after saving and reopening; no other curve replaces the deleted selection.

Verification ID: `VER-PROFSEL-NATIVE-IDENTITIES`

Verifies: [`BKS-SC-PROFSEL-GRID`](#bks-sc-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit)

Owner: integration.forge

Test: **[TEST-PROFSEL-NATIVE-IDENTITIES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_profile_identity_native.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_profile_identity_native.py::test_fixed_grid_profiles_survive_growth_and_characterize_deletion | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-signed-replay" "Signed replay" "SolidCraft native" "ok" "2 passed" >}}

Select the original and a generated disk on a signed row or grid, then save, reopen and edit pitch signs.

**Acceptance criteria**

- The exact initially selected curve IDs, independent cut centers, closed plate volume and bounds agree after every saved edit.

Verification ID: `VER-PROFSEL-SIGNED-REPLAY`

Verifies: [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit), [`BKS-SC-PROFSEL-GRID`](#bks-sc-profsel-grid)

Owner: integration.backend.solidcraft

Test: **[TEST-PROFSEL-SIGNED-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_pattern.py#L375)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_selected_profiles&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_selected_profiles&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-PROFSEL-POINT`](#spec-profsel-point) | Point | — |
| [`SPEC-PROFSEL-GRID`](#spec-profsel-grid) | Grid | — |
| [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation) | Validation | — |
| [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit) | Edit | — |
| [`BKS-SC-PROFSEL-POINT`](#bks-sc-profsel-point) | Point | [`SPEC-PROFSEL-POINT`](#spec-profsel-point) |
| [`BKS-SC-PROFSEL-GRID`](#bks-sc-profsel-grid) | Grid | [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit) |

{{< /forge-details >}}

