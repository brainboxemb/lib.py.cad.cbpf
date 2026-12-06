---
title: "Anchor"
---

### Anchor {#geometry-anchor}

**Type:** Enum

Select the minimum, midpoint or maximum independently on each XYZ axis.

| Member | Value |
| --- | --- |
| `Anchor.CENTER` | 'center' |
| `Anchor.LEFT` | 'left' |
| `Anchor.RIGHT` | 'right' |
| `Anchor.BOTTOM` | 'bottom' |
| `Anchor.BOTTOM_LEFT` | 'bottom_left' |
| `Anchor.BOTTOM_RIGHT` | 'bottom_right' |
| `Anchor.TOP` | 'top' |
| `Anchor.TOP_LEFT` | 'top_left' |
| `Anchor.TOP_RIGHT` | 'top_right' |
| `Anchor.FRONT` | 'front' |
| `Anchor.FRONT_LEFT` | 'front_left' |
| `Anchor.FRONT_RIGHT` | 'front_right' |
| `Anchor.FRONT_BOTTOM` | 'front_bottom' |
| `Anchor.FRONT_BOTTOM_LEFT` | 'front_bottom_left' |
| `Anchor.FRONT_BOTTOM_RIGHT` | 'front_bottom_right' |
| `Anchor.FRONT_TOP` | 'front_top' |
| `Anchor.FRONT_TOP_LEFT` | 'front_top_left' |
| `Anchor.FRONT_TOP_RIGHT` | 'front_top_right' |
| `Anchor.BACK` | 'back' |
| `Anchor.BACK_LEFT` | 'back_left' |
| `Anchor.BACK_RIGHT` | 'back_right' |
| `Anchor.BACK_BOTTOM` | 'back_bottom' |
| `Anchor.BACK_BOTTOM_LEFT` | 'back_bottom_left' |
| `Anchor.BACK_BOTTOM_RIGHT` | 'back_bottom_right' |
| `Anchor.BACK_TOP` | 'back_top' |
| `Anchor.BACK_TOP_LEFT` | 'back_top_left' |
| `Anchor.BACK_TOP_RIGHT` | 'back_top_right' |
| `Anchor.UP` | TOP |
| `Anchor.DOWN` | BOTTOM |

| Field | Type |
| --- | --- |
| `vector` | tuple&#91;int, int, int&#93; |

Select the minimum of all three axes.

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

