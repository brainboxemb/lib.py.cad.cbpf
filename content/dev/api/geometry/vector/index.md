---
title: "Vector"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Vector {#geometry-vector}

**Type:** Value object

Represent a Cartesian vector using three finite numeric components X, Y and Z. The components are not angles.

For example, Vector(1, 1, 0) points diagonally in the XY plane. The vector retains its magnitude, but operations that require only a direction normalize it to unit length. Vector(2, 2, 0) therefore specifies the same direction. A zero vector is valid as a value but cannot specify a direction.

```python
Vector(x: float, y: float, z: float)
```

| Field | Type |
| --- | --- |
| `x` | float |
| `y` | float |
| `z` | float |

```python
Vector.unit_vector() -> tuple[float, float, float]
```

Return the unit direction without changing this vector.

Orient a cylinder diagonally.

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

