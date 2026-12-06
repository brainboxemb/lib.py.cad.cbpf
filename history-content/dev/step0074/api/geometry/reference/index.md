---
title: "Reference"
---

### Reference {#geometry-reference}

**Type:** Value object

An object-owned named datum; its frame follows the owner snapshot.

```python
Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'])
```

| Field | Type |
| --- | --- |
| `owner` | ShapeIR |
| `name` | Literal&#91;'origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'&#93; |

```python
Reference.orientation_frame() -> Frame
```

Resolve only the orientation of a named datum.

```python
Reference.frame() -> Frame
```

Resolve the point and outward-facing frame from the owner.

```python
Reference.to_dict() -> dict[str, object]
```

Serialize the semantic reference and its immutable owner.

Use object-owned named references without manually constructing them.

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

