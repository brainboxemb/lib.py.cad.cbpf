---
title: "Cheatsheet"
---

# Modeling cheatsheet

Snapshot: **step0010**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**


## Primitives

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](../api/#primitives-box) | `Box(length, width, height, *, anchor=Anchor.CENTER)` | Create a rectangular solid with a selectable local origin. |
| [Cylinder](../api/#primitives-cylinder) | `Cylinder(*, d, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create an oriented cylindrical solid with a selectable origin. |
| [Sphere](../api/#primitives-sphere) | `Sphere(radius, *, anchor=Anchor.CENTER)` | Create a spherical solid with a selectable origin. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](../api/#transformations-align) | `shape.align(target, child)` | Make two parallel datum planes coincide. |
| [at](../api/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [attach](../api/#transformations-attach) | `shape.attach(target, child)` | Mate two object-owned reference frames. |
| [move](../api/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [on](../api/#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the local bottom on a target datum. |

## Boolean operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [Cut](../api/#booleans-cut) | `a - b` | Subtract the right shape from the left shape. |
| [Intersect](../api/#booleans-intersect) | `a & b` | Keep only the geometry shared by both shapes. |
| [Union](../api/#booleans-union) | `a + b / a \| b` | Combine shapes into a single geometry. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](../api/#geometry-anchor) | `Anchor.CENTER` |
| [Axis](../api/#geometry-axis) | `Axis.X` |
| [Reference](../api/#geometry-reference) | `Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'])` |
| [Vector](../api/#geometry-vector) | `Vector(x: float, y: float, z: float)` |

## Examples

**Box**

```python
from forge import Box

model = Box(60, 40, 10)
```

**Cylinder**

```python
from forge import Cylinder

model = Cylinder(d=10, h=20)
```

**Sphere**

```python
from forge import Sphere

model = Sphere(10)
```

**align**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

**at**

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

**attach**

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

**move**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

**on**

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

**Cut**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

**Intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**Union**

```python
from forge import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

