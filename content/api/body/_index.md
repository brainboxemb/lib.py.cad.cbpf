---
title: "Body operations"
---


## Reference {#modeling-api}

Snapshot: **step0107**

Qualified source: `a6c9644cb286d2f9f93d42f5aa0fa57f9f1ce1fd`

Qualification: **passed**

### Body operations

#### configure {#body-configure}

One final body, ordered parameter and named Feature columns, rows and independent drives. Numeric cells use declared units; expression text is validated by the native backend. True suppresses a feature. The active row is applied after native geometry is built.


```python
shape.configure(*, active, columns, rows, drives=None)
```

**Usage**

Define a native size table.

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)})
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Exact editable model parameters and completed named features.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Ordered row values.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox overrides.  |

**Returns:** Shape. The same final shape.

**Complete examples**

**Size table**

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(
    active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)}
)
```

{{< forge-example-link "main" "examples/configured_body/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/configured_body/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/configured_body/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/configured_body/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.configure/1.json)

#### copy {#body-copy}

Create an independent copy of the exact source body and retain the source in an active authoring context. The new shape can be moved or cut independently. This is not a linked occurrence. Use explicit model selection to keep only the returned copy. Source must be a current body root in its active owner.


```python
shape.copy(*, name=None)
```

**Usage**

Keep both independent bodies.

```python
from cbpf import Box

left = Box(60, 40, 10, name="Left")
right = left.copy(name="Right").move(x=100)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional authored copy name.  |

**Returns:** Shape. A new independent body shape.

**Complete examples**

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

{{< forge-example-link "main" "examples/body_copy/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.copy/1.json)

#### face {#body-face}

Return a neutral reference to the exact Shape snapshot, not a native face index or a bounds datum. Resolution requires one planar match in the owning component frame. Ambiguous and missing matches fail. Unlike a local TOP datum (body.top), this selector does not choose the highest of multiple parallel faces. Use as Sketch(plane=plate.face(Faces.TOP)) for exact native attachment. After an inward shell, INNER_* identifies the offset of the original source face, OUTER_* its surviving exterior, and RIM_* the opening rim. These require observed exact native lineage; missing or changed lineage fails rather than falling back to an arbitrary parallel face.


```python
shape.face(selector)
```

**Usage**

Select the top of a moved plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20)
face = plate.face(Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| selector | [Faces](../geometry/#geometry-faces) | — | Required | Cardinal outward normal or explicit shell-relative lineage.  |

**Returns:** Face. An unresolved native topology reference.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "main" "examples/face_through/model.py" >}}

**Native planar face selection**

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

{{< forge-example-link "main" "examples/face_selection/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.face/2.json)

#### name {#body-name}

Read the explicitly authored body name, or None when no name was provided. Native automatically assigned body identities remain backend-owned.


```python
shape.name
```

**Usage**

Read a body name.

```python
from cbpf import Box

plate = Box(60, 40, 10, name="BasePlate")
assert plate.name == "BasePlate"
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** str &#124; None. The authored name, or None.

**Complete examples**

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

{{< forge-example-link "main" "examples/body_copy/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.name/1.json)

#### rename {#body-rename}

Return a new immutable handle with a different name. Within authoring contexts the new handle replaces the source among final roots. Assign the result when using it in subsequent Python expressions.


```python
shape.rename(name)
```

**Usage**

Rename a body and use its new handle.

```python
from cbpf import Box

plate = Box(60, 40, 10)
plate = plate.rename("BasePlate")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Nonempty new body name.  |

**Returns:** Shape. A new named shape with unchanged geometry.

**Complete examples**

**Independent named copy**

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

{{< forge-example-link "main" "examples/body_copy/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.rename/1.json)

#### segments {#body-segments}

Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


```python
shape.segments
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;SegmentReference&#93;. Named read-only collection of authored references.

**Complete examples**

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

{{< forge-example-link "main" "examples/polygon/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.segments/1.json)

#### vertices {#body-vertices}

Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


```python
shape.vertices
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;VertexReference&#93;. Named read-only collection of authored references.

**Complete examples**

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

{{< forge-example-link "main" "examples/polygon/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.vertices/1.json)

#### with_appearance {#body-with-appearance}

Apply an opaque RGB hex color without modifying physical material or geometry. Apply after geometry; explicit appearance wins over the material default.


```python
shape.with_appearance(color)
```

**Usage**

Color a body red.

```python
from cbpf import Box

body = Box(20, 10, 5).with_appearance("#B80D0A")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque RGB hex color.  |

**Returns:** Shape. A new shape with unchanged geometry.

**Complete examples**

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

{{< forge-example-link "main" "examples/presentation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.with-appearance/1.json)

#### with_material {#body-with-material}

Define a design-owned material with fixed density and optional default color. Apply after geometry. Explicit body appearance overrides the material color.


```python
shape.with_material(name, *, density_g_cm3, color=None)
```

**Usage**

Assign PETG to a body.

```python
from cbpf import Box

body = Box(20, 10, 5).with_material("PETG prototype", density_g_cm3=1.27)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Design-owned material name.  |
| density_g_cm3 | float | — | Required | Density in g/cm³.  |
| color | str &#124; None | — | None | Optional opaque RGB hex color.  |

**Returns:** Shape. A new shape with unchanged geometry.

**Complete examples**

**Material and independent appearance**

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

{{< forge-example-link "main" "examples/presentation/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/examples/presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84391cd22e9489b1ddf4c300c80d51f959d2f031/step0107/api-examples/body.with-material/1.json)

