---
title: "API Reference"
---

## Categories

- [Shape](shape/)
- [Primitives](primitives/)
- [Transformations](transformations/)
- [Boolean operations](booleans/)
- [Geometry](geometry/)

# Modeling API

Snapshot: **step0010**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Primitives

### Box {#primitives-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The default origin is the center; Anchor selects min/mid/max on each axis. Dimensions must be finite and strictly positive.


```python
Box(length, width, height, *, anchor=Anchor.CENTER)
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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.box/2.json)

### Cylinder {#primitives-cylinder}

Create a cylinder centered on its local XYZ origin. The height is along its axis, not necessarily Z. Axis.X, Axis.Y and Axis.Z select principal directions; Vector(x, y, z) selects an arbitrary direction.

A Vector contains Cartesian components, not angles. Its magnitude does not affect the cylinder height; a zero vector is not a valid axis. Uppercase string tokens X, Y and Z retain production Forge compatibility. Anchor selects the oriented XYZ bounds datum. Angle constructors are deferred.


```python
Cylinder(*, d, h, axis=Axis.Z, anchor=Anchor.CENTER)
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
| axis | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum after applying the axis direction.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.cylinder/8.json)

### Sphere {#primitives-sphere}

Create a sphere centered on the local XYZ origin with a finite positive radius in millimeters. Anchor selects a bounds datum, which may be outside the curved surface. The sphere has no orientation axis.


```python
Sphere(radius, *, anchor=Anchor.CENTER)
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
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/primitives.sphere/3.json)

## Transformations

### align {#transformations-align}

Translate only along the target normal. Retain the child's orientation and tangential coordinates. Parallel and antiparallel normals are supported; nonparallel normals and noncardinal references are rejected. The target need not be realized as a body.


```python
shape.align(target, child)
```

**Usage**

Make two parallel datum planes coincide.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference on the target primitive.  |
| child | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference on this exact child shape.  |

**Returns:** Shape. A newly positioned child, without an implicit Boolean.

**Complete examples**

**align top**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/align_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/align_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/align_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_align_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.align/1.json)

### at {#transformations-at}

Place the local origin at the requested XYZ position. For a primitive an explicit anchor selects another bounds datum without changing the local origin. A Boolean result inherits the authored left operand's origin, regardless of the native target body. Composite at emits a body move from that origin; explicit composite anchors are deferred. Unspecified coordinates are zero. Shape-to-shape alignment is deferred.


```python
shape.at(x=0, y=0, z=0, *, anchor=None)
```

**Usage**

Put the bottom origin at Z=20, ignoring the previous move.

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

Place the inherited origin of a joined body at Z=20.

```python
from forge import Anchor, Box

