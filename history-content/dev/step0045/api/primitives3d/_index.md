---
title: "Primitives 3D"
---


# Modeling API

Snapshot: **step0045**

Qualified source: `24400e45779f6b80c97305fc0114663a315a0bc2`

Qualification: **passed**

## Primitives 3D

### Box {#primitives3d-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The default origin is the center; Anchor selects min/mid/max on each axis. Dimensions must be finite and strictly positive. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


```python
Box(length, width, height, *, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from forge import Box

model = Box(60, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Dimension along X. Finite and positive. |
| width | Scalar | mm | Required | Dimension along Y. Finite and positive. |
| height | Scalar | mm | Required | Dimension along Z. Finite and positive. |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

**Complete examples**

**Simple box**

```python
from forge import Box

model = Box(60, 40, 10)
```

**Box with corner origin**

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

**Parametric bottom anchor (consumer regression)**

```python
from forge import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.box/3.json)

### Cylinder {#primitives3d-cylinder}

Create a cylinder centered on its local XYZ origin. The height is along its axis, not necessarily Z. Axis.X, Axis.Y and Axis.Z select principal directions; Vector(x, y, z) selects an arbitrary direction.

A Vector contains Cartesian components, not angles. Its magnitude does not affect the cylinder height; a zero vector is not a valid axis. Uppercase string tokens X, Y and Z retain production Forge compatibility. Anchor selects the oriented XYZ bounds datum. Angle constructors are deferred. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


```python
Cylinder(*, d, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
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
| d | Scalar | mm | Required | Diameter, finite and positive.  |
| h | Scalar | mm | Required | Height along the axis, finite and positive.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum after applying the axis direction.  |
| name | str &#124; None | — | None | Optional authored body name.  |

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

**Horizontal cylinder resting on Z zero**

```python
from forge import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.cylinder/8.json)

### Sphere {#primitives3d-sphere}

Create a sphere centered on the local XYZ origin with a finite positive radius in millimeters. Anchor selects a bounds datum, which may be outside the curved surface. The sphere has no orientation axis. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


```python
Sphere(radius, *, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a sphere with radius 10 mm.

```python
from forge import Sphere

model = Sphere(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar | mm | Required | Radius, finite and positive.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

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

**Absolute sphere with explicit anchor**

```python
from forge import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0045/api-examples/primitives3d.sphere/3.json)

