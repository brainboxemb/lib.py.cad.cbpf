---
title: "Sketch profile selection"
sidebar:
  exclude: true
excludeSearch: true
---

Select initial grid positions.

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## profile_grid_select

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/preview.png)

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

Snapshot: **step0130**

Qualified source: `42867ccc9423ea34e79ca8b856c7d289fe04bb5a`

Qualification: **passed (adopted)**

### Sketch

#### select {#sketch-select}

Select exact normal disk regions from a rectangular single-circle grid. Indices are zero-based in the initial grid along authored directions. This selects fixed native curve identities, not pattern suppression. Newly generated positions are not added after edits. Deleting selected curves can invalidate the extrusion.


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

**Returns:** SketchProfileSelection. Owner-local profile selection for Sketch.extrude.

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_select/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/sketch.select/1.json)

#### exclude {#sketch-exclude}

Select exact normal disk regions from a rectangular single-circle grid. Indices are zero-based in the initial grid along authored directions. This selects fixed native curve identities, not pattern suppression. Newly generated positions are not added after edits. Deleting selected curves can invalidate the extrusion.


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

**Returns:** SketchProfileSelection. Owner-local profile selection for Sketch.extrude.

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_exclude/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_exclude/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/profile_grid_exclude/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/sketch.exclude/1.json)

### Features

#### extrude {#features-extrude-sketch}

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact support body; no independent infinite solid. Explicit Face support remains unchanged. The bounded cardinal datum path preserves its authored frame, with native face history when equivalent or an associative explicit datum plane when qualified. See the Step0073 design log. Finite joins and cuts on a supported extrusion's historical datum use its original associative frame and the current exact material receiver. Exact simple-profile side datums, literal rotation and bounded union supports follow the Sketch contract. This is distinct from through-all. General cut/intersection extrema and arbitrary contour-side support are not inferred from initial native geometry. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. Explicit profiles select the closed material region containing each local XY point; a point is not a radius or a selection area. Nested boundaries divide the sketch into distinct regions. In a centered 60 x 40 rectangle with a centered diameter-8 circle, (-20, 0) selects the outer region (plate with hole), (0, 0) selects the disk, and both points select the entire rectangle. Pattern handles select fixed initial grid identities; unlike suppress, they do not change the sketch. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Keep a through-all cut extrusion in a variable, subtract it from its receiver, then pass that exact variable to the body pattern to repeat the native cut. A finite cut can apply multiple independent closed regions from one detached explicit standard-plane sketch directly to the receiver, when the tool is unnamed, unshifted, not copied and has no sketch patterns. Standalone multi-body extrusion, named/copied tools, and split receiver results are not implied by this contract. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)
```

**Usage**

Extrude the source into a solid.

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Native through cut in exact source subtraction; no distance or dir.  |
| dir | [Direction](../../../api/geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Exact local XY points or a fixed owner-local grid subset.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. An extrusion Shape or deferred through-all tool.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**extrude_tube**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**extrude_xz**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/api-examples/features.extrude-sketch/7.json)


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

**8 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `42867ccc9423ea34e79ca8b856c7d289fe04bb5a`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-profsel-point-wire" "Point wire" "Legacy unit" "ok" "1 passed" >}}

Translate an exact point in the outer region of nested rectangle and circle.

**Acceptance criteria**

- The native profile field is exactly the authored point.

Verification ID: `VER-PROFSEL-POINT-WIRE`

Verifies: [`BKS-SC-PROFSEL-POINT`](#bks-sc-profsel-point)

Owner: unit.legacy

Test: **[TEST-PROFSEL-POINT-WIRE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/test_profile_selection.py#L8)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_point_selection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-invalid-points" "Invalid points" "Legacy unit" "ok" "4 passed" >}}

Request empty, duplicate, nonfinite or boolean point coordinates.

**Acceptance criteria**

- All four invalid inputs raise ForgeError.

Verification ID: `VER-PROFSEL-INVALID-POINTS`

Verifies: [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation)

Owner: unit.legacy

Test: **[TEST-PROFSEL-INVALID-POINTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/test_profile_selection.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/test_profile_selection.py::test_invalid_points&#91;points3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-grid-intent" "Grid intent" "Legacy unit" "ok" "1 passed" >}}

Resolve subset and complement of a three-position grid.

**Acceptance criteria**

- The selected index tuples are exactly the requested first index and its two-index complement.

Verification ID: `VER-PROFSEL-GRID-INTENT`

Verifies: [`SPEC-PROFSEL-GRID`](#spec-profsel-grid)

Owner: unit.legacy

Test: **[TEST-PROFSEL-GRID-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/test_profile_selection.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_pattern_subset_and_complement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-foreign-grid" "Foreign grid" "Legacy unit" "ok" "1 passed" >}}

Extrude a second sketch with a selection owned by the first.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-PROFSEL-FOREIGN-GRID`

