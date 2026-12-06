---
title: "Direction"
---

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

