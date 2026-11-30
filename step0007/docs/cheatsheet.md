# Modeling cheatsheet

Snapshot: **step0007**


## Primitives

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](modeling.md#primitives-box) | `Box(length, width, height)` | Create a centered rectangular solid. |
| [Cylinder](modeling.md#primitives-cylinder) | `Cylinder(*, d, h, axis=Axis.Z)` | Create a centered cylindrical solid. |
| [Sphere](modeling.md#primitives-sphere) | `Sphere(radius)` | Create a centered spherical solid. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [move](modeling.md#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |

## Boolean operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [Cut](modeling.md#booleans-cut) | `a - b` | Subtract the right shape from the left shape. |
| [Intersect](modeling.md#booleans-intersect) | `a & b` | Keep only the geometry shared by both shapes. |
| [Union](modeling.md#booleans-union) | `a + b / a \| b` | Combine shapes into a single geometry. |

## Geometry

| Type | Usage |
| --- | --- |
| [Axis](modeling.md#geometry-axis) | `Axis.X` |
| [Vector](modeling.md#geometry-vector) | `Vector(x: float, y: float, z: float)` |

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

**move**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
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
