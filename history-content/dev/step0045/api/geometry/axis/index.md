---
title: "Axis"
---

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

