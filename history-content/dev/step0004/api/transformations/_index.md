---
title: "Transformations"
---


# Modeling API

Snapshot: **step0004**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Transformations

### move {#transformations-move}

Translate a shape by relative XYZ offsets without modifying the original.


```python
shape.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | Relative X displacement. Finite. |
| y | float | mm | 0 | Relative Y displacement. Finite. |
| z | float | mm | 0 | Relative Z displacement. Finite. |

**Returns:** Shape. A translated shape preserving the original geometry intent.

**Complete examples**

**Move a box**

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | unsupported |
| Stub | unsupported |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0004/examples/join/ir.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0742a176389d4fbdd9806dcf95cf2af833ce861/step0004/api-examples/transformations.move/1.json)

