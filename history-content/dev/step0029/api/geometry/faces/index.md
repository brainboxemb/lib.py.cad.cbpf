---
title: "Faces"
---

### Faces {#geometry-faces}

**Type:** Enum

Select an actual planar surface by its outward owner-local cardinal normal.

| Member | Value | Meaning |
| --- | --- | --- |
| `Faces.TOP` | top | Positive Z. |
| `Faces.BOTTOM` | bottom | Negative Z. |
| `Faces.LEFT` | left | Negative X. |
| `Faces.RIGHT` | right | Positive X. |
| `Faces.FRONT` | front | Negative Y. |
| `Faces.BACK` | back | Positive Y. |

Select the top face of a plate.

```python
from forge import Box, Faces

plate = Box(60, 40, 10)
face = plate.face(Faces.TOP)
```

