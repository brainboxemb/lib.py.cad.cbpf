---
title: "Axis"
---

### Axis {#geometry-axis}

**Type:** Enum

Select a positive Cartesian direction in the applicable frame. Unary minus returns the opposite unit Vector for operations accepting Vector. Operations requiring Axis alone retain their existing contract.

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

