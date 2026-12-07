---
title: "Transformations"
---


# Modeling API

Snapshot: **step0005**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Transformations

### move {#transformations-move}

Translate any primitive or composite shape in millimeters. Each offset defaults to zero. Repeated moves add their offsets.

The original shape is unchanged. Moving a composite moves all its geometry together. This operation describes placement, not a separate native move feature.


```python
shape.move(x=0, y=0, z=0)
```

**Usage**

Move a box 6.5 mm upwards along Z.

```python
from forge import Box

model = Box(20, 20, 8).move(z=6.5)
```

Move in all three axes, including a negative Y offset.

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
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

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0005/examples/move/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0005/examples/move/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0005/examples/move/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0005/examples/stub_move/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0005/api-examples/transformations.move/1.json)

