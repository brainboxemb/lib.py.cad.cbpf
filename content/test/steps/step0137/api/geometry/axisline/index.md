---
title: "AxisLine"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### AxisLine {#geometry-axisline}

**Type:** Value object

Define an infinite straight line by a point and a direction in the owning coordinate system. Use Axis or a fixed nonzero Vector for the direction. The origin is a tuple of three coordinates in millimeters and may contain parameter expressions.

For example, AxisLine(Axis.X, origin=(0, 0, 5)) runs parallel to X through the point (0, 0, 5). It is not limited to the length of a body or sketch.

```python
AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])
```

| Field | Type |
| --- | --- |
| `direction` | Axis &#124; Vector |
| `origin` | tuple&#91;Scalar, Scalar, Scalar&#93; |

Revolve around a shifted coplanar axis.

```python
from cbpf import Axis, AxisLine, Plane, Rectangle2D, Sketch

with Sketch("Turned", plane=Plane.XY, offset=5) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=AxisLine(Axis.X, origin=(0, 0, 5)))
```

