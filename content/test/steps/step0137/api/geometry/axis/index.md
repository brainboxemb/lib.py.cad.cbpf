---
title: "Axis"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Axis {#geometry-axis}

**Type:** Enum

Select one of the positive Cartesian directions in the coordinate system of the operation. Axis.X, Axis.Y and Axis.Z are unit directions.

Use a leading minus sign, such as -Axis.Z, to obtain a Vector pointing in the opposite direction. This is valid for operations accepting Vector. Operations accepting only Axis require one of the three positive directions.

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
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

Compose blind holes drilling from opposite sides of a plate.

```python
from cbpf import Axis, Box, Hole

seat = (
    Hole(d=8, depth=2, direction=-Axis.Z).at(0, 0, 5)
    + Hole(d=5, depth=2, direction=Axis.Z).at(0, 0, -5)
)
model = Box(60, 40, 10) + seat
```

