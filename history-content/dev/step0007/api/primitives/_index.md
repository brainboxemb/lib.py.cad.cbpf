---
title: "Primitives"
---


# Modeling API

Snapshot: **step0007**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Primitives

### Box {#primitives-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The origin is at the center in all three axes. Dimensions must be finite and strictly positive.


```python
Box(length, width, height)
```

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from forge import Box

model = Box(60, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | float | mm | Required | Dimension along X. Finite and positive. |
| width | float | mm | Required | Dimension along Y. Finite and positive. |
| height | float | mm | Required | Dimension along Z. Finite and positive. |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

**Complete examples**

**Simple box**

```python
from forge import Box

model = Box(60, 40, 10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.box/1.json)

### Cylinder {#primitives-cylinder}

Create a cylinder centered on its local XYZ origin. The height is along its axis, not necessarily Z. Axis.X, Axis.Y and Axis.Z select principal directions; Vector(x, y, z) selects an arbitrary direction.

A Vector contains Cartesian components, not angles. Its magnitude does not affect the cylinder height; a zero vector is not a valid axis. Uppercase string tokens X, Y and Z retain production Forge compatibility. Explicit anchors and angle constructors are deferred.


```python
Cylinder(*, d, h, axis=Axis.Z)
```

**Usage**

Create a 10 mm diameter, 20 mm high cylinder along Z.

```python
from forge import Cylinder

model = Cylinder(d=10, h=20)
```

Create a diagonal cylinder in the XY plane.

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | float | mm | Required | Diameter, finite and positive.  |
| h | float | mm | Required | Height along the axis, finite and positive.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |

**Returns:** Shape. A new solid shape without backend execution.

**Complete examples**

**Cylinder Z**

```python
from forge import Cylinder

model = Cylinder(d=10, h=20)
```

**Cylinder X**

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

**Cylinder Y**

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

**Diagonal cylinder**

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

**Scaled vector**

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

**Arbitrary direction**

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

**Negative direction**

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.cylinder/7.json)

### Sphere {#primitives-sphere}

Create a sphere centered on the local XYZ origin with a finite positive radius in millimeters. The sphere has no orientation axis.


```python
Sphere(radius)
```

**Usage**

Create a sphere with radius 10 mm.

```python
from forge import Sphere

model = Sphere(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | float | mm | Required | Radius, finite and positive.  |

**Returns:** Shape. A new solid shape without backend execution.

**Complete examples**

**Sphere**

```python
from forge import Sphere

model = Sphere(10)
```

**Moved sphere**

```python
from forge import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/745f447e1d584d769f4b4248d7343f6810d9d81e/step0007/api-examples/primitives.sphere/2.json)

