---
title: "Cheatsheet"
---

# Modeling cheatsheet

Snapshot: **step0017**

Qualified source: `0cd58b2aa993829e6e5e1d47d47b01cd6b1e6b08`

Qualification: **passed**


## Primitives 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [Circle2D](../api/#primitives2d-circle) | `Circle2D(*, d)` | Create a centered circle independently or in the active sketch. |
| [Rectangle2D](../api/#primitives2d-rectangle) | `Rectangle2D(length, width)` | Create a centered rectangle independently or in the active sketch. |

## Primitives 3D

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](../api/#primitives3d-box) | `Box(length, width, height, *, anchor=Anchor.CENTER)` | Create a rectangular solid with a selectable local origin. |
| [Cylinder](../api/#primitives3d-cylinder) | `Cylinder(*, d, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create an oriented cylindrical solid with a selectable origin. |
| [Sphere](../api/#primitives3d-sphere) | `Sphere(radius, *, anchor=Anchor.CENTER)` | Create a spherical solid with a selectable origin. |

## Sketch

| Operation | Syntax | Description |
| --- | --- | --- |
| [Sketch](../api/#sketch-sketch) | `Sketch(name='Sketch', plane=Plane.XY)` | Collect ordered 2D geometry on a named plane. |

## Components

| Operation | Syntax | Description |
| --- | --- | --- |
| [Component](../api/#components-component) | `Component(name)` | Author independent solids in a named component. |
| [copy](../api/#components-copy) | `component.copy()` | Create a linked occurrence of the same definition. |
| [copy](../api/#components-copy-occurrence) | `occurrence.copy()` | Create a linked occurrence of the same definition. |
| [component](../api/#components-decorator) | `component(cls)` | Declare a class as a component factory. |

## Features

| Operation | Syntax | Description |
| --- | --- | --- |
| [extrude](../api/#features-extrude) | `profile.extrude(distance, *, dir=None)` | Extrude an authored planar source into a solid. |
| [extrude](../api/#features-extrude-sketch) | `sketch.extrude(distance, *, dir=None)` | Extrude an authored planar source into a solid. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](../api/#transformations-align) | `shape.align(target, child)` | Make two parallel datum planes coincide. |
| [at](../api/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [attach](../api/#transformations-attach) | `shape.attach(target, child)` | Mate two object-owned reference frames. |
| [move (3D)](../api/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [move (2D)](../api/#primitives2d-move) | `entity.move(x=0, y=0)` | Move a planar value or an entity inside its owning sketch. |
| [on](../api/#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the local bottom on a target datum. |

## Booleans

| Operation | Syntax | Description |
| --- | --- | --- |
| [Cut](../api/#booleans-cut) | `a - b` | Subtract the right shape from the left shape. |
| [Cut 2D](../api/#booleans-cut2d) | `a - b` | Remove the right planar material from the left. |
| [Intersect](../api/#booleans-intersect) | `a & b` | Keep only the geometry shared by both shapes. |
| [Intersect 2D](../api/#booleans-intersect2d) | `a & b` | Retain the planar material shared by both operands. |
| [Union](../api/#booleans-union) | `a + b / a \| b` | Combine shapes into a single geometry. |
| [Union 2D](../api/#booleans-union2d) | `a + b / a \| b` | Combine both planar material areas. A contained circle does not create a hole. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](../api/#geometry-anchor) | `Anchor.CENTER` |
| [Axis](../api/#geometry-axis) | `Axis.X` |
| [Direction](../api/#geometry-direction) | `Direction.POSITIVE` |
| [Plane](../api/#geometry-plane) | `Plane.XY` |
| [Reference](../api/#geometry-reference) | `Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'])` |
| [Vector](../api/#geometry-vector) | `Vector(x: float, y: float, z: float)` |

## Examples

**Circle2D**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Rectangle2D**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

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

**Sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Component**

```python
from forge import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)
```

**copy**

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**copy**

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**component**

```python
from forge import Box, component

@component
class Bracket:
    def build(self):
        return Box(60, 40, 10)

Bracket()
```

**extrude**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**extrude**

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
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

**move (3D)**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

**move (2D)**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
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

**Cut 2D**

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

**Intersect**

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**Intersect 2D**

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

**Union**

```python
from forge import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

**Union 2D**

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

