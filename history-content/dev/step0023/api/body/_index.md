---
title: "Body operations"
---


# Modeling API

Snapshot: **step0023**

Qualified source: `68b55f9ba16716a189781e78fd7bb295bd71b9c6`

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
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/api-examples/body.copy/1.json)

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
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/api-examples/body.name/1.json)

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
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/examples/body_copy/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d26cfe3cc8452be4c9fe0ddec3fd6ebca98f07b0/step0023/api-examples/body.rename/1.json)

