---
title: "Body operations"
---


# Modeling API

Snapshot: **step0040**

Qualified source: `8d66d9e1336317ccb9719e2621427444a665362f`

Qualification: **passed**

## Body operations

### copy {#body-copy}

Create an independent copy of the exact source body and retain the source in an active authoring context. The new shape can be moved or cut independently. This is not a linked occurrence. Use explicit model selection to keep only the returned copy. Source must be a current body root in its active owner.


```python
shape.copy(*, name=None)
```

**Usage**

Keep both independent bodies.

```python
from forge import Box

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
from forge import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/api-examples/body.copy/1.json)

### face {#body-face}

Return a neutral reference to the exact Shape snapshot, not a native face index or a bounds datum. Resolution requires one planar match in the owning component frame. Ambiguous and missing matches fail. Use as Sketch(plane=plate.face(Faces.TOP)) for exact native attachment.


```python
shape.face(selector)
```

**Usage**

Select the top of a moved plate.

```python
from forge import Box, Faces

plate = Box(60, 40, 10).move(x=20)
face = plate.face(Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| selector | [Faces](../geometry/#geometry-faces) | — | Required | Cardinal outward normal.  |

**Returns:** Face. An unresolved native topology reference.

**Complete examples**

**Face-attached through cut**

```python
from forge import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Native planar face selection**

```python
from forge import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/api-examples/body.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/api-examples/body.face/2.json)

### name {#body-name}

Read the explicitly authored body name, or None when no name was provided. Native automatically assigned body identities remain backend-owned.


```python
shape.name
```

**Usage**

Read a body name.

```python
from forge import Box

plate = Box(60, 40, 10, name="BasePlate")
assert plate.name == "BasePlate"
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** str &#124; None. The authored name, or None.

**Complete examples**

**Independent named copy**

```python
from forge import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/api-examples/body.name/1.json)

### rename {#body-rename}

Return a new immutable handle with a different name. Within authoring contexts the new handle replaces the source among final roots. Assign the result when using it in subsequent Python expressions.


```python
shape.rename(name)
```

**Usage**

Rename a body and use its new handle.

```python
from forge import Box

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
from forge import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/body_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/examples/stub_body_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/849f9d1c27f61ba7e70b0d4479620931a4b3d7da/step0040/api-examples/body.rename/1.json)

