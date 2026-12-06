---
title: "Depth"
---

### Depth {#geometry-depth}

**Type:** Enum

Select the extent of a native hole.

| Member | Value | Meaning |
| --- | --- | --- |
| `Depth.THROUGH_ALL` | through_all | Drill all material below the actual entry surface. |

Explicit through-all hole.

```python
from forge import Box, Depth, Hole, Vector
model = Box(60, 40, 10) - Hole(d=6, depth=Depth.THROUGH_ALL, direction=Vector(0, 0, -1)).at(0, 0, 5)
```

