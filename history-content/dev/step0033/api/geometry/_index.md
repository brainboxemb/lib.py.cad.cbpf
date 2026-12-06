---
title: "Geometry"
---

# Modeling API

Snapshot: **step0033**

Qualified source: `b2eeef9212e1d10c65292bf62f6611b2ae77b861`

Qualification: **passed**

## Geometry

### Anchor {#geometry-anchor}

**Type:** Enum

Select the minimum, midpoint or maximum of the oriented bounds on each axis.

| Member | Value | Meaning |
| --- | --- | --- |
| `Anchor.CENTER` | center | X midpoint, Y midpoint, Z midpoint. |
| `Anchor.LEFT` | left | X minimum, Y midpoint, Z midpoint. |
| `Anchor.RIGHT` | right | X maximum, Y midpoint, Z midpoint. |
| `Anchor.BOTTOM` | bottom | X midpoint, Y midpoint, Z minimum. |
| `Anchor.BOTTOM_LEFT` | bottom_left | X minimum, Y midpoint, Z minimum. |
| `Anchor.BOTTOM_RIGHT` | bottom_right | X maximum, Y midpoint, Z minimum. |
| `Anchor.TOP` | top | X midpoint, Y midpoint, Z maximum. |
| `Anchor.TOP_LEFT` | top_left | X minimum, Y midpoint, Z maximum. |
| `Anchor.TOP_RIGHT` | top_right | X maximum, Y midpoint, Z maximum. |
| `Anchor.FRONT` | front | X midpoint, Y minimum, Z midpoint. |
| `Anchor.FRONT_LEFT` | front_left | X minimum, Y minimum, Z midpoint. |
| `Anchor.FRONT_RIGHT` | front_right | X maximum, Y minimum, Z midpoint. |
| `Anchor.FRONT_BOTTOM` | front_bottom | X midpoint, Y minimum, Z minimum. |
| `Anchor.FRONT_BOTTOM_LEFT` | front_bottom_left | X minimum, Y minimum, Z minimum. |
| `Anchor.FRONT_BOTTOM_RIGHT` | front_bottom_right | X maximum, Y minimum, Z minimum. |
| `Anchor.FRONT_TOP` | front_top | X midpoint, Y minimum, Z maximum. |
| `Anchor.FRONT_TOP_LEFT` | front_top_left | X minimum, Y minimum, Z maximum. |
| `Anchor.FRONT_TOP_RIGHT` | front_top_right | X maximum, Y minimum, Z maximum. |
| `Anchor.BACK` | back | X midpoint, Y maximum, Z midpoint. |
| `Anchor.BACK_LEFT` | back_left | X minimum, Y maximum, Z midpoint. |
| `Anchor.BACK_RIGHT` | back_right | X maximum, Y maximum, Z midpoint. |
| `Anchor.BACK_BOTTOM` | back_bottom | X midpoint, Y maximum, Z minimum. |
| `Anchor.BACK_BOTTOM_LEFT` | back_bottom_left | X minimum, Y maximum, Z minimum. |
| `Anchor.BACK_BOTTOM_RIGHT` | back_bottom_right | X maximum, Y maximum, Z minimum. |
| `Anchor.BACK_TOP` | back_top | X midpoint, Y maximum, Z maximum. |
| `Anchor.BACK_TOP_LEFT` | back_top_left | X minimum, Y maximum, Z maximum. |
| `Anchor.BACK_TOP_RIGHT` | back_top_right | X maximum, Y maximum, Z maximum. |
| `Anchor.UP` | top | X midpoint, Y midpoint, Z maximum. Alias of Anchor.TOP. |
| `Anchor.DOWN` | bottom | X midpoint, Y midpoint, Z minimum. Alias of Anchor.BOTTOM. |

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

Select the positive Cartesian direction in the applicable frame.

| Member | Value | Meaning |
| --- | --- | --- |
| `Axis.X` | X | Positive X direction. |
| `Axis.Y` | Y | Positive Y direction. |
| `Axis.Z` | Z | Positive Z direction. |

```python
Axis.unit_vector() -> tuple[float, float, float]
```

Return the unit Cartesian direction.

Orient a cylinder along X.

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

### Direction {#geometry-direction}

**Type:** Enum

Direction of an extrusion relative to the authored sketch normal.

| Member | Value | Meaning |
| --- | --- | --- |
| `Direction.POSITIVE` | positive | Extend from the sketch along its positive normal. |
| `Direction.NEGATIVE` | negative | Extend from the sketch against its normal. |
| `Direction.BOTH` | both | Split the specified total thickness equally on both sides. |

Extrude a rectangle symmetrically to total thickness 40 mm.

```python
from forge import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

### Faces {#geometry-faces}

**Type:** Enum

Select an actual planar surface by its outward owner-local cardinal normal.

| Member | Value | Meaning |
| --- | --- | --- |
| `Faces.TOP` | top | Positive Z. |
| `Faces.BOTTOM` | bottom | Negative Z. |
| `Faces.LEFT` | left | Negative X. |
| `Faces.RIGHT` | right | Positive X. |
| `Faces.FRONT` | front | Negative Y. |
| `Faces.BACK` | back | Positive Y. |

Select the top face of a plate.

```python
from forge import Box, Faces

plate = Box(60, 40, 10)
face = plate.face(Faces.TOP)
```

### Plane {#geometry-plane}

**Type:** Enum

Select a right-handed standard sketch frame. Sketch coordinates are local to the plane.

| Member | Value | Meaning |
| --- | --- | --- |
| `Plane.XY` | XY | Local X = world +X; local Y = world +Y; normal = world +Z. |
| `Plane.XZ` | XZ | Local X = world +X; local Y = world -Z; normal = world +Y. |
| `Plane.YZ` | YZ | Local X = world +Y; local Y = world +Z; normal = world +X. |

Use a standard right-handed sketch plane.

```python
from forge import Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    pass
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

