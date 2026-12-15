---
title: "Keep"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Keep {#geometry-keep}

**Type:** Enum

Select the material retained by an oriented plane partition. POSITIVE follows the plane normal; NEGATIVE retains the opposite half-space. BOTH retains the complete partition.

| Member | Value | Meaning |
| --- | --- | --- |
| `Keep.POSITIVE` | positive | Retain the positive half-space. |
| `Keep.NEGATIVE` | negative | Retain the negative half-space. |
| `Keep.BOTH` | both | Retain both half-spaces. |

Retain the positive side of a rectangular solid.

```python
from cbpf import Box, Keep, Plane

model = Box(20, 8, 6).split(Plane.YZ, keep=Keep.POSITIVE)
```

