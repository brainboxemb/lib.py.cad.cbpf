---
title: "Sketch"
---


# Modeling API

Snapshot: **step0020**

Qualified source: `c0ae0d4b8181159a006ccece6a2178a8831fa800`

Qualification: **passed**

## Sketch

### Sketch {#sketch-sketch}

Collect ordered 2D geometry on a named plane. Sketch coordinates are local to the selected plane. Entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Sketch(name='Sketch', plane=Plane.XY)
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
| name | str | — | Sketch | User-facing name.  |
| plane | [Plane](../geometry/#geometry-plane) | — | Plane.XY | Standard sketch plane.  |

**Returns:** Sketch. The authored object.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0020/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0020/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0020/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0020/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0020/api-examples/sketch.sketch/1.json)

