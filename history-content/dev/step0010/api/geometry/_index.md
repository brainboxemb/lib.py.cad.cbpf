---
title: "Geometry"
---

# Modeling API

Snapshot: **step0010**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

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

