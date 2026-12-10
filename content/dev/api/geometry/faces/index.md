---
title: "Faces"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Faces {#geometry-faces}

**Type:** Enum

Select a planar face by its outward direction, or identify a surface produced by a shell operation. The six standard directions refer to the coordinate system used by the operation.

After shelling, INNER identifies the inward-offset surface of an original face, OUTER identifies its surviving exterior surface, and RIM identifies the rim created where an original face was removed. These selectors refer to the original face, not just to the direction of the resulting surface.

| Member | Value | Meaning |
| --- | --- | --- |
| `Faces.TOP` | top | Positive Z. |
| `Faces.BOTTOM` | bottom | Negative Z. |
| `Faces.LEFT` | left | Negative X. |
| `Faces.RIGHT` | right | Positive X. |
| `Faces.FRONT` | front | Negative Y. |
| `Faces.BACK` | back | Positive Y. |
| `Faces.INNER_TOP` | inner_top | Inward offset of the source top face. |
| `Faces.INNER_BOTTOM` | inner_bottom | Inward offset of the source bottom face. |
| `Faces.INNER_LEFT` | inner_left | Inward offset of the source left face. |
| `Faces.INNER_RIGHT` | inner_right | Inward offset of the source right face. |
| `Faces.INNER_FRONT` | inner_front | Inward offset of the source front face. |
| `Faces.INNER_BACK` | inner_back | Inward offset of the source back face. |
| `Faces.OUTER_TOP` | outer_top | Surviving exterior of the source top face. |
| `Faces.OUTER_BOTTOM` | outer_bottom | Surviving exterior of the source bottom face. |
| `Faces.OUTER_LEFT` | outer_left | Surviving exterior of the source left face. |
| `Faces.OUTER_RIGHT` | outer_right | Surviving exterior of the source right face. |
| `Faces.OUTER_FRONT` | outer_front | Surviving exterior of the source front face. |
| `Faces.OUTER_BACK` | outer_back | Surviving exterior of the source back face. |
| `Faces.RIM_TOP` | rim_top | Rim at the removed source top face. |
| `Faces.RIM_BOTTOM` | rim_bottom | Rim at the removed source bottom face. |
| `Faces.RIM_LEFT` | rim_left | Rim at the removed source left face. |
| `Faces.RIM_RIGHT` | rim_right | Rim at the removed source right face. |
| `Faces.RIM_FRONT` | rim_front | Rim at the removed source front face. |
| `Faces.RIM_BACK` | rim_back | Rim at the removed source back face. |

Select the top face of a plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10)
face = plate.face(Faces.TOP)
```

