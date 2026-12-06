---
title: "Anchor"
---

### Anchor {#geometry-anchor}

**Type:** Enum

Select the minimum, midpoint or maximum of the oriented bounds on each axis. Primitive placement preserves this datum for literal and symbolic dimensions. Associative shape-to-shape references are a separate contract.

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

Cardinal constants are aliases for the corresponding Anchor values.

```python
from forge import Box, FRONT, LEFT

model = Box(60, 40, 10).fillet(1, edges=FRONT + LEFT)
```

