---
title: "ScalePivot"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### ScalePivot {#geometry-scalepivot}

**Type:** Value object

Select the point that remains fixed during a scale operation on the current body. Use ScalePivot.center() for the midpoint of the current bounding box. This is not a mass centroid. Use ScalePivot.vertex(anchor) for an original Box material corner. Choose a full three-axis Anchor, such as Anchor.BACK_TOP_RIGHT. After rotation, this point follows the original corner rather than a corner of the current bounding box. Center selection supports Box, Sphere, Cylinder and ring Torus with ordered move, rotate and scale operations. Vertex selection supports Box only. A ScalePivot belongs to the receiving scale operation and cannot select another body.

```python
ScalePivot(kind: Literal['center', 'vertex'], anchor: Anchor | None)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'center', 'vertex'&#93; |
| `anchor` | Anchor &#124; None |

```python
ScalePivot.center(cls) -> ScalePivot
```

Select the midpoint of the receiver's current bounds.

```python
ScalePivot.vertex(cls, anchor: Anchor) -> ScalePivot
```

Select a material corner of the original authored Box.

```python
ScalePivot.to_dict() -> dict[str, object]
```

Retain the semantic point selection, not observed topology.

Scale around the current center.

```python
from cbpf import Box, ScalePivot

model = Box(60, 40, 10).scale(1.5, origin=ScalePivot.center())
```

Keep an original material corner fixed.

```python
from cbpf import Anchor, Box, ScalePivot

model = Box(60, 40, 10).rotate(z=30).scale(
    1.5, origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)
)
```

