---
title: "Primitives 2D"
---


# Modeling API

Snapshot: **step0018**

Qualified source: `08685dfe9014e1661b47fbc77018fd8606fd74ae`

Qualification: **passed**

## Primitives 2D

### Circle2D {#primitives2d-circle}

Create a centered circle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Circle2D(*, d)
```

**Usage**

Author one plate sketch.

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | float | mm | Required | Positive diameter.  |

**Returns:** Circle2D. The authored object.

**Complete examples**

**Plate sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/api-examples/primitives2d.circle/1.json)

### Rectangle2D {#primitives2d-rectangle}

Create a centered rectangle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Rectangle2D(length, width)
```

**Usage**

Author one plate sketch.

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | float | mm | Required | Positive local X dimension.  |
| width | float | mm | Required | Positive local Y dimension.  |

**Returns:** Rectangle2D. The authored object.

**Complete examples**

**Plate sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cec6c5f56791906bd719ef492f065808d0e51582/step0018/api-examples/primitives2d.rectangle/1.json)

<span id="primitives2d-move"></span>

[2D transformations](../transformations/#primitives2d-move)

