---
title: "Plane"
---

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

