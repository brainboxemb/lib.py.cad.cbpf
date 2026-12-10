---
title: "AnchorFrame"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### AnchorFrame {#geometry-anchorframe}

**Type:** Value object

Define a fixed attachment coordinate system in a component. Origin specifies its position in millimeters. The Z vector defines the axis of rotation; the X vector fixes the angular orientation around that axis.

Supply finite numeric XYZ tuples. X and Z must be perpendicular unit vectors. Y is determined from Z cross X to form a right-handed coordinate system. For example, z=(1, 0, 0) defines a hinge axis along the component's X direction.

```python
AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)
```

| Field | Type |
| --- | --- |
| `origin` | XYZ |
| `z` | XYZ |
| `x` | XYZ |

```python
AnchorFrame.to_frame() -> Frame
```

Return a right-handed frame with Y derived from Z cross X.

```python
AnchorFrame.to_dict() -> dict[str, object]
```

Return the origin and axis vectors as numeric coordinates.

Define the hinge rotation axis and its angular orientation.

```python
from cbpf import AnchorFrame

hinge_axis = AnchorFrame(origin=(0, 33, 4), z=(1, 0, 0), x=(0, 0, -1))
```

