---
title: "AxisLine"
---

### AxisLine {#geometry-axisline}

**Type:** Value object

A fixed direction through a possibly parametric owner-local point.

```python
AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])
```

| Field | Type |
| --- | --- |
| `direction` | Axis &#124; Vector |
| `origin` | tuple&#91;Scalar, Scalar, Scalar&#93; |

Revolve around a shifted coplanar axis.

```python
from forge import Axis, AxisLine, Plane, Rectangle2D, Sketch

with Sketch("Turned", plane=Plane.XY, offset=5) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=AxisLine(Axis.X, origin=(0, 0, 5)))
```

