---
title: "AnchorFrame"
---

### AnchorFrame {#geometry-anchorframe}

**Type:** Value object

A fixed component-local origin, rotation axis Z and clocking axis X.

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

Use the shared right-handed Cartesian frame representation.

```python
AnchorFrame.to_dict() -> dict[str, object]
```

Serialize component-local coordinates, not native handles.

Define the original hinge axis and clocking.

```python
from cbpf import AnchorFrame

hinge_axis = AnchorFrame(origin=(0, 33, 4), z=(1, 0, 0), x=(0, 0, -1))
```

