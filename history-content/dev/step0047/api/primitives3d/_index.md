---
title: "Primitives 3D"
---


# Modeling API

Snapshot: **step0047**

Qualified source: `69eaa86a1e82764871248218199dc3b6e5f72883`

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.box/3.json)

### Cone {#primitives3d-cone}

A native cone or frustum. Equal base and top diameters are allowed; either may be wider. The anchor selects the oriented Cartesian bounds, not the axial midpoint. The base diameter and height must be positive. Parameter edits that change an apex into a planar face are not yet qualified. Literal and symbolic dimensions retain the anchor during parameter edits. Relative datum attachment is not yet qualified for this primitive. Supply exactly one of d and r for the base; supply at most one of top_d and top_r for the top. Either top measure may be mixed with either base measure. Omission of both top measures gives an apex. Explicit zero is valid, including top_r=0. Radius-to-diameter conversion retains symbolic dependencies.


```python
Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a cone.

```python
from forge import Cone

model = Cone(d=40, h=30, top_d=20)
```

Specify base diameter and top radius.

```python
from forge import Cone

model = Cone(d=40, top_r=10, h=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive base diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive base radius; alternative to d.  |
| h | Scalar | mm | Required | Positive axial height.  |
| top_d | Scalar &#124; None | mm | None | Nonnegative top diameter; alternative to top_r; omitted top defaults to zero.  |
| top_r | Scalar &#124; None | mm | None | Nonnegative top radius; alternative to top_d.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; str | — | Axis.Z | Direction from base to top.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

**Complete examples**

**Cone**

```python
from forge import Cone

Cone(d=40, h=30, top_d=20)
```

**Mixed diameter and radius frustum**

```python
from forge import Cone

Cone(d=40, top_r=10, h=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/cone/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/cone/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/cone/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cone/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cone/2.json)

### Cylinder {#primitives3d-cylinder}

Create a cylinder centered on its local XYZ origin. The height is along its axis, not necessarily Z. Supply exactly one of d (diameter) or r (radius); both are equivalent size specifications. Axis.X, Axis.Y and Axis.Z select principal directions; Vector(x, y, z) selects an arbitrary direction.

A Vector contains Cartesian components, not angles. Its magnitude does not affect the cylinder height; a zero vector is not a valid axis. Uppercase string tokens X, Y and Z retain production Forge compatibility. Anchor selects the oriented XYZ bounds datum. Angle constructors are deferred. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


```python
Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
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
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |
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

**Cylinder by radius**

```python
from forge import Cylinder

Cylinder(r=5, h=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/8.json)
- [Example 9 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.cylinder/9.json)

### Sphere {#primitives3d-sphere}

Create a sphere centered on the local XYZ origin with a finite positive radius in millimeters. Supply exactly one of legacy radius (positional or keyword), r or d. Sphere(10), Sphere(radius=10), Sphere(r=10) and Sphere(d=20) are equivalent. No change to positional semantics. Anchor selects a bounds datum, which may be outside the curved surface. The sphere has no orientation axis. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


```python
Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a sphere with radius 10 mm.

```python
from forge import Sphere

model = Sphere(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | mm | None | Legacy positional or keyword radius, finite and positive.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to radius and d.  |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to radius and r.  |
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

**Sphere by diameter**

```python
from forge import Sphere

Sphere(d=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.sphere/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.sphere/4.json)

### Torus {#primitives3d-torus}

A native ring torus around Z. Both dimensions are radii, with 0 &lt; minor &lt; major. Use rotate to change orientation. The anchor selects the Cartesian bounds. Literal and symbolic dimensions retain the anchor during parameter edits. Relative datum attachment is not yet qualified for this primitive.


```python
Torus(*, major, minor, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a torus.

```python
from forge import Torus

model = Torus(major=30, minor=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| major | Scalar | mm | Required | Radius from axis to tube center.  |
| minor | Scalar | mm | Required | Positive tube radius smaller than major.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

**Complete examples**

**Torus**

```python
from forge import Torus

Torus(major=30, minor=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/torus/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/torus/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/examples/torus/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0047/api-examples/primitives3d.torus/1.json)

