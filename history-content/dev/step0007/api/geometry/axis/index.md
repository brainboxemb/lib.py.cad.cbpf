---
title: "Axis"
---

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