a = Box(60, 40, 10, anchor=Anchor.BOTTOM)
b = Box(20, 20, 10).at(z=15)
model = (a + b).at(z=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | Absolute X coordinate.  |
| y | float | mm | 0 | Absolute Y coordinate.  |
| z | float | mm | 0 | Absolute Z coordinate.  |
| anchor | [Anchor](geometry/#geometry-anchor) &#124; str &#124; None | — | None | Primitive datum; None uses the inherited local origin.  |

**Returns:** Shape. A positioned shape preserving its local datum.

**Complete examples**

**Absolute box**

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

**Explicit sphere datum**

```python
from forge import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

**Absolute placement of a right-nested union**

```python
from forge import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/absolute_composite/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/absolute_composite/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/absolute_composite/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_absolute_composite/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.at/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.at/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.at/3.json)

### attach {#transformations-attach}

A primitive supplies named local references: origin, center, top, bottom, left, right, front and back. They follow the object's authored orientation and position. Unlike Anchor.BOTTOM, cylinder.bottom remains the original cylinder end when its axis changes.

Attach returns the child with its selected point coincident with the target point, outward normals opposed and X tangents aligned. The inputs are unchanged. Use Boolean operators separately to join or cut. A cutter can use its center to straddle the target surface.

Current proof covers primitives and Cartesian box rotations. References retain immutable owner snapshots in IR. SolidCraft resolves the placement and axis at command generation; persistent native reference constraints, composite references, custom handles and offsets are not established.


```python
shape.attach(target, child)
```

**Usage**

Automatically orient a cylinder against a box side.

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Use an attached cylinder as a cutter.

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](geometry/#geometry-reference) | — | Required | Named reference on the target primitive.  |
| child | [Reference](geometry/#geometry-reference) | — | Required | Named reference on this exact child shape.  |

**Returns:** Shape. A new oriented and positioned child; no implicit Boolean operation.

**Complete examples**

**Side attachment**

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

**Top attachment of an oriented cylinder**

```python
from forge import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

**Attached cutter**

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/attach_side/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/attach_side/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/attach_side/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_attach_side/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.attach/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.attach/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.attach/3.json)

### move {#transformations-move}

Translate any primitive or composite shape in millimeters. Each offset defaults to zero. The original shape is unchanged.

A primitive move changes initial placement. A nonzero move of a composite preserves an ordered body translation in IR and creates a SolidCraft Move feature after the source operations. Repeated body moves remain separate. A zero move is a no-op. No earlier geometry is rewritten.


```python
shape.move(x=0, y=0, z=0)
```

**Usage**

Move a box 6.5 mm upwards along Z.

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

Move in all three axes, including a negative Y offset.

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

Translate a joined body after the Boolean operation.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 10).move(z=10)
model = (a + b).move(x=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | Relative X displacement. Finite. |
| y | float | mm | 0 | Relative Y displacement. Finite. |
| z | float | mm | 0 | Relative Z displacement. Finite. |

**Returns:** Shape. A translated shape preserving the original geometry intent.

**Complete examples**

**Move a box**

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

**Move the result of a nested union**

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

**Move, cut, then move again**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

**Move a composite Boolean tool**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/moved_join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/moved_join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/moved_join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_moved_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.move/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.move/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.move/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.move/4.json)

### on {#transformations-on}

Mate the child's local bottom to the target cardinal datum. Apply x and y along the target's local tangent axes. The child rotates as with attach; no implicit Boolean. Origin and center targets and composite references are unsupported.


```python
shape.on(target, *, x=0, y=0)
```

**Usage**

Place the local bottom on a target datum.

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](geometry/#geometry-reference) | — | Required | Cardinal reference on the target primitive.  |
| x | float | mm | 0 | Local X offset.  |
| y | float | mm | 0 | Local Y offset.  |

**Returns:** Shape. A newly positioned child, without an implicit Boolean.

**Complete examples**

**on top**

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

**on side**

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

**on center**

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/on_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/on_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/on_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_on_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.on/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/transformations.on/3.json)

## Boolean operations

### Cut {#booleans-cut}

Subtract the right shape from the left shape. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.


```python
a - b
```

**Usage**

Cut a rectangular through-hole.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

Cut a previously joined shape.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

**Complete examples**

**cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

**moved cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

**nested cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

**unchanged cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

**round through hole**

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.cut/5.json)

### Intersect {#booleans-intersect}

Keep only the geometry shared by both shapes. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.


```python
a & b
```

**Usage**

Keep the overlap of two boxes.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

Intersect with a composite tool.

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

**Complete examples**

**intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**composite intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

**containing intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

**curved intersect**

```python
from forge import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.intersect/4.json)

### Union {#booleans-union}

Use + or &#124; between two Shapes to form a Boolean union. Both operators have the same meaning. The result is a new composite Shape; neither original operand is changed.

Chain multiple unions to build one part. Parentheses specify the composition order. The result can be moved like a primitive.

Composite operands retain their Boolean relationships in the native plan. For a + b + c, create a, then join b, then c. For a + (b + c), create b, join c, then join a. The completed right union is the native target in the latter case; the IR retains the authored operand order.

Current implementation limitation: the S8 Forge SolidCraft backend supports connected unions with one surviving native body. Review of empty and multi-body results is tracked in design issue #44. This is not a group of independent objects or an assembly.


```python
a + b
a | b
```

**Usage**

Combine two overlapping boxes.

```python
from forge import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Stack two boxes using a relative placement.

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower + upper
```

Chain three shapes.

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new joined shape preserving operand order and nesting.

**Complete examples**

**Stack two boxes**

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Overlapping boxes**

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

**Chain three boxes**

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

**Right-nested union followed by a native body move**

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

**round boss**

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b1aee7808796fbf602da3729ca31174027cfc582/step0010/api-examples/booleans.union/5.json)

