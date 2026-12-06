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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.box/1.json)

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
| axis | [Axis](geometry/#geometry-axis) &#124; [Vector](geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.cylinder/7.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/primitives.sphere/2.json)

## Transformations

### move {#transformations-move}

Translate any primitive or composite shape in millimeters. Each offset defaults to zero. Repeated moves add their offsets.

The original shape is unchanged. Moving a composite moves all its geometry together. This operation describes placement, not a separate native move feature.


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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/move/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/move/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/move/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_move/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/transformations.move/1.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.cut/5.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.intersect/4.json)

### Union {#booleans-union}

Use + or &#124; between two Shapes to form a Boolean union. Both operators have the same meaning. The result is a new composite Shape; neither original operand is changed.

Chain multiple unions to build one part. Parentheses specify the composition order. The result can be moved like a primitive.

Composite operands retain their Boolean relationships in the native plan. For a + b + c, create a, then join b, then c. For a + (b + c), create b, join c, then join a. The completed right union is the native target in the latter case; the IR retains the authored operand order.

Current implementation limitation: the S7 Forge SolidCraft backend supports connected unions with one surviving native body. Review of empty and multi-body results is tracked in design issue #44. This is not a group of independent objects or an assembly.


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

**Right-nested union with placement**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0007/api-examples/booleans.union/5.json)

## Geometry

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

Select the positive X direction for a cylinder.

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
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

Select a diagonal direction; magnitude does not set the cylinder height.

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