Verifies: [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation)

Owner: unit.legacy

Test: **[TEST-PROFSEL-FOREIGN-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/test_profile_selection.py#L43)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_profile_selection.py::test_other_sketch_is_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-native-grid-count" "Native grid count" "Legacy native" "ok" "2 passed" >}}

Execute both select and exclude examples, reopen and increase plate width from 70 to 85 cm.

**Acceptance criteria**

- Expected IR agrees and material volume proves two or 61 cut disks respectively both before and after the edit. The measured result does not independently establish each boundary identity.
- One closed body has bounds (-350,-270,-7.5) to (350,270,7.5) mm initially and (-425,-270,-7.5) to (425,270,7.5) mm after the edit, with absolute tolerance 1e-6 mm.

Verification ID: `VER-PROFSEL-NATIVE-GRID-COUNT`

Verifies: [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit)

Owner: native.legacy

Test: **[TEST-PROFSEL-NATIVE-GRID-COUNT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/native_legacy/test_profile_selection_native.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_profile_selection_native.py::test_grid_selection&#91;exclude-61&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-1/tests/backend.xml) |
| tests/native_legacy/test_profile_selection_native.py::test_grid_selection&#91;select-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-native-nested-points" "Native nested points" "Legacy native" "ok" "3 passed" >}}

Execute outer, inner and combined nested point selections and edit the saved circle diameter.

**Acceptance criteria**

- Expected IR, closed bodies and total independent material volumes agree for all three regions at both diameters.
- Exactly one body spans Z = 0 to 10 mm; inside XY bounds are ±4 mm initially and ±6 mm after the edit, while outside and both retain X = ±30 mm and Y = ±20 mm, with absolute tolerance 1e-6 mm.

Verification ID: `VER-PROFSEL-NATIVE-NESTED-POINTS`

Verifies: [`SPEC-PROFSEL-POINT`](#spec-profsel-point), [`BKS-SC-PROFSEL-POINT`](#bks-sc-profsel-point)

Owner: native.legacy

Test: **[TEST-PROFSEL-NATIVE-NESTED-POINTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/native_legacy/test_profile_selection_native.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_profile_selection_native.py::test_exact_nested_points&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-1/tests/backend.xml) |
| tests/native_legacy/test_profile_selection_native.py::test_exact_nested_points&#91;inside&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-1/tests/backend.xml) |
| tests/native_legacy/test_profile_selection_native.py::test_exact_nested_points&#91;outside&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-invalid-grid" "Invalid grid" "Frontend unit" "ok" "7 passed" >}}

Extrude a grid with invalid index requests or an empty complement.

**Acceptance criteria**

- Seven invalid requests raise ForgeError before backend execution.

Verification ID: `VER-PROFSEL-INVALID-GRID`

Verifies: [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation)

Owner: unit.frontend

Test: **[TEST-PROFSEL-INVALID-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_profile_selection_validation.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;boolean-index&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;empty-complement&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;empty-request&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;out-of-range&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_profile_selection_validation.py::test_invalid_grid_selection&#91;suppressed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profsel-native-identities" "Native identities" "Forge native" "ok" "1 passed" >}}

Observe selected boundary identities across grid growth and deletion of a selected curve.

**Acceptance criteria**

- Initial selected IDs match independently observed positions and remain fixed during growth; deleting one selected curve produces an explicit parameter-change or feature error rather than silent reselection.

Verification ID: `VER-PROFSEL-NATIVE-IDENTITIES`

Verifies: [`BKS-SC-PROFSEL-GRID`](#bks-sc-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit)

Owner: integration.forge

Test: **[TEST-PROFSEL-NATIVE-IDENTITIES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/integration/forge/test_profile_identity_native.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_profile_identity_native.py::test_fixed_grid_profiles_survive_growth_and_characterize_deletion | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-PROFSEL-POINT`](#spec-profsel-point) | Point | — |
| [`SPEC-PROFSEL-GRID`](#spec-profsel-grid) | Grid | — |
| [`SPEC-PROFSEL-VALIDATION`](#spec-profsel-validation) | Validation | — |
| [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit) | Edit | `REQ-013`, `REQ-014` |
| [`BKS-SC-PROFSEL-POINT`](#bks-sc-profsel-point) | Point | [`SPEC-PROFSEL-POINT`](#spec-profsel-point) |
| [`BKS-SC-PROFSEL-GRID`](#bks-sc-profsel-grid) | Grid | [`SPEC-PROFSEL-GRID`](#spec-profsel-grid), [`SPEC-PROFSEL-EDIT`](#spec-profsel-edit) |

{{< /forge-details >}}