## Geometry

### Anchor {#geometry-anchor}

**Type:** Enum

Select the minimum, midpoint or maximum independently on each XYZ axis.

| Member | Value |
| --- | --- |
| `Anchor.CENTER` | 'center' |
| `Anchor.LEFT` | 'left' |
| `Anchor.RIGHT` | 'right' |
| `Anchor.BOTTOM` | 'bottom' |
| `Anchor.BOTTOM_LEFT` | 'bottom_left' |
| `Anchor.BOTTOM_RIGHT` | 'bottom_right' |
| `Anchor.TOP` | 'top' |
| `Anchor.TOP_LEFT` | 'top_left' |
| `Anchor.TOP_RIGHT` | 'top_right' |
| `Anchor.FRONT` | 'front' |
| `Anchor.FRONT_LEFT` | 'front_left' |
| `Anchor.FRONT_RIGHT` | 'front_right' |
| `Anchor.FRONT_BOTTOM` | 'front_bottom' |
| `Anchor.FRONT_BOTTOM_LEFT` | 'front_bottom_left' |
| `Anchor.FRONT_BOTTOM_RIGHT` | 'front_bottom_right' |
| `Anchor.FRONT_TOP` | 'front_top' |
| `Anchor.FRONT_TOP_LEFT` | 'front_top_left' |
| `Anchor.FRONT_TOP_RIGHT` | 'front_top_right' |
| `Anchor.BACK` | 'back' |
| `Anchor.BACK_LEFT` | 'back_left' |
| `Anchor.BACK_RIGHT` | 'back_right' |
| `Anchor.BACK_BOTTOM` | 'back_bottom' |
| `Anchor.BACK_BOTTOM_LEFT` | 'back_bottom_left' |
| `Anchor.BACK_BOTTOM_RIGHT` | 'back_bottom_right' |
| `Anchor.BACK_TOP` | 'back_top' |
| `Anchor.BACK_TOP_LEFT` | 'back_top_left' |
| `Anchor.BACK_TOP_RIGHT` | 'back_top_right' |
| `Anchor.UP` | TOP |
| `Anchor.DOWN` | BOTTOM |

| Field | Type |
| --- | --- |
| `vector` | tuple&#91;int, int, int&#93; |

Select the minimum of all three axes.

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

### Axis {#geometry-axis}

**Type:** Enum

Select the positive X, Y or Z direction in the applicable frame.

| Member | Value |
| --- | --- |
| `Axis.X` | 'X' |
| `Axis.Y` | 'Y' |
| `Axis.Z` | 'Z' |

```python
Axis.unit_vector() -> tuple[float, float, float]
```

Return the unit Cartesian direction.

Orient a cylinder along X.

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

### Reference {#geometry-reference}

**Type:** Value object

An object-owned named datum; its frame follows the owner snapshot.

```python
Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'])
```

| Field | Type |
| --- | --- |
| `owner` | ShapeIR |
| `name` | Literal&#91;'origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'&#93; |

```python
Reference.frame() -> Frame
```

Resolve the point and outward-facing frame from the owner.

```python
Reference.to_dict() -> dict[str, object]
```

Serialize the semantic reference and its immutable owner.

Use object-owned named references without manually constructing them.

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

### Vector {#geometry-vector}

**Type:** Value object

A finite Cartesian vector retaining its original magnitude.

Components are not angles. A zero vector is valid, but not a direction.

```python
Vector(x: float, y: float, z: float)
```

| Field | Type |
| --- | --- |
| `x` | float |
| `y` | float |
| `z` | float |

```python
Vector.unit_vector() -> tuple[float, float, float]
```

Return the unit direction without changing this vector.

Orient a cylinder diagonally.

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

