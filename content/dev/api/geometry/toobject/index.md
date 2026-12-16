---
title: "ToObject"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### ToObject {#geometry-toobject}

**Type:** Value object

Select the end of one side of a Sketch extrusion. The reference is a standard or reusable construction plane parallel to the sketch. The optional signed offset is measured in that side's travel direction: positive extends past the plane, negative stops short. Use the value in the lower or upper position of the signed extent tuple. The reference follows its authored parameters; it is not a frozen initial distance. Body-face termination is not included.

```python
ToObject(reference: Plane | ConstructionPlane, offset: Scalar)
```

| Field | Type |
| --- | --- |
| `reference` | Plane &#124; ConstructionPlane |
| `offset` | Scalar |

End a cylinder at an editable reference plane.

```python
from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

height_mm = Parameter("height_mm", 20)
upper = Plane.XY.move(z=height_mm)
with Sketch("Cylinder") as sketch:
    Circle2D(d=10)
model = sketch.extrude((0, ToObject(upper, offset=2)))
```

