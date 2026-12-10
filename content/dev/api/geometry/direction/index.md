---
title: "Direction"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Direction {#geometry-direction}

**Type:** Enum

Choose the direction of an extrusion relative to the normal of its sketch plane. POSITIVE follows that normal; NEGATIVE extends in the opposite direction. BOTH divides the specified total thickness equally between the two sides.

For example, a 40 mm extrusion with Direction.BOTH extends 20 mm on each side of the sketch.

| Member | Value | Meaning |
| --- | --- | --- |
| `Direction.POSITIVE` | positive | Extend from the sketch along its positive normal. |
| `Direction.NEGATIVE` | negative | Extend from the sketch against its normal. |
| `Direction.BOTH` | both | Split the specified total thickness equally on both sides. |

Extrude a rectangle symmetrically to total thickness 40 mm.

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

