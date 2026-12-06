---
title: "step0062"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **passed**

Qualified source: `0b957540b305c4ccd0b278bf9af8e20b4372ca3c`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/design-log.md)

## Model results

### Single box

[![Single box — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_single_box/execution.json)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Absolute box

[![Absolute box — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/absolute_box/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_absolute_box/execution.json)

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

### Absolute composite

[![Absolute composite — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/preview.png)

Geometry verification: **passed**. Volume: 8200.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/absolute_composite/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_absolute_composite/execution.json)

```python
from forge import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

### Absolute sphere

[![Absolute sphere — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/preview.png)

Geometry verification: **passed**. Volume: 4188.790204786391 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/absolute_sphere/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_absolute_sphere/execution.json)

```python
from forge import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

### Align top

[![Align top — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/preview.png)

Geometry verification: **passed**. Volume: 16000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/align_top/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_align_top/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

### Anchor corner

[![Anchor corner — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/anchor_corner/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_anchor_corner/execution.json)

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

### Anchored cylinder

[![Anchored cylinder — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/preview.png)

Geometry verification: **passed**. Volume: 1570.7963267948965 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/anchored_cylinder/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_anchored_cylinder/execution.json)

```python
from forge import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

### Arc center slot

[![Arc center slot — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/arc_center_slot/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/session.json)

```python
from forge import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

### Arc three point slot

[![Arc three point slot — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/arc_three_point_slot/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/session.json)

```python
from forge import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

### Attach cut

[![Attach cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/preview.png)

Geometry verification: **passed**. Volume: 23497.34517542563 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/attach_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_attach_cut/execution.json)

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

### Attach side

[![Attach side — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/preview.png)

Geometry verification: **passed**. Volume: 25005.309649148734 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/attach_side/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_attach_side/execution.json)

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

### Attach top

[![Attach top — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/preview.png)

Geometry verification: **passed**. Volume: 25570.796326794894 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/attach_top/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_attach_top/execution.json)

```python
from forge import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

### Body copy

[![Body copy — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/preview.png)

Geometry verification: **passed**. Bodies: 2.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/body_copy/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_body_copy/execution.json)

```python
from forge import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

#### Logging

- [20261203-103336/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/diagnostics.json)
- [20261203-103336/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/forge.log)
- [20261203-103336/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/solidcraft/backend.json)
- [20261203-103336/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/solidcraft/session.json)
- [20261203-103336/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/solidcraft/stderr.log)

### Center point slot

[![Center point slot — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/center_point_slot/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/session.json)

```python
from forge import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Center to center slot

[![Center to center slot — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/center_to_center_slot/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/session.json)

```python
from forge import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Chamfer asymmetric

[![Chamfer asymmetric — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/chamfer_asymmetric/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/session.json)

```python
from forge import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, distance2=distance2_mm, edges=FRONT + LEFT)
```

### Chamfer vertical

[![Chamfer vertical — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/chamfer_vertical/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/session.json)

```python
from forge import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

### Component constructor model

[![Component constructor model — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/component_constructor_model/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/session.json)

```python
from forge import Box, component


@component
class Plate:
    def __init__(self, width_mm=60, depth_mm=40, height_mm=10):
        self.width_mm = width_mm
        self.depth_mm = depth_mm
        self.height_mm = height_mm

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
```

### Component context

[![Component context — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/preview.png)

Geometry verification: **passed**. Bodies: 3.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/component_context/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_component_context/execution.json)

```python
from forge import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

#### Logging

- [20261203-103342/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/diagnostics.json)
- [20261203-103342/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/forge.log)
- [20261203-103342/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/solidcraft/backend.json)
- [20261203-103342/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/solidcraft/session.json)
- [20261203-103342/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/solidcraft/stderr.log)

### Component decorator

[![Component decorator — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/preview.png)

Geometry verification: **passed**. Bodies: 3.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/component_decorator/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_component_decorator/execution.json)

```python
from forge import Box, Cylinder, component


@component
class Bracket:
    def build(self):
        Box(60, 40, 10)
        Cylinder(d=10, h=20).move(x=45)


Bracket()
Box(10, 10, 10).move(x=-50)
```

#### Logging

- [20261203-103342/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/diagnostics.json)
- [20261203-103342/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/forge.log)
- [20261203-103342/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/solidcraft/backend.json)
- [20261203-103342/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/solidcraft/session.json)
- [20261203-103342/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/solidcraft/stderr.log)

### Component parameter model

[![Component parameter model — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/component_parameter_model/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/session.json)

```python
from forge import Box, component


@component
class Plate:
    width_mm = 60
    depth_mm = 40
    height_mm = 10

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
```

### Component siblings

[![Component siblings — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/preview.png)

Geometry verification: **passed**. Bodies: 2.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/component_siblings/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/session.json)

```python
from forge import Box, Component, Cylinder, Rectangle2D

with Component("Plate"):
    Box(40, 20, 10) - Cylinder(d=10, h=20)

with Component("Pad"):
    Rectangle2D(10, 10).extrude(6)
```

#### Logging

- [20261203-103343/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/diagnostics.json)
- [20261203-103343/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/forge.log)
- [20261203-103343/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/solidcraft/backend.json)
- [20261203-103343/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/solidcraft/session.json)
- [20261203-103343/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/solidcraft/stderr.log)

### Composite intersect

[![Composite intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/composite_intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_composite_intersect/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

### Cone

[![Cone — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cone/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/session.json)

```python
from forge import Cone

Cone(d=40, h=30, top_d=20)
```

### Consumer bolted flange

[![Consumer bolted flange — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/model.sc) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/ir.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/session.json)

### Consumer bracket

[![Consumer bracket — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/consumer_bracket/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/session.json)

```python
from forge import Close, Edges, Hole, Left, Path2D, Plane, Right, Sketch, Start, Up

length_mm = 40
height_mm = 30
width_mm = 60
thickness_mm = 6
fillet_mm = 2
hole_diameter_mm = 8

with Sketch("Profile", plane=Plane.XZ) as sketch:
    Path2D(
        [
            Start(0, 0),
            Right(length_mm, name="bottom"),
            Up(thickness_mm, name="outer"),
            Left(length_mm - thickness_mm, name="shoulder"),
            Up(height_mm - thickness_mm, name="inner"),
            Left(thickness_mm, name="top"),
            Close(name="back"),
        ]
    )

body = sketch.extrude(-width_mm)
body = body.fillet(fillet_mm, edges=Edges.between("outer", "shoulder"))
body = body + Hole(d=hole_diameter_mm, through_all=True).at(25, -15, 0)
model = body + Hole(d=hole_diameter_mm, through_all=True).at(25, -45, 0)
```

### Consumer plate

[![Consumer plate — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/consumer_plate/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/session.json)

```python
from forge import Anchor, Box, Edges, Hole, half

length_mm = 100
width_mm = 60
thickness_mm = 10
fillet_mm = 2

hole_diameter_mm = 8
hole_spacing_x_mm = 70
hole_spacing_y_mm = 30

body = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM)
body = body.fillet(fillet_mm, edges=Edges.VERTICAL)

hole = Hole(d=hole_diameter_mm, through_all=True).on(
    body.top,
    x=-half(hole_spacing_x_mm),
    y=-half(hole_spacing_y_mm),
)
body = body + hole
body = body.rectangular_pattern(
    hole,
    count=(2, 2),
    spacing=(hole_spacing_x_mm, hole_spacing_y_mm),
)
```

### Containing intersect

[![Containing intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/containing_intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_containing_intersect/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

### Curved intersect

[![Curved intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/preview.png)

Geometry verification: **passed**. Volume: 2879.793265790644 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/curved_intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_curved_intersect/execution.json)

```python
from forge import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

### Cut

[![Cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/preview.png)

Geometry verification: **passed**. Volume: 22000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

### Cylinder arbitrary

[![Cylinder arbitrary — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/preview.png)

Geometry verification: **passed**. Volume: 1570.796326794897 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_arbitrary/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_arbitrary/execution.json)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

### Cylinder diagonal

[![Cylinder diagonal — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/preview.png)

Geometry verification: **passed**. Volume: 1570.796326794897 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_diagonal/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_diagonal/execution.json)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

### Cylinder negative

[![Cylinder negative — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/preview.png)

Geometry verification: **passed**. Volume: 1570.7963267948962 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_negative/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_negative/execution.json)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

### Cylinder scaled

[![Cylinder scaled — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/preview.png)

Geometry verification: **passed**. Volume: 1570.796326794897 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_scaled/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_scaled/execution.json)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

### Cylinder x

[![Cylinder x — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/preview.png)

Geometry verification: **passed**. Volume: 1570.7963267948962 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_x/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_x/execution.json)

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

### Cylinder y

[![Cylinder y — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/preview.png)

Geometry verification: **passed**. Volume: 1570.7963267948962 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_y/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_y/execution.json)

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

### Cylinder z

[![Cylinder z — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/preview.png)

Geometry verification: **passed**. Volume: 1570.7963267948958 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_z/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_z/execution.json)

```python
from forge import Cylinder

model = Cylinder(d=10, h=20)
```

### Datum cut

[![Datum cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/session.json)

### Dimensioned constants

[![Dimensioned constants — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/dimensioned_constants/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/session.json)

```python
from forge import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

### Direct vent pattern

[![Direct vent pattern — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/model.sc)

### Ellipse2d

[![Ellipse2d — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/ellipse2d/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/session.json)

```python
from forge import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

### Extrude cut

[![Extrude cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_cut/execution.json)

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

### Extrude intersection

[![Extrude intersection — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_intersection/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_intersection/execution.json)

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

### Extrude interval

[![Extrude interval — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_interval/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_interval/execution.json)

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

### Extrude negative

[![Extrude negative — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_negative/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_negative/execution.json)

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

### Extrude positive

[![Extrude positive — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_positive/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_positive/execution.json)

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

### Extrude symmetric

[![Extrude symmetric — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_symmetric/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_symmetric/execution.json)

```python
from forge import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

### Extrude tube

[![Extrude tube — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_tube/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_tube/execution.json)

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

### Extrude union

[![Extrude union — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_union/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_union/execution.json)

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

### Extrude xz

[![Extrude xz — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/extrude_xz/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_xz/execution.json)

```python
from forge import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(40)
```

### Face finite

[![Face finite — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/session.json)

### Face join

[![Face join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/session.json)

### Face selection

[![Face selection — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/face_selection/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/session.json)

```python
from forge import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

### Face through

[![Face through — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/face_through/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_face_through/execution.json)

```python
from forge import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

### Fillet group all

[![Fillet group all — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/session.json)

### Fillet group cylinder

[![Fillet group cylinder — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/session.json)

### Fillet group diagonal

[![Fillet group diagonal — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/session.json)

### Fillet group drilled

[![Fillet group drilled — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/session.json)

### Fillet group horizontal

[![Fillet group horizontal — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/session.json)

### Fillet group parallel x

[![Fillet group parallel x — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/session.json)

### Fillet group rotated

[![Fillet group rotated — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/session.json)

### Fillet group vertical

[![Fillet group vertical — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/session.json)

### Fillet hole

[![Fillet hole — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/fillet_hole/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/session.json)

```python
from forge import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
```

### Fillet top

[![Fillet top — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/fillet_top/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/session.json)

```python
from forge import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

### Fillet vertical

[![Fillet vertical — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/fillet_vertical/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/session.json)

```python
from forge import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

### Hole counterbore

[![Hole counterbore — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/hole_counterbore/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/session.json)

```python
from forge import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Hole countersink

[![Hole countersink — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/hole_countersink/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/session.json)

```python
from forge import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Hole face

[![Hole face — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/hole_face/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/session.json)

```python
from forge import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

### Hole simple

[![Hole simple — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/hole_simple/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/session.json)

```python
from forge import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

### Hole threaded

[![Hole threaded — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/hole_threaded/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/session.json)

```python
from forge import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Independent bodies

[![Independent bodies — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/preview.png)

Geometry verification: **passed**. Bodies: 2.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/independent_bodies/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_independent_bodies/execution.json)

```python
from forge import Box

base = Box(60, 40, 10)
pin = Box(10, 10, 30).move(x=40)
```

#### Logging

- [20261203-103422/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/diagnostics.json)
- [20261203-103422/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/forge.log)
- [20261203-103422/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/solidcraft/backend.json)
- [20261203-103422/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/solidcraft/session.json)
- [20261203-103422/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/solidcraft/stderr.log)

### Intersect

[![Intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/preview.png)

Geometry verification: **passed**. Volume: 2000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_intersect/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

### Join

[![Join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/preview.png)

Geometry verification: **passed**. Volume: 3700.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_join/execution.json)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Linked copy

[![Linked copy — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/preview.png)

Geometry verification: **passed**. Bodies: 3.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/linked_copy/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_linked_copy/execution.json)

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

#### Logging

- [20261203-103343/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/diagnostics.json)
- [20261203-103343/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/forge.log)
- [20261203-103343/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/solidcraft/backend.json)
- [20261203-103343/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/solidcraft/session.json)
- [20261203-103343/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/solidcraft/stderr.log)

### Mirror components

[![Mirror components — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/preview.png)

Geometry verification: **passed**. Bodies: 2.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mirror_components/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/session.json)

```python
from forge import Box, Component, Plane

with Component("Frame") as frame:
    with Component("Left"):
        Box(10, 20, 30).move(x=12, y=18, z=20)
    with Component("Right") as right:
        Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ)
    right.move(y=50)

frame.move(x=100)
```

#### Logging

- [20261203-103344/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/diagnostics.json)
- [20261203-103344/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/forge.log)
- [20261203-103344/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/solidcraft/backend.json)
- [20261203-103344/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/solidcraft/session.json)
- [20261203-103344/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/solidcraft/stderr.log)

### Mirror hole probe

[![Mirror hole probe — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/preview.png)

Geometry verification: **passed**. Volume: 23497.34517542563 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mirror_hole_probe/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/session.json)

```python
from forge import Box, Cylinder, Plane

source = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = source.mirror(Plane.YZ) - Cylinder(d=4, h=20).move(x=-15, y=8)
```

### Mirror move

[![Mirror move — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mirror_move/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/session.json)

```python
from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ).move(x=5)
```

### Mirror shape

[![Mirror shape — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/preview.png)

Geometry verification: **passed**. Volume: 23497.34517542563 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mirror_shape/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_mirror_shape/execution.json)

```python
from forge import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

### Mirror xy

[![Mirror xy — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mirror_xy/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/session.json)

```python
from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.XY)
```

### Mirror xz

[![Mirror xz — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mirror_xz/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/session.json)

```python
from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.XZ)
```

### Mounting rail m8

[![Mounting rail m8 — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/mounting_rail_m8/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/session.json)

```python
from forge import (
    Anchor,
    Axis,
    Box,
    Circle2D,
    Faces,
    Sketch,
    SlotOverall2D,
    cadmath,
)

length_mm = 250

ROUND_PITCH_MM = 50
REPEAT_PITCH_MM = 100
round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.floor((length_mm - 91.7) / REPEAT_PITCH_MM) + 1

rail = Box(27, length_mm, 1.25, anchor=Anchor.FRONT_BOTTOM)

with Sketch("Rail openings", plane=rail.face(Faces.TOP)) as openings:
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = SlotOverall2D((0, 32.5), (0, 42.5), 6.4)
    transverse_slot = SlotOverall2D((-7.5, 87.5), (7.5, 87.5), 8.4)
    openings.linear_pattern(
        round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y
    )
    openings.linear_pattern(
        longitudinal_slot,
        count=longitudinal_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )
    openings.linear_pattern(
        transverse_slot,
        count=transverse_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )

model = rail - openings.extrude(through_all=True)
```

### Move

[![Move — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/preview.png)

Geometry verification: **passed**. Volume: 500.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/move/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_move/execution.json)

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Move cut move

[![Move cut move — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/preview.png)

Geometry verification: **passed**. Volume: 24500.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/move_cut_move/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_move_cut_move/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

### Moved component

[![Moved component — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/session.json)

### Moved composite tool

[![Moved composite tool — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/moved_composite_tool/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_composite_tool/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

### Moved cut

[![Moved cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/preview.png)

Geometry verification: **passed**. Volume: 22000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/moved_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

### Moved join

[![Moved join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/preview.png)

Geometry verification: **passed**. Volume: 8200.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/moved_join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_join/execution.json)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Moved sphere

[![Moved sphere — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/preview.png)

Geometry verification: **passed**. Volume: 4188.790204786391 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/moved_sphere/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_sphere/execution.json)

```python
from forge import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

### Native cut faces

[![Native cut faces — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/session.json)

### Native rotated faces

[![Native rotated faces — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/session.json)

### Nested components

[![Nested components — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/preview.png)

Geometry verification: **passed**. Bodies: 6.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/nested_components/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_nested_components/execution.json)

```python
from forge import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

#### Logging

- [20261203-103344/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/diagnostics.json)
- [20261203-103344/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/forge.log)
- [20261203-103344/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/solidcraft/backend.json)
- [20261203-103344/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/solidcraft/session.json)
- [20261203-103344/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/solidcraft/stderr.log)

### Nested cut

[![Nested cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/preview.png)

Geometry verification: **passed**. Volume: 24500.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/nested_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_nested_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

### Occurrence placement

[![Occurrence placement — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/preview.png)

Geometry verification: **passed**. Bodies: 3.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/occurrence_placement/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_occurrence_placement/execution.json)

```python
from forge import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

#### Logging

- [20261203-103343/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/diagnostics.json)
- [20261203-103343/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/forge.log)
- [20261203-103343/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/solidcraft/backend.json)
- [20261203-103343/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/solidcraft/session.json)
- [20261203-103343/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/solidcraft/stderr.log)

### On center

[![On center — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/preview.png)

Geometry verification: **passed**. Volume: 25005.30964914873 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/on_center/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_on_center/execution.json)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

### On side

[![On side — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/preview.png)

Geometry verification: **passed**. Volume: 25005.309649148734 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/on_side/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_on_side/execution.json)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

### On top

[![On top — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/preview.png)

Geometry verification: **passed**. Volume: 25005.309649148734 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/on_top/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_on_top/execution.json)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

### Overall slot

[![Overall slot — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/overall_slot/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/session.json)

```python
from forge import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Overlapping bodies

[![Overlapping bodies — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/preview.png)

Geometry verification: **passed**. Bodies: 2.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/overlapping_bodies/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/session.json)

```python
from forge import Box

base = Box(60, 40, 10)
pin = Box(10, 10, 30)
```

#### Logging

- [20261203-103422/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/diagnostics.json)
- [20261203-103422/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/forge.log)
- [20261203-103422/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/solidcraft/backend.json)
- [20261203-103422/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/solidcraft/session.json)
- [20261203-103422/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/solidcraft/stderr.log)

### Overlapping join

[![Overlapping join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/preview.png)

Geometry verification: **passed**. Volume: 25000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/overlapping_join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_overlapping_join/execution.json)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Parameter box

[![Parameter box — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parameter_box/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_parameter_box/execution.json)

```python
from forge import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

### Parameter math

[![Parameter math — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parameter_math/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/session.json)

```python
from forge import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

### Parameter path radius

[![Parameter path radius — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parameter_path_radius/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/session.json)

```python
from forge import Close, Left, Path2D, Right, Start, Up

width_mm = 60
radius_mm = 5

profile = Path2D(
    [
        Start(0, 0, name="a"),
        Right(width_mm, name="bottom"),
        Up(20, radius=radius_mm, name="right"),
        Left(width_mm, name="top"),
        Close(name="left"),
    ]
)
profile.extrude(10)
```

### Parameter path radius literal

[![Parameter path radius literal — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/session.json)

### Parameter plate

[![Parameter plate — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parameter_plate/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/session.json)

```python
from forge import Circle2D, Rectangle2D, Sketch

width_mm = 60
depth_mm = 40
height_mm = 10
hole_mm = 8
offset_mm = -10

with Sketch("Plate") as sketch:
    Rectangle2D(width_mm, depth_mm)
    Circle2D(d=hole_mm).move(x=offset_mm)

sketch.extrude(height_mm)
```

### Parameter plate function

[![Parameter plate function — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parameter_plate_function/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/session.json)

```python
from forge import Circle2D, Rectangle2D, Sketch


def plate(width_mm=60, depth_mm=40, height_mm=10, hole_mm=8, offset_mm=-10):
    with Sketch("Plate") as sketch:
        Rectangle2D(width_mm, depth_mm)
        Circle2D(d=hole_mm).move(x=offset_mm)
    return sketch.extrude(height_mm)


model = plate()
```

### Parameter polygon radius

[![Parameter polygon radius — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parameter_polygon_radius/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/session.json)

```python
from forge import Polygon2D

width_mm = 60
radius_mm = 5

profile = Polygon2D(
    [
        ("a", (0, 0)),
        ("b", (width_mm, 0, radius_mm)),
        ("c", (width_mm, 20)),
        ("d", (0, 20)),
    ]
)
profile.extrude(10)
```

### Parameter polygon radius literal

[![Parameter polygon radius literal — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/session.json)

### Parameter publication csg

[![Parameter publication csg — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/session.json)

### Parametric bottom box

[![Parametric bottom box — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/parametric_bottom_box/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/session.json)

```python
from forge import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

### Path absolute

[![Path absolute — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/path_absolute/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/session.json)

```python
from forge import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

### Path face

[![Path face — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/session.json)

### Path mixed

[![Path mixed — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/path_mixed/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_path_mixed/execution.json)

```python
from forge import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

### Polygon

[![Polygon — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/polygon/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_polygon/execution.json)

```python
from forge import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

### Polygon 100

[![Polygon 100 — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/session.json)

### Polygon 20

[![Polygon 20 — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/session.json)

### Polygon 4

[![Polygon 4 — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/session.json)

### Polygon face

[![Polygon face — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/session.json)

### Polygon moved

[![Polygon moved — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/session.json)

### Profile grid exclude

[![Profile grid exclude — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/profile_grid_exclude/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/session.json)

```python
from forge import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(
    through_all=True, profiles=grid.exclude([(0, 0), (8, 6)])
)
```

### Profile grid select

[![Profile grid select — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/profile_grid_select/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/session.json)

```python
from forge import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True, profiles=grid.select([(0, 0), (8, 6)]))
```

### Profile points both

[![Profile points both — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/profile_points_both/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/session.json)

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

### Profile points inside

[![Profile points inside — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/profile_points_inside/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/session.json)

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

### Profile points outside

[![Profile points outside — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/profile_points_outside/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/session.json)

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

### Regular polygon2d

[![Regular polygon2d — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/regular_polygon2d/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/session.json)

```python
from forge import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

### Rotate 45

[![Rotate 45 — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/preview.png)

Geometry verification: **passed**. Volume: 6000.000000000002 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_45/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/session.json)

```python
from forge import Box

model = Box(10, 20, 30).rotate(z=45)
```

### Rotate anchor

[![Rotate anchor — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/preview.png)

Geometry verification: **passed**. Volume: 5999.999999999997 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_anchor/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/session.json)

```python
from forge import Anchor, Box

model = Box(10, 20, 30, anchor=Anchor.BOTTOM_LEFT).move(x=100).rotate(y=90)
```

### Rotate chain

[![Rotate chain — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_chain/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/session.json)

```python
from forge import Box

model = Box(10, 20, 30).rotate(x=90).rotate(z=90).move(x=50)
```

### Rotate components

[![Rotate components — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/preview.png)

Geometry verification: **passed**. Bodies: 2.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_components/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/session.json)

```python
from forge import Box, Component

with Component("Frame") as frame:
    with Component("Left"):
        Box(10, 20, 30).move(x=12, y=18, z=20)
    with Component("Right") as right:
        Box(10, 20, 30).move(x=12, y=18, z=20).rotate(z=90)
    right.move(y=50)

frame.move(x=100)
```

#### Logging

- [20261203-103344/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/diagnostics.json)
- [20261203-103344/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/forge.log)
- [20261203-103344/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/solidcraft/backend.json)
- [20261203-103344/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/solidcraft/session.json)
- [20261203-103344/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/solidcraft/stderr.log)

### Rotate hole probe

[![Rotate hole probe — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/preview.png)

Geometry verification: **passed**. Volume: 23497.34517542563 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_hole_probe/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/session.json)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90) - Cylinder(d=4, h=20).move(x=-8, y=15)
```

### Rotate shape

[![Rotate shape — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/preview.png)

Geometry verification: **passed**. Volume: 23497.34517542563 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_shape/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_rotate_shape/execution.json)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

### Round boss

[![Round boss — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/preview.png)

Geometry verification: **passed**. Volume: 25178.09724509617 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/round_boss/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_round_boss/execution.json)

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

### Round through hole

[![Round through hole — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/preview.png)

Geometry verification: **passed**. Volume: 23214.601836602553 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/round_through_hole/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_round_through_hole/execution.json)

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

### Rounded concave

[![Rounded concave — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/session.json)

### Rounded face

[![Rounded face — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/session.json)

### Rounded rectangle

[![Rounded rectangle — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rounded_rectangle/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/session.json)

```python
from forge import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

### Rounded rectangle2d

[![Rounded rectangle2d — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rounded_rectangle2d/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/session.json)

```python
from forge import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

### Shape pattern circular

[![Shape pattern circular — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/shape_pattern_circular/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/session.json)

```python
from forge import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

### Shape pattern feature

[![Shape pattern feature — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/shape_pattern_feature/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/session.json)

```python
from forge import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

### Shape pattern linear

[![Shape pattern linear — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/shape_pattern_linear/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/session.json)

```python
from forge import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

### Shape pattern path

[![Shape pattern path — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/shape_pattern_path/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/session.json)

```python
from forge import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

### Shape pattern rectangular

[![Shape pattern rectangular — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/shape_pattern_rectangular/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/session.json)

```python
from forge import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

### Side

[![Side — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/session.json)

### Sketch pattern circular

[![Sketch pattern circular — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sketch_pattern_circular/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/session.json)

```python
from forge import Box, Circle2D, Faces, Sketch

count_count = 4
angle_deg = 360
radius_mm = 30

plate = Box(120, 120, 10)
with Sketch("Circular holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8).move(x=radius_mm)
    sketch.circular_pattern(seed, count=count_count, angle=angle_deg)

model = plate - sketch.extrude(through_all=True)
```

### Sketch pattern linear

[![Sketch pattern linear — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sketch_pattern_linear/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/session.json)

```python
from forge import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

### Sketch pattern mirror

[![Sketch pattern mirror — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sketch_pattern_mirror/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/session.json)

```python
from forge import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

### Sketch pattern rectangular

[![Sketch pattern rectangular — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sketch_pattern_rectangular/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/session.json)

```python
from forge import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

### Sketch pattern suppression

[![Sketch pattern suppression — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/preview.png)

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/model.sc) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/ir.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/session.json)

### Sketch plate

[![Sketch plate — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sketch_plate/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_sketch_plate/execution.json)

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

### Slot family

[![Slot family — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/slot_family/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/session.json)

```python
from forge import (
    Box,
    Faces,
    Sketch,
    SlotArcCenter2D,
    SlotArcThreePoint2D,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
)

plate = Box(160, 120, 5)
with Sketch("Slot family", plane=plate.face(Faces.TOP)) as slots:
    SlotCenterToCenter2D((-60, -35), (-40, -35), 8)
    SlotOverall2D((-10, -35), (20, -35), 8)
    SlotCenterPoint2D((55, -35), (65, -35), 8)
    SlotArcThreePoint2D((-50, 25), (-35, 38), (-20, 25), 8)
    SlotArcCenter2D((40, 25), (52, 25), 8, sweep=120)

model = plate - slots.extrude(through_all=True)
```

### Sphere

[![Sphere — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/preview.png)

Geometry verification: **passed**. Volume: 4188.790204786391 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sphere/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_sphere/execution.json)

```python
from forge import Sphere

model = Sphere(10)
```

### Torus

[![Torus — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/preview.png)

Geometry verification: **passed**.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/torus/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/session.json)

```python
from forge import Torus

Torus(major=30, minor=5)
```

### Triple join

[![Triple join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/preview.png)

Geometry verification: **passed**. Volume: 8200.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/triple_join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_triple_join/execution.json)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Unchanged cut

[![Unchanged cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/unchanged_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_unchanged_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

### Upstream edit

[![Upstream edit — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/preview.png)

Geometry verification: **passed**.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/session.json)

### Anchor edit box

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_box/model.sc)

### Anchor edit cylinder diag

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_diag/model.sc)

### Anchor edit cylinder x

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_x/model.sc)

### Anchor edit hole

No native geometry verification available.

### Anchor edit sphere

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_sphere/model.sc)

### Body name mirror

Geometry verification: **passed**. Bodies: 2.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/session.json)

#### Logging

- [20261203-103337/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/diagnostics.json)
- [20261203-103337/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/forge.log)
- [20261203-103337/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/solidcraft/backend.json)
- [20261203-103337/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/solidcraft/session.json)
- [20261203-103337/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/solidcraft/stderr.log)

### Body name named extrusion

Geometry verification: **passed**. Bodies: 2.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/session.json)

#### Logging

- [20261203-103337/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/diagnostics.json)
- [20261203-103337/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/forge.log)
- [20261203-103337/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/backend.json)
- [20261203-103337/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/session.json)
- [20261203-103337/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/stderr.log)

### Body name named union

Geometry verification: **passed**. Bodies: 1.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/session.json)

#### Logging

- [20261203-103338/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/diagnostics.json)
- [20261203-103338/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/forge.log)
- [20261203-103338/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/solidcraft/backend.json)
- [20261203-103338/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/solidcraft/session.json)
- [20261203-103338/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/solidcraft/stderr.log)

### Body name rotation

Geometry verification: **passed**. Bodies: 2.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/session.json)

#### Logging

- [20261203-103338/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/diagnostics.json)
- [20261203-103338/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/forge.log)
- [20261203-103338/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/solidcraft/backend.json)
- [20261203-103338/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/solidcraft/session.json)
- [20261203-103338/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/solidcraft/stderr.log)

### Body name same name

Geometry verification: **passed**. Bodies: 1.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/session.json)

#### Logging

- [20261203-103338/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/diagnostics.json)
- [20261203-103338/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/forge.log)
- [20261203-103338/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/solidcraft/backend.json)
- [20261203-103338/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/solidcraft/session.json)
- [20261203-103338/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/solidcraft/stderr.log)

### Body name source cut

Geometry verification: **passed**. Bodies: 2.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/session.json)

#### Logging

- [20261203-103338/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/diagnostics.json)
- [20261203-103338/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/forge.log)
- [20261203-103338/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/solidcraft/backend.json)
- [20261203-103338/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/solidcraft/session.json)
- [20261203-103338/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/solidcraft/stderr.log)

### Body name unnamed

Geometry verification: **passed**. Bodies: 2.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/verification.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/session.json)

#### Logging

- [20261203-103337/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/diagnostics.json)
- [20261203-103337/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/forge.log)
- [20261203-103337/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/solidcraft/backend.json)
- [20261203-103337/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/solidcraft/session.json)
- [20261203-103337/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/solidcraft/stderr.log)

### Center point false edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_False_edit/model.sc)

### Center point true edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_True_edit/model.sc)

### Center to center false edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_False_edit/model.sc)

### Center to center true edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_True_edit/model.sc)

### Chamfer selection all

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_all/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_all/session.json)

### Chamfer selection cylinder

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_cylinder/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_cylinder/session.json)

### Chamfer selection hole

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_hole/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_hole/session.json)

### Chamfer selection horizontal

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_horizontal/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_horizontal/session.json)

### Chamfer selection pair

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_pair/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_pair/session.json)

### Chamfer selection parallel

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_parallel/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_parallel/session.json)

### Chamfer selection top

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_top/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_top/session.json)

### Component parameter scope probe

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/session.json)

### Composite top offset

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_offset/model.sc)

### Composite top stepped box

No native geometry verification available.

### Composite top tie

No native geometry verification available.

### Cone axial 0

No native geometry verification available.

### Cone axial 20

No native geometry verification available.

### Cone axial 40

No native geometry verification available.

### Cone axial 60

No native geometry verification available.

### Cone component copy

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_component_copy/model.sc)

### Cone cut

No native geometry verification available.

### Cone diagonal edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/model.sc)

### Cone intersect

No native geometry verification available.

### Cone join

No native geometry verification available.

### Cone mirror

No native geometry verification available.

### Cone mixed radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cone_mixed_radius/model.py)

```python
from forge import Cone

Cone(d=40, top_r=10, h=30)
```

### Cone pattern

No native geometry verification available.

### Curved slot edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/model.sc)

### Curved slot mirror

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_mirror/model.sc)

### Curved slot pattern

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_pattern/model.sc)

### Curved slot selection

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_selection/model.sc)

### Curved width clockwise

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/model.sc)

### Curved width end

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/model.sc)

### Curved width major

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/model.sc)

### Curved width three major

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/model.sc)

### Cut2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cut2d/model.py)

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

### Cylinder radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/cylinder_radius/model.py)

```python
from forge import Cylinder

Cylinder(r=5, h=20)
```

### Dimensioned constant cm

No native geometry verification available.

### Direct hole circular

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_circular/model.sc)

### Direct hole linear

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_linear/model.sc)

### Direct hole path

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_path/model.sc)

### Embedded consumer plate

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/model.sc)

### Empty intersection

Geometry verification: **not_qualified**.

[Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/ir.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/session.json)

#### Logging

- [20261203-103422/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/diagnostics.json)
- [20261203-103422/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/forge.log)
- [20261203-103422/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/solidcraft/backend.json)
- [20261203-103422/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/solidcraft/session.json)
- [20261203-103422/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/solidcraft/stderr.log)

### Fillet pair back bottom

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_bottom/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_bottom/session.json)

### Fillet pair back left

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_left/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_left/session.json)

### Fillet pair back right

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_right/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_right/session.json)

### Fillet pair back top

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_top/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_top/session.json)

### Fillet pair bottom left

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_left/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_left/session.json)

### Fillet pair bottom right

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_right/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_right/session.json)

### Fillet pair front bottom

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_bottom/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_bottom/session.json)

### Fillet pair front left

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_left/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_left/session.json)

### Fillet pair front right

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_right/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_right/session.json)

### Fillet pair front top

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_top/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_top/session.json)

### Fillet pair source edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/session.json)

### Fillet pair top left

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_left/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_left/session.json)

### Fillet pair top right

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_right/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_right/session.json)

### Hole face parameter

No native geometry verification available.

### Hole modeled thread

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_modeled_thread/model.sc)

### Inferred hole 0 (0, 0,  5)

No native geometry verification available.

### Inferred hole 0 (0, 0, 5)

No native geometry verification available.

### Inferred hole 90 ( 5, 0, 0)

No native geometry verification available.

### Inferred hole 90 (5, 0, 0)

No native geometry verification available.

### Inferred hole invalid (0, 0, 20)

No native geometry verification available.

### Inferred hole invalid (30, 0, 5)

No native geometry verification available.

### Inferred hole invalid (30, 20, 5)

No native geometry verification available.

### Intersect2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/intersect2d/model.py)

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

### Invalid anchor

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/invalid_anchor/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/invalid_anchor/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/invalid_anchor/exit_status.json)

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.TOP + Anchor.BOTTOM)
```

### Mitcad feasibility

No native geometry verification available.

### Mixed pattern double mirror

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mixed_pattern_double_mirror/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mixed_pattern_double_mirror/session.json)

### Modeled thread migration

No native geometry verification available.

### Named xy profile

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_profile/model.sc)

### Named xy vertex

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_vertex/model.sc)

### Named xz profile

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_profile/model.sc)

### Named xz vertex

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_vertex/model.sc)

### Named contour probe xy

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/session.json)

### Named contour probe xz

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/session.json)

### Named corner bracket

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_corner_bracket/model.sc)

### Named history cut

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_cut/model.sc)

### Named history move

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_move/model.sc)

### Named history rename

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rename/model.sc)

### Named history rotate

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rotate/model.sc)

### Named profile arc

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_arc/model.sc)

### Named profile rounded

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_rounded/model.sc)

### Named profile trimmed

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_trimmed/model.sc)

### Named public edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/model.sc)

### Named removed vertex

No native geometry verification available.

### Named wall hook named

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_named/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_named/session.json)

### Named wall hook points

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_points/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_points/session.json)

### Native associative frame probe

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/session.json)

### Native basic probe polygon

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_polygon/session.json)

### Native basic probe rounded

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded/session.json)

### Native basic probe rounded expression

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded_expression/session.json)

### Native hole 4

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_4/model.sc)

### Native hole none

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_None/model.sc)

### Native hole pattern absolute

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_absolute/model.sc)

### Native hole pattern face

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_face/model.sc)

### Native hole rotated

No native geometry verification available.

### Native inferred symbolic entry

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_inferred_symbolic_entry/model.sc)

### Native public attachment

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/session.json)

### Native session notifications

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_session_notifications/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_session_notifications/session.json)

### Native slot probe center point

No native geometry verification available.

### Native slot probe center to center

No native geometry verification available.

### Native slot probe overall

No native geometry verification available.

### Native sphere faces

Geometry verification: **passed**.

[Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/session.json)

### Native step faces

Geometry verification: **passed**.

[Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/session.json)

### Native two backend plate

No native geometry verification available.

[IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/ir.json)

### Overall false edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_False_edit/model.sc)

### Overall true edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_True_edit/model.sc)

### Parameter arc native

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_arc_native/session.json)

### Parameter at

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_at/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_at/session.json)

### Parameter box migration

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/session.json)

### Parameter compound rotate

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_compound_rotate/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_compound_rotate/session.json)

### Parameter cylinder

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_cylinder/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_cylinder/session.json)

### Parameter ellipse 2d

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_ellipse_2d/model.sc)

### Parameter math round ties

No native geometry verification available.

### Parameter move

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_move/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_move/session.json)

### Parameter moved hole

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_moved_hole/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_moved_hole/session.json)

### Parameter polygon 2d

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_2d/model.sc)

### Parameter radius fixed vertex probe

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_radius_fixed_vertex_probe/session.json)

### Parameter rotate

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rotate/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rotate/session.json)

### Parameter rounded 2d

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rounded_2d/model.sc)

### Parameter sphere

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_sphere/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_sphere/session.json)

### Parameter unit cm

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_cm/session.json)

### Parameter unit ft

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_ft/session.json)

### Parameter unit in

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_in/session.json)

### Parameter unit m

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_m/session.json)

### Parameter unit rad

No native geometry verification available.

[Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_rad/session.json)

### Placement alternate anchor

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_alternate_anchor/model.sc)

### Placement chained at

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_chained_at/model.sc)

### Placement moved rotate

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_moved_rotate/model.sc)

### Rotate axis angle

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/rotate_axis_angle/model.py)

```python
from forge import Axis, Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(Axis.Z, 90)
```

### Round size circle r

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/model.sc)

### Round size cone r

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/model.sc)

### Round size cone top r

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/model.sc)

### Round size cylinder r

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/model.sc)

### Round size sphere d

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/model.sc)

### Rounded rectangle all dimensions

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_all_dimensions/model.sc)

### Rounded rectangle with circle

No native geometry verification available.

### Sketch alignment matrix

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_alignment_matrix/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_alignment_matrix/session.json)

### Sketch circular grid alignment

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_circular_grid_alignment/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_circular_grid_alignment/session.json)

### Sketch pattern unequal pitches

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/session.json)

### Sketch plate radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sketch_plate_radius/model.py)

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(r=4).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

### Solid alignment matrix

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/solid_alignment_matrix/model.sc) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/solid_alignment_matrix/session.json)

### Sphere diameter

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/sphere_diameter/model.py)

```python
from forge import Sphere

Sphere(d=20)
```

### Split cut

Geometry verification: **passed**. Bodies: 2.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/execution.json) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/session.json)

#### Logging

- [20261203-103422/diagnostics.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/diagnostics.json)
- [20261203-103422/forge.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/forge.log)
- [20261203-103422/solidcraft/backend.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/solidcraft/backend.json)
- [20261203-103422/solidcraft/session.json](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/solidcraft/session.json)
- [20261203-103422/solidcraft/stderr.log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/solidcraft/stderr.log)

### Torus component copy

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_component_copy/model.sc)

### Torus cut

No native geometry verification available.

### Torus edit

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_edit/model.sc)

### Torus intersect

No native geometry verification available.

### Torus join

No native geometry verification available.

### Torus mirror

No native geometry verification available.

### Torus pattern

No native geometry verification available.

### Torus rotate

No native geometry verification available.

### Union2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/union2d/model.py)

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

### Unnamed derived pattern count

No native geometry verification available.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unnamed_derived_pattern_count/model.sc)

### Unsupported shell

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/0b957540b305c4ccd0b278bf9af8e20b4372ca3c/step0062/examples/unsupported_shell/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unsupported_shell/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unsupported_shell/exit_status.json)

```python
from forge import Shell

model = Shell()
```

## Qualification checks

| Gate | Status |
| --- | --- |
| static | passed |
| unit | passed |
| integration | passed |
| docs | passed |
| backend | passed |
| lint | passed  |
| format | passed  |
| dev_env | passed  |
| dev_install | passed  |
| versions | passed  |
| types | passed  |
| architecture | passed  |
| composition_contract | passed  |
| unit | passed  |
| clean_env | passed  |
| clean_install | passed  |
| integration | passed  |
| api_examples | passed  |
| runtime_health | passed  |
| backend | passed  |
| composition_evidence | passed  |
| api_generate | passed  |
| api_validate | passed  |
## API documentation

- [Model Authoring Guide](model-authoring/)
- [API Reference](api/)
- [Cheatsheet](cheatsheet/)
- Specification not yet available for this revision.
- [Developer Reference](reference/)
- [Developer Concepts](concepts/)

## Test results

| Suite | Passed | Failed | Errors | Skipped | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| [backend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/backend.xml) | 310 | 0 | 0 | 0 | 158.257 |
| [docs](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/docs.xml) | 1 | 0 | 0 | 0 | 0.045 |
| [integration](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/integration.xml) | 51 | 0 | 0 | 0 | 1.092 |
| [static](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/static.xml) | 75 | 0 | 0 | 0 | 44.200 |
| [unit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/unit.xml) | 921 | 0 | 0 | 0 | 4.121 |

### backend cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.backend.test_basic_2d_native.test_native_basic_profiles&#91;rounded_rectangle2d-2378.539816339745-8-1&#93; | passed | 0.462 |
| tests.backend.test_basic_2d_native.test_native_basic_profiles&#91;ellipse2d-1413.7166941154069-1-0&#93; | passed | 0.295 |
| tests.backend.test_basic_2d_native.test_native_basic_profiles&#91;regular_polygon2d-146.35829323957012-6-2&#93; | passed | 0.642 |
| tests.backend.test_basic_2d_native.test_profile_parameter_edit&#91;rounded&#93; | passed | 0.358 |
| tests.backend.test_basic_2d_native.test_profile_parameter_edit&#91;ellipse&#93; | passed | 0.320 |
| tests.backend.test_basic_2d_native.test_profile_parameter_edit&#91;polygon&#93; | passed | 0.259 |
| tests.backend.test_basic_2d_native.test_direct_native_basic_profile_contract&#91;polygon&#93; | passed | 0.100 |
| tests.backend.test_basic_2d_native.test_direct_native_basic_profile_contract&#91;rounded&#93; | passed | 0.151 |
| tests.backend.test_basic_2d_native.test_direct_native_basic_profile_contract&#91;rounded_expression&#93; | passed | 0.145 |
| tests.backend.test_basic_2d_native.test_rounded_rectangle_with_other_sketch_geometry | passed | 0.229 |
| tests.backend.test_basic_2d_native.test_rounded_rectangle_all_symbolic_dimensions | passed | 0.413 |
| tests.backend.test_basic_3d_native.test_native_basic_3d_examples&#91;cone-21991.14857512855-low0-high0&#93; | passed | 0.293 |
| tests.backend.test_basic_3d_native.test_native_basic_3d_examples&#91;torus-14804.406601634037-low1-high1&#93; | passed | 0.331 |
| tests.backend.test_basic_3d_native.test_cone_native_axial_bounds&#91;0&#93; | passed | 0.096 |
| tests.backend.test_basic_3d_native.test_cone_native_axial_bounds&#91;20&#93; | passed | 0.098 |
| tests.backend.test_basic_3d_native.test_cone_native_axial_bounds&#91;40&#93; | passed | 0.100 |
| tests.backend.test_basic_3d_native.test_cone_native_axial_bounds&#91;60&#93; | passed | 0.098 |
| tests.backend.test_basic_3d_native.test_symbolic_diagonal_cone_reopen_edits | passed | 0.467 |
| tests.backend.test_basic_3d_native.test_torus_native_edits_and_rotation | passed | 0.725 |
| tests.backend.test_basic_3d_native.test_native_primitive_cut&#91;cone&#93; | passed | 0.105 |
| tests.backend.test_basic_3d_native.test_native_primitive_cut&#91;torus&#93; | passed | 0.159 |
| tests.backend.test_basic_3d_native.test_contained_native_primitive_boolean&#91;join-cone&#93; | passed | 0.090 |
| tests.backend.test_basic_3d_native.test_contained_native_primitive_boolean&#91;join-torus&#93; | passed | 0.095 |
| tests.backend.test_basic_3d_native.test_contained_native_primitive_boolean&#91;intersect-cone&#93; | passed | 0.106 |
| tests.backend.test_basic_3d_native.test_contained_native_primitive_boolean&#91;intersect-torus&#93; | passed | 0.193 |
| tests.backend.test_basic_3d_native.test_native_primitive_copy_and_component&#91;cone&#93; | passed | 0.175 |
| tests.backend.test_basic_3d_native.test_native_primitive_copy_and_component&#91;torus&#93; | passed | 0.266 |
| tests.backend.test_basic_3d_native.test_native_primitive_mirror_and_pattern&#91;mirror-cone&#93; | passed | 0.112 |
| tests.backend.test_basic_3d_native.test_native_primitive_mirror_and_pattern&#91;mirror-torus&#93; | passed | 0.188 |
| tests.backend.test_basic_3d_native.test_native_primitive_mirror_and_pattern&#91;pattern-cone&#93; | passed | 0.116 |
| tests.backend.test_basic_3d_native.test_native_primitive_mirror_and_pattern&#91;pattern-torus&#93; | passed | 0.205 |
| tests.backend.test_body_copy_native.test_native_copy_retains_one_source_history_and_independent_geometry | passed | 0.354 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;unnamed&#93; | passed | 0.236 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;named_extrusion&#93; | passed | 0.206 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;mirror&#93; | passed | 0.473 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;same_name&#93; | passed | 0.479 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;named_union&#93; | passed | 0.269 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;source_cut&#93; | passed | 0.195 |
| tests.backend.test_body_copy_native.test_native_body_name_edges&#91;rotation&#93; | passed | 0.401 |
| tests.backend.test_cadmath_native.test_native_math_parameter_edit | passed | 0.265 |
| tests.backend.test_cadmath_native.test_native_round_ties | passed | 0.065 |
| tests.backend.test_chamfer_native.test_chamfer_native&#91;vertical-59880-59730-changes0&#93; | passed | 0.525 |
| tests.backend.test_chamfer_native.test_chamfer_native&#91;asymmetric-59940-59887.5-changes1&#93; | passed | 0.499 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;horizontal-selector0-8&#93; | passed | 0.230 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;all-selector1-12&#93; | passed | 0.245 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;parallel-selector2-4&#93; | passed | 0.217 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;pair-front_left-1&#93; | passed | 0.209 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;top-selector4-4&#93; | passed | 0.195 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;cylinder-selector5-2&#93; | passed | 0.320 |
| tests.backend.test_chamfer_native.test_chamfer_uses_shared_selection&#91;hole-selector6-1&#93; | passed | 0.248 |
| tests.backend.test_component_native.test_native_component_ownership&#91;component_context&#93; | passed | 0.344 |
| tests.backend.test_component_native.test_native_component_ownership&#91;component_decorator&#93; | passed | 0.345 |
| tests.backend.test_component_native.test_native_sibling_components | passed | 0.387 |
| tests.backend.test_component_native.test_native_linked_copy | passed | 0.418 |
| tests.backend.test_component_native.test_native_occurrence_placement | passed | 0.265 |
| tests.backend.test_component_native.test_native_nested_components | passed | 0.277 |
| tests.backend.test_component_native.test_native_mirror_components | passed | 0.308 |
| tests.backend.test_component_native.test_native_rotate_components | passed | 0.313 |
| tests.backend.test_component_parameter_scope.test_native_component_parameter_scope | passed | 0.410 |
| tests.backend.test_component_parameter_scope.test_native_component_class_root&#91;component_parameter_model&#93; | passed | 0.403 |
| tests.backend.test_component_parameter_scope.test_native_component_class_root&#91;component_constructor_model&#93; | passed | 0.315 |
| tests.backend.test_composite_reference_native.test_consumer_bolted_flange | passed | 3.699 |
| tests.backend.test_composite_reference_native.test_composite_top_generic_stepped_box | passed | 0.130 |
| tests.backend.test_composite_reference_native.test_composite_top_equal_height_is_ambiguous | passed | 0.099 |
| tests.backend.test_composite_reference_native.test_composite_top_symbolic_offset_after_join | passed | 0.318 |
| tests.backend.test_consumer_bracket_native.test_consumer_bracket_native | passed | 1.016 |
| tests.backend.test_consumer_plate_native.test_consumer_plate_native | passed | 1.245 |
| tests.backend.test_contour_native.test_contour_native&#91;polygon&#93; | passed | 0.367 |
| tests.backend.test_contour_native.test_contour_native&#91;polygon_moved&#93; | passed | 0.323 |
| tests.backend.test_contour_native.test_contour_native&#91;polygon_face&#93; | passed | 0.327 |
| tests.backend.test_contour_native.test_contour_native&#91;polygon_4&#93; | passed | 0.324 |
| tests.backend.test_contour_native.test_contour_native&#91;polygon_20&#93; | passed | 0.355 |
| tests.backend.test_contour_native.test_contour_native&#91;polygon_100&#93; | passed | 0.497 |
| tests.backend.test_curved_slots_native.test_curved_slot_examples&#91;arc_center_slot-120&#93; | passed | 0.324 |
| tests.backend.test_curved_slots_native.test_curved_slot_examples&#91;arc_three_point_slot-180&#93; | passed | 0.318 |
| tests.backend.test_curved_slots_native.test_symbolic_radius_width_sweep_after_reopen | passed | 0.515 |
| tests.backend.test_curved_slots_native.test_curved_width_edits_and_fixed_placement&#91;end-SlotArcCenter2D((0, 0), (20, 0), width_mm, end=(0, 10))-90&#93; | passed | 0.423 |
| tests.backend.test_curved_slots_native.test_curved_width_edits_and_fixed_placement&#91;major-SlotArcCenter2D((0, 0), (20, 0), width_mm, sweep=270)-270&#93; | passed | 0.468 |
| tests.backend.test_curved_slots_native.test_curved_width_edits_and_fixed_placement&#91;clockwise-SlotArcThreePoint2D((20, 0), (0, -20), (-20, 0), width_mm)-180&#93; | passed | 0.457 |
| tests.backend.test_curved_slots_native.test_curved_width_edits_and_fixed_placement&#91;three_major-SlotArcThreePoint2D((20, 0), (-20, 0), (0, 20), width_mm)-270&#93; | passed | 0.549 |
| tests.backend.test_curved_slots_native.test_curved_slot_pattern_and_selection&#91;pattern&#93; | passed | 0.467 |
| tests.backend.test_curved_slots_native.test_curved_slot_pattern_and_selection&#91;mirror&#93; | passed | 0.509 |
| tests.backend.test_curved_slots_native.test_curved_slot_pattern_and_selection&#91;selection&#93; | passed | 0.371 |
| tests.backend.test_dimensioned_constants_native.test_dimensioned_constants_native_pattern | passed | 0.267 |
| tests.backend.test_dimensioned_constants_native.test_unnamed_derived_pattern_count | passed | 0.201 |
| tests.backend.test_dimensioned_constants_native.test_fixed_noncanonical_dimension_and_derived_count | passed | 0.095 |
| tests.backend.test_direct_hole_pattern_native.test_direct_hole_pattern_native&#91;linear&#93; | passed | 0.288 |
| tests.backend.test_direct_hole_pattern_native.test_direct_hole_pattern_native&#91;circular&#93; | passed | 0.316 |
| tests.backend.test_direct_hole_pattern_native.test_direct_hole_pattern_native&#91;path&#93; | passed | 0.287 |
| tests.backend.test_direct_vent_pattern_native.test_direct_vent_pattern_native | passed | 1.621 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;front_left&#93; | passed | 0.186 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;back_left&#93; | passed | 0.186 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;top_left&#93; | passed | 0.276 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;bottom_left&#93; | passed | 0.189 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;front_right&#93; | passed | 0.185 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;back_right&#93; | passed | 0.185 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;top_right&#93; | passed | 0.190 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;bottom_right&#93; | passed | 0.190 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;front_top&#93; | passed | 0.217 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;front_bottom&#93; | passed | 0.188 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;back_top&#93; | passed | 0.188 |
| tests.backend.test_edge_groups_native.test_public_cardinal_pair&#91;back_bottom&#93; | passed | 0.187 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;vertical-selector0-4&#93; | passed | 0.297 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;horizontal-selector1-8&#93; | passed | 0.385 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;all-selector2-12&#93; | passed | 0.364 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;parallel_x-selector3-4&#93; | passed | 0.286 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;rotated-selector4-4&#93; | passed | 0.300 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;diagonal-selector5-4&#93; | passed | 0.342 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;cylinder-selector6-2&#93; | passed | 0.453 |
| tests.backend.test_edge_groups_native.test_public_edge_groups&#91;drilled-selector7-10&#93; | passed | 0.481 |
| tests.backend.test_edge_groups_native.test_edge_binding_survives_upstream_dimension_edit | passed | 0.371 |
| tests.backend.test_embedded_plate_native.test_native_plate_through_embedded_callback | passed | 0.986 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_positive-96000-minimum0-maximum0&#93; | passed | 0.316 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_negative-96000-minimum1-maximum1&#93; | passed | 0.317 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_symmetric-96000-minimum2-maximum2&#93; | passed | 0.309 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_interval-96000-minimum3-maximum3&#93; | passed | 0.333 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_xz-96000-minimum4-maximum4&#93; | passed | 0.437 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_tube-1130.9733552923256-minimum5-maximum5&#93; | passed | 0.324 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_cut-83433.62938564083-minimum6-maximum6&#93; | passed | 0.355 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_union-96000-minimum7-maximum7&#93; | passed | 0.319 |
| tests.backend.test_extrude_native.test_native_extrusion&#91;extrude_intersection-12566.370614359172-minimum8-maximum8&#93; | passed | 0.326 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;face_through-23497.345175425635&#93; | passed | 0.367 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;face_finite-23748.672587712816&#93; | passed | 0.353 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;face_join-25005.309649148734&#93; | passed | 0.357 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;datum_cut-23748.672587712816&#93; | passed | 0.361 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;upstream_edit-23497.345175425635&#93; | passed | 0.398 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;side-20984.071052553798&#93; | passed | 0.386 |
| tests.backend.test_face_extrusion_native.test_native_supported_sketch&#91;moved_component-23497.345175425635&#93; | passed | 0.429 |
| tests.backend.test_faces_native.test_native_faces&#91;face_selection&#93; | passed | 0.238 |
| tests.backend.test_faces_native.test_native_faces&#91;cut&#93; | passed | 0.290 |
| tests.backend.test_faces_native.test_native_faces&#91;rotated&#93; | passed | 0.218 |
| tests.backend.test_faces_native.test_native_faces&#91;sphere&#93; | passed | 0.124 |
| tests.backend.test_faces_native.test_native_faces&#91;step&#93; | passed | 0.088 |
| tests.backend.test_fillet_native.test_fillet&#91;vertical-59948.49555921539-59884.115008234614&#93; | passed | 0.505 |
| tests.backend.test_fillet_native.test_fillet&#91;top-59779.88194080924-59508.18569905617&#93; | passed | 0.663 |
| tests.backend.test_fillet_native.test_fillet&#91;hole-58268.769288058764-58222.59526930639&#93; | passed | 0.633 |
| tests.backend.test_hole_inferred_direction_native.test_inward_native_normal&#91;0-entry0&#93; | passed | 0.120 |
| tests.backend.test_hole_inferred_direction_native.test_inward_native_normal&#91;0-entry1&#93; | passed | 0.122 |
| tests.backend.test_hole_inferred_direction_native.test_inward_native_normal&#91;90-entry2&#93; | passed | 0.113 |
| tests.backend.test_hole_inferred_direction_native.test_inward_native_normal&#91;90-entry3&#93; | passed | 0.115 |
| tests.backend.test_hole_inferred_direction_native.test_undefined_or_ambiguous_native_normal_fails_closed&#91;entry0&#93; | passed | 0.078 |
| tests.backend.test_hole_inferred_direction_native.test_undefined_or_ambiguous_native_normal_fails_closed&#91;entry1&#93; | passed | 0.079 |
| tests.backend.test_hole_inferred_direction_native.test_undefined_or_ambiguous_native_normal_fails_closed&#91;entry2&#93; | passed | 0.079 |
| tests.backend.test_hole_inferred_direction_native.test_symbolic_absolute_entry_keeps_native_expression_after_reopen | passed | 0.616 |
| tests.backend.test_hole_native.test_native_hole&#91;None&#93; | passed | 0.424 |
| tests.backend.test_hole_native.test_native_hole&#91;4&#93; | passed | 0.534 |
| tests.backend.test_hole_native.test_native_hole_variants&#91;simple&#93; | passed | 0.285 |
| tests.backend.test_hole_native.test_native_hole_variants&#91;counterbore&#93; | passed | 0.307 |
| tests.backend.test_hole_native.test_native_hole_variants&#91;countersink&#93; | passed | 0.362 |
| tests.backend.test_hole_native.test_native_hole_variants&#91;threaded&#93; | passed | 0.326 |
| tests.backend.test_hole_native.test_native_hole_variants&#91;face&#93; | passed | 0.293 |
| tests.backend.test_hole_native.test_face_hole_follows_upstream_height | passed | 0.144 |
| tests.backend.test_hole_native.test_named_hole_pattern&#91;absolute&#93; | passed | 0.276 |
| tests.backend.test_hole_native.test_named_hole_pattern&#91;face&#93; | passed | 0.282 |
| tests.backend.test_hole_native.test_rotated_face_hole_and_independent_target | passed | 0.127 |
| tests.backend.test_independent_bodies.test_independent_native_bodies&#91;independent_bodies-40&#93; | passed | 0.324 |
| tests.backend.test_independent_bodies.test_independent_native_bodies&#91;overlapping_bodies-0&#93; | passed | 0.359 |
| tests.backend.test_independent_bodies.test_native_boolean_cardinality&#91;empty_intersection&#93; | passed | 0.085 |
| tests.backend.test_independent_bodies.test_native_boolean_cardinality&#91;split_cut&#93; | passed | 0.320 |
| tests.backend.test_mitcad_adapter_native.test_same_authored_model_two_native_backends | passed | 31.932 |
| tests.backend.test_mitcad_feasibility_native.test_native_mitcad_box_fillet_hole_reopen | passed | 4.612 |
| tests.backend.test_modeled_thread_migration_native.test_open_and_resave_previous_modeled_thread | passed | 1.916 |
| tests.backend.test_modeled_thread_native.test_modeled_thread_removes_additional_material | passed | 2.155 |
| tests.backend.test_mounting_rail_native.test_mounting_rail_length_drives_all_openings | passed | 2.603 |
| tests.backend.test_named_contour_native.test_named_edges&#91;vertex-XY&#93; | passed | 0.196 |
| tests.backend.test_named_contour_native.test_named_edges&#91;vertex-XZ&#93; | passed | 0.193 |
| tests.backend.test_named_contour_native.test_named_edges&#91;profile-XY&#93; | passed | 0.233 |
| tests.backend.test_named_contour_native.test_named_edges&#91;profile-XZ&#93; | passed | 0.200 |
| tests.backend.test_named_contour_native.test_consumer_corner_bracket_named_chain | passed | 0.383 |
| tests.backend.test_named_contour_native.test_profile_survives_native_curve_geometry&#91;arc&#93; | passed | 0.297 |
| tests.backend.test_named_contour_native.test_profile_survives_native_curve_geometry&#91;rounded&#93; | passed | 0.286 |
| tests.backend.test_named_contour_native.test_profile_survives_native_curve_geometry&#91;trimmed&#93; | passed | 0.251 |
| tests.backend.test_named_contour_native.test_public_named_edge_reopens_and_follows_width | passed | 0.377 |
| tests.backend.test_named_contour_native.test_named_material_history&#91;move&#93; | passed | 0.199 |
| tests.backend.test_named_contour_native.test_named_material_history&#91;rotate&#93; | passed | 0.172 |
| tests.backend.test_named_contour_native.test_named_material_history&#91;cut&#93; | passed | 0.264 |
| tests.backend.test_named_contour_native.test_named_material_history&#91;rename&#93; | passed | 0.269 |
| tests.backend.test_named_contour_native.test_removed_vertex_fails_closed | passed | 0.097 |
| tests.backend.test_named_contour_native.test_wall_hook_derived_edge_history | passed | 6.038 |
| tests.backend.test_named_contour_probe_native.test_named_contour_native_probe&#91;XY&#93; | passed | 0.430 |
| tests.backend.test_named_contour_probe_native.test_named_contour_native_probe&#91;XZ&#93; | passed | 0.461 |
| tests.backend.test_native_placement_probe.test_native_associative_frame_probe | passed | 0.388 |
| tests.backend.test_native_placement_probe.test_public_native_attachment_preserves_symbolic_dependencies | passed | 0.540 |
| tests.backend.test_parameter_publication_native.test_csg_cube_single_parameter_save_reopen | passed | 2.368 |
| tests.backend.test_parameter_sketch_move_native.test_native_moved_hole_parameter | passed | 0.281 |
| tests.backend.test_parameter_transforms_native.test_edit_parameter_transform&#91;move&#93; | passed | 0.265 |
| tests.backend.test_parameter_transforms_native.test_edit_parameter_transform&#91;at&#93; | passed | 0.178 |
| tests.backend.test_parameter_transforms_native.test_edit_parameter_transform&#91;rotate&#93; | passed | 0.179 |
| tests.backend.test_parameter_transforms_native.test_edit_parameter_transform&#91;compound_rotate&#93; | passed | 0.174 |
| tests.backend.test_parameter_units_native.test_native_display_length_unit&#91;cm-6-60-8-80&#93; | passed | 0.088 |
| tests.backend.test_parameter_units_native.test_native_display_length_unit&#91;m-0.06-60-0.08-80&#93; | passed | 0.089 |
| tests.backend.test_parameter_units_native.test_native_display_length_unit&#91;in-2-50.8-3-76.2&#93; | passed | 0.088 |
| tests.backend.test_parameter_units_native.test_native_display_length_unit&#91;ft-1-304.8-2-609.6&#93; | passed | 0.089 |
| tests.backend.test_parameter_units_native.test_native_rad_unit | passed | 0.083 |
| tests.backend.test_parameters_native.test_parameter_box_native_edit | passed | 0.424 |
| tests.backend.test_parameters_native.test_parameter_primitive_native_edit&#91;cylinder&#93; | passed | 0.186 |
| tests.backend.test_parameters_native.test_parameter_primitive_native_edit&#91;sphere&#93; | passed | 0.343 |
| tests.backend.test_parametric_arc_native.test_parametric_semicircle_arc | passed | 0.117 |
| tests.backend.test_parametric_placement_native.test_unmodified_consumer_bottom_box | passed | 0.437 |
| tests.backend.test_parametric_placement_native.test_symbolic_primitive_anchor_edit&#91;box&#93; | passed | 0.201 |
| tests.backend.test_parametric_placement_native.test_symbolic_primitive_anchor_edit&#91;sphere&#93; | passed | 0.378 |
| tests.backend.test_parametric_placement_native.test_symbolic_primitive_anchor_edit&#91;cylinder_x&#93; | passed | 0.224 |
| tests.backend.test_parametric_placement_native.test_symbolic_primitive_anchor_edit&#91;cylinder_diag&#93; | passed | 0.223 |
| tests.backend.test_parametric_placement_native.test_parametric_transform_combinations&#91;alternate_anchor&#93; | passed | 0.175 |
| tests.backend.test_parametric_placement_native.test_parametric_transform_combinations&#91;chained_at&#93; | passed | 0.176 |
| tests.backend.test_parametric_placement_native.test_parametric_transform_combinations&#91;moved_rotate&#93; | passed | 0.172 |
| tests.backend.test_parametric_placement_native.test_face_hole_on_parametric_bottom_anchored_box | passed | 0.152 |
| tests.backend.test_parametric_sketch_native.test_parametric_plate&#91;parameter_plate&#93; | passed | 0.413 |
| tests.backend.test_parametric_sketch_native.test_parametric_plate&#91;parameter_plate_function&#93; | passed | 0.419 |
| tests.backend.test_parametric_sketch_native.test_parametric_corner_radius&#91;False-polygon&#93; | passed | 0.363 |
| tests.backend.test_parametric_sketch_native.test_parametric_corner_radius&#91;False-path&#93; | passed | 0.396 |
| tests.backend.test_parametric_sketch_native.test_parametric_corner_radius&#91;True-polygon&#93; | passed | 0.592 |
| tests.backend.test_parametric_sketch_native.test_parametric_corner_radius&#91;True-path&#93; | passed | 0.368 |
| tests.backend.test_path_native.test_mixed_path_native&#91;path_mixed&#93; | passed | 0.339 |
| tests.backend.test_path_native.test_mixed_path_native&#91;path_absolute&#93; | passed | 0.339 |
| tests.backend.test_path_native.test_mixed_path_native&#91;path_face&#93; | passed | 0.370 |
| tests.backend.test_pattern_alignment_native.test_sketch_linear_alignment_and_source_identity | passed | 0.122 |
| tests.backend.test_pattern_alignment_native.test_sketch_circular_and_rectangular_alignment | passed | 0.123 |
| tests.backend.test_pattern_alignment_native.test_mixed_patterns_and_double_mirror | passed | 0.126 |
| tests.backend.test_pattern_alignment_native.test_solid_alignment_matrix | passed | 0.165 |
| tests.backend.test_profile_selection_native.test_grid_selection&#91;select-2&#93; | passed | 0.515 |
| tests.backend.test_profile_selection_native.test_grid_selection&#91;exclude-61&#93; | passed | 2.552 |
| tests.backend.test_profile_selection_native.test_exact_nested_points&#91;outside&#93; | passed | 0.507 |
| tests.backend.test_profile_selection_native.test_exact_nested_points&#91;inside&#93; | passed | 0.485 |
| tests.backend.test_profile_selection_native.test_exact_nested_points&#91;both&#93; | passed | 0.413 |
| tests.backend.test_radius_constraints_probe.test_native_fixed_vertex_fillet_probe | passed | 0.102 |
| tests.backend.test_round_dimensions_native.test_round_size_saved_parameter_edit&#91;circle_r&#93; | passed | 0.410 |
| tests.backend.test_round_dimensions_native.test_round_size_saved_parameter_edit&#91;cylinder_r&#93; | passed | 0.410 |
| tests.backend.test_round_dimensions_native.test_round_size_saved_parameter_edit&#91;sphere_d&#93; | passed | 0.546 |
| tests.backend.test_round_dimensions_native.test_round_size_saved_parameter_edit&#91;cone_r&#93; | passed | 0.399 |
| tests.backend.test_round_dimensions_native.test_round_size_saved_parameter_edit&#91;cone_top_r&#93; | passed | 0.446 |
| tests.backend.test_rounded_contour_native.test_rounded_native&#91;rounded_rectangle&#93; | passed | 0.363 |
| tests.backend.test_rounded_contour_native.test_rounded_native&#91;rounded_concave&#93; | passed | 0.522 |
| tests.backend.test_rounded_contour_native.test_rounded_native&#91;rounded_face&#93; | passed | 0.354 |
| tests.backend.test_runtime_migration.test_open_and_edit_previous_runtime_design | passed | 0.392 |
| tests.backend.test_session_notifications_native.test_native_notifications_preserve_reply_and_body_identity | passed | 0.167 |
| tests.backend.test_shape_patterns_native.test_shape_pattern&#91;linear&#93; | passed | 0.274 |
| tests.backend.test_shape_patterns_native.test_shape_pattern&#91;rectangular&#93; | passed | 0.291 |
| tests.backend.test_shape_patterns_native.test_shape_pattern&#91;circular&#93; | passed | 0.286 |
| tests.backend.test_shape_patterns_native.test_shape_pattern&#91;feature&#93; | passed | 0.572 |
| tests.backend.test_shape_patterns_native.test_shape_pattern&#91;path&#93; | passed | 0.273 |
| tests.backend.test_sketch_native.test_standalone_sketch_native_history | passed | 0.213 |
| tests.backend.test_sketch_patterns_native.test_native_pattern&#91;rectangular-63-20-5670000-15&#93; | passed | 2.904 |
| tests.backend.test_sketch_patterns_native.test_native_pattern&#91;linear-5-8-240000-10&#93; | passed | 0.625 |
| tests.backend.test_sketch_patterns_native.test_native_pattern&#91;circular-4-8-144000-10&#93; | passed | 0.621 |
| tests.backend.test_sketch_patterns_native.test_native_pattern&#91;mirror-2-8-80000-10&#93; | passed | 0.529 |
| tests.backend.test_sketch_patterns_native.test_native_rectangular_suppression | passed | 4.230 |
| tests.backend.test_sketch_patterns_native.test_native_rectangular_unequal_pitches | passed | 1.318 |
| tests.backend.test_slot_family_native.test_slot_family | passed | 0.603 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;single_box-model.py-24000-minimum0-maximum0-1&#93; | passed | 0.227 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;rotate_shape-rotate_shape/model.py-23497.345175425635-minimum1-maximum1-3&#93; | passed | 0.264 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;rotate_hole_probe-rotate_hole_probe/model.py-23497.345175425635-minimum2-maximum2-4&#93; | passed | 0.283 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;rotate_anchor-rotate_anchor/model.py-6000-minimum3-maximum3-2&#93; | passed | 0.241 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;rotate_45-rotate_45/model.py-6000-minimum4-maximum4-2&#93; | passed | 0.182 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;rotate_chain-rotate_chain/model.py-6000-minimum5-maximum5-4&#93; | passed | 0.224 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;mirror_xy-mirror_xy/model.py-6000-minimum6-maximum6-3&#93; | passed | 0.246 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;mirror_xz-mirror_xz/model.py-6000-minimum7-maximum7-3&#93; | passed | 0.225 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;mirror_move-mirror_move/model.py-6000-minimum8-maximum8-4&#93; | passed | 0.221 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;mirror_shape-mirror_shape/model.py-23497.345175425635-minimum9-maximum9-4&#93; | passed | 0.281 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;mirror_hole_probe-mirror_hole_probe/model.py-23497.345175425635-minimum10-maximum10-5&#93; | passed | 0.298 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;move-move/model.py-500-minimum11-maximum11-1&#93; | passed | 0.244 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;join-join/model.py-3700-minimum12-maximum12-2&#93; | passed | 0.274 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;overlapping_join-overlapping_join/model.py-25000-minimum13-maximum13-2&#93; | passed | 0.252 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;triple_join-triple_join/model.py-8200-minimum14-maximum14-3&#93; | passed | 0.298 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;moved_join-moved_join/model.py-8200-minimum15-maximum15-4&#93; | passed | 0.294 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;absolute_composite-absolute_composite/model.py-8200-minimum16-maximum16-4&#93; | passed | 0.290 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;move_cut_move-move_cut_move/model.py-24500-minimum17-maximum17-5&#93; | passed | 0.273 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;moved_composite_tool-moved_composite_tool/model.py-6000-minimum18-maximum18-5&#93; | passed | 0.273 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;on_top-on_top/model.py-25005.309649148734-minimum19-maximum19-2&#93; | passed | 0.263 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;on_center-on_center/model.py-25005.309649148734-minimum20-maximum20-2&#93; | passed | 0.258 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;on_side-on_side/model.py-25005.309649148734-minimum21-maximum21-2&#93; | passed | 0.250 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;align_top-align_top/model.py-16000-minimum22-maximum22-1&#93; | passed | 0.234 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;attach_side-attach_side/model.py-25005.309649148734-minimum23-maximum23-2&#93; | passed | 0.252 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;attach_top-attach_top/model.py-25570.796326794898-minimum24-maximum24-2&#93; | passed | 0.263 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;attach_cut-attach_cut/model.py-23497.345175425635-minimum25-maximum25-2&#93; | passed | 0.264 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cut-cut/model.py-22000-minimum26-maximum26-2&#93; | passed | 0.243 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;intersect-intersect/model.py-2000-minimum27-maximum27-2&#93; | passed | 0.255 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;moved_cut-moved_cut/model.py-22000-minimum28-maximum28-2&#93; | passed | 0.246 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;nested_cut-nested_cut/model.py-24500-minimum29-maximum29-3&#93; | passed | 0.268 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;composite_intersect-composite_intersect/model.py-6000-minimum30-maximum30-4&#93; | passed | 0.273 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;unchanged_cut-unchanged_cut/model.py-24000-minimum31-maximum31-2&#93; | passed | 0.231 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;containing_intersect-containing_intersect/model.py-24000-minimum32-maximum32-2&#93; | passed | 0.231 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_z-cylinder_z/model.py-1570.7963267948965-minimum33-maximum33-1&#93; | passed | 0.237 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_x-cylinder_x/model.py-1570.7963267948965-minimum34-maximum34-1&#93; | passed | 0.279 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_y-cylinder_y/model.py-1570.7963267948965-minimum35-maximum35-1&#93; | passed | 0.259 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_diagonal-cylinder_diagonal/model.py-1570.7963267948965-minimum36-maximum36-1&#93; | passed | 0.235 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_scaled-cylinder_scaled/model.py-1570.7963267948965-minimum37-maximum37-1&#93; | passed | 0.236 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_arbitrary-cylinder_arbitrary/model.py-1570.7963267948965-minimum38-maximum38-1&#93; | passed | 0.249 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cylinder_negative-cylinder_negative/model.py-1570.7963267948965-minimum39-maximum39-1&#93; | passed | 0.228 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;sphere-sphere/model.py-4188.790204786391-minimum40-maximum40-1&#93; | passed | 0.336 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;moved_sphere-moved_sphere/model.py-4188.790204786391-minimum41-maximum41-1&#93; | passed | 0.335 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;round_through_hole-round_through_hole/model.py-23214.601836602553-minimum42-maximum42-2&#93; | passed | 0.265 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;round_boss-round_boss/model.py-25178.09724509617-minimum43-maximum43-2&#93; | passed | 0.263 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;curved_intersect-curved_intersect/model.py-2879.7932657906435-minimum44-maximum44-2&#93; | passed | 0.331 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;anchor_corner-anchor_corner/model.py-24000-minimum45-maximum45-1&#93; | passed | 0.226 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;anchored_cylinder-anchored_cylinder/model.py-1570.7963267948965-minimum46-maximum46-1&#93; | passed | 0.275 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;absolute_box-absolute_box/model.py-24000-minimum47-maximum47-1&#93; | passed | 0.244 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;absolute_sphere-absolute_sphere/model.py-4188.790204786391-minimum48-maximum48-1&#93; | passed | 0.336 |
| tests.backend.test_straight_slots_native.test_straight_slot_examples&#91;center_to_center_slot-20&#93; | passed | 0.279 |
| tests.backend.test_straight_slots_native.test_straight_slot_examples&#91;overall_slot-22&#93; | passed | 0.284 |
| tests.backend.test_straight_slots_native.test_straight_slot_examples&#91;center_point_slot-20&#93; | passed | 0.274 |
| tests.backend.test_straight_slots_native.test_symbolic_slot_dimensions_after_reopen&#91;False-center_to_center-SlotCenterToCenter2D&#93; | passed | 0.407 |
| tests.backend.test_straight_slots_native.test_symbolic_slot_dimensions_after_reopen&#91;False-overall-SlotOverall2D&#93; | passed | 0.396 |
| tests.backend.test_straight_slots_native.test_symbolic_slot_dimensions_after_reopen&#91;False-center_point-SlotCenterPoint2D&#93; | passed | 0.399 |
| tests.backend.test_straight_slots_native.test_symbolic_slot_dimensions_after_reopen&#91;True-center_to_center-SlotCenterToCenter2D&#93; | passed | 0.367 |
| tests.backend.test_straight_slots_native.test_symbolic_slot_dimensions_after_reopen&#91;True-overall-SlotOverall2D&#93; | passed | 0.357 |
| tests.backend.test_straight_slots_native.test_symbolic_slot_dimensions_after_reopen&#91;True-center_point-SlotCenterPoint2D&#93; | passed | 0.379 |
| tests.backend.test_straight_slots_native.test_direct_native_slot_dimensioned_probe&#91;center_to_center&#93; | passed | 0.137 |
| tests.backend.test_straight_slots_native.test_direct_native_slot_dimensioned_probe&#91;overall&#93; | passed | 0.122 |
| tests.backend.test_straight_slots_native.test_direct_native_slot_dimensioned_probe&#91;center_point&#93; | passed | 0.368 |

### docs cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs.test_public_api_and_qualified_evidence | passed | 0.012 |

### integration cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_body_copy.test_native_copy_wire_contract | passed | 0.003 |
| tests.integration.test_example.test_real_user_script | passed | 0.103 |
| tests.integration.test_example.test_frontend_import_is_independent | passed | 0.113 |
| tests.integration.test_example.test_unsupported_shell | passed | 0.198 |
| tests.integration.test_example.test_conflicting_anchor_is_compile_error | passed | 0.096 |
| tests.integration.test_example.test_cli_logging_on_load_failure | passed | 0.105 |
| tests.integration.test_example.test_connector_cli_uses_same_backend | passed | 0.140 |
| tests.integration.test_example.test_scripted_connector_evidence | passed | 0.063 |
| tests.integration.test_example.test_sketch_ir_and_scripted_connector | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_positive-Profile1-XY-40-positive-None-selection0&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_negative-Profile1-XY-40-negative-None-selection1&#93; | passed | 0.001 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_symmetric-Profile1-XY-40-symmetric-None-selection2&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_interval-Profile1-XY-30-positive-10-selection3&#93; | passed | 0.001 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_xz-Side-XZ-40-positive-None-selection4&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_tube-Tube-XY-40-positive-None-selection5&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_cut-Profile1-XY-40-positive-None-selection6&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_union-Profile1-XY-40-positive-None-selection7&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_intersection-Profile1-XY-40-positive-None-selection8&#93; | passed | 0.002 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;2-payload0-Invalid sketch identity&#93; | passed | 0.001 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;3-payload1-curve identities&#93; | passed | 0.001 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;4-payload2-finished sketch&#93; | passed | 0.001 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;5-payload3-feature identity&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;20&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;25&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;30&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;50&#93; | passed | 0.001 |
| tests.integration.test_example.test_independent_roots_connector | passed | 0.002 |
| tests.integration.test_example.test_component_example&#91;component_context&#93; | passed | 0.002 |
| tests.integration.test_example.test_component_example&#91;component_decorator&#93; | passed | 0.002 |
| tests.integration.test_example.test_invalid_component_identity&#91;component-None&#93; | passed | 0.002 |
| tests.integration.test_example.test_invalid_component_identity&#91;occurrence-True&#93; | passed | 0.001 |
| tests.integration.test_example.test_invalid_component_identity&#91;parent-2&#93; | passed | 0.001 |
| tests.integration.test_example.test_invalid_component_identity&#91;grounded-yes&#93; | passed | 0.002 |
| tests.integration.test_example.test_linked_copy | passed | 0.002 |
| tests.integration.test_example.test_bad_copy_identity&#91;payload0&#93; | passed | 0.001 |
| tests.integration.test_example.test_bad_copy_identity&#91;payload1&#93; | passed | 0.001 |
| tests.integration.test_example.test_occurrence_placement_connector | passed | 0.004 |
| tests.integration.test_example.test_invalid_placement_response&#91;pending-True&#93; | passed | 0.002 |
| tests.integration.test_example.test_invalid_placement_response&#91;reverted-True&#93; | passed | 0.002 |
| tests.integration.test_example.test_invalid_placement_response&#91;occurrence-99&#93; | passed | 0.002 |
| tests.integration.test_example.test_invalid_placement_response&#91;transform-value3&#93; | passed | 0.002 |
| tests.integration.test_example.test_nested_component_connector | passed | 0.004 |
| tests.integration.test_example.test_wrong_nested_owner&#91;4-parent-0&#93; | passed | 0.003 |
| tests.integration.test_example.test_wrong_nested_owner&#91;6-active-0&#93; | passed | 0.003 |
| tests.integration.test_example.test_polygon_script_and_observed_identities | passed | 0.002 |
| tests.integration.test_example.test_mixed_path_independent_connector_fixture | passed | 0.003 |
| tests.integration.test_example.test_parameter_script_and_observed_commands | passed | 0.003 |
| tests.integration.test_face_extrusion.test_face_cut_observed_identity&#91;exact&#93; | passed | 0.002 |
| tests.integration.test_face_extrusion.test_face_cut_observed_identity&#91;legacy&#93; | passed | 0.002 |
| tests.integration.test_face_extrusion.test_face_cut_observed_identity&#91;reversed&#93; | passed | 0.002 |
| tests.integration.test_function_root.test_function_plate_matches_flat_model | passed | 0.002 |

### static cases

| Test | Status | Seconds |
| --- | --- | ---: |
| step0062.tests.static.test_architecture.test_layer_dependencies | passed | 0.168 |
| step0062.tests.static.test_architecture.test_public_definitions_precede_private_helpers | passed | 0.107 |
| step0062.tests.static.test_architecture.test_engine_has_no_concrete_geometry_dependency | passed | 0.019 |
| tools.tests.test_checks.test_check_failure_strategy&#91;fail-fast&#93; | passed | 0.013 |
| tools.tests.test_checks.test_check_failure_strategy&#91;continue-on-error&#93; | passed | 0.023 |
| tools.tests.test_checks.test_step_failure_strategy&#91;fail-fast&#93; | passed | 0.001 |
| tools.tests.test_checks.test_step_failure_strategy&#91;continue-on-error&#93; | passed | 0.001 |
| tools.tests.test_checks.test_integration_discovers_modules_and_excludes_separate_docs_gate | passed | 0.001 |
| tools.tests.test_checks.test_independent_read_only_check_can_overlap | passed | 0.001 |
| tools.tests.test_checks.test_fail_fast_never_overlaps | passed | 0.001 |
| tools.tests.test_checks.test_invalid_graph_does_not_launch_background_check | passed | 0.001 |
| tools.tests.test_composition.test_result_is_derived_from_current_junit&#91;-verified-True&#93; | passed | 0.005 |
| tools.tests.test_composition.test_result_is_derived_from_current_junit&#91;&lt;failure/&gt;-incomplete_or_failed-False&#93; | passed | 0.004 |
| tools.tests.test_composition.test_result_is_derived_from_current_junit&#91;&lt;error/&gt;-incomplete_or_failed-False&#93; | passed | 0.004 |
| tools.tests.test_composition.test_result_is_derived_from_current_junit&#91;&lt;skipped/&gt;-incomplete_or_failed-False&#93; | passed | 0.004 |
| tools.tests.test_composition.test_focused_missing_nodes_not_qualified | passed | 0.007 |
| tools.tests.test_composition.test_duplicate_and_runtime_mismatch_fail | passed | 0.007 |
| tools.tests.test_composition.test_rejection_distinct_from_positive_geometry | passed | 0.003 |
| tools.tests.test_composition.test_invalid_manifest_fails&#91;unknown-operation&#93; | passed | 0.002 |
| tools.tests.test_composition.test_invalid_manifest_fails&#91;missing-test&#93; | passed | 0.003 |
| tools.tests.test_composition.test_invalid_manifest_fails&#91;duplicate-id&#93; | passed | 0.004 |
| tools.tests.test_composition.test_focused_partial_proof_is_not_run | passed | 0.005 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-passed-observed&#93; | passed | 0.003 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-2-passed-not verified&#93; | passed | 0.003 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-failed-not verified&#93; | passed | 0.003 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;None-None-passed-not verified&#93; | passed | 0.003 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-True-simulated&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;other-True-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-False-not verified&#93; | passed | 0.003 |
| tools.tests.test_model_collections.test_local_selection_and_escalation | passed | 0.007 |
| tools.tests.test_model_collections.test_plugin_records_selected_and_omitted | passed | 0.204 |
| tools.tests.test_modeling_api.test_real_contracts_and_bindings | passed | 40.218 |
| tools.tests.test_modeling_api.test_s4_contract_outputs | passed | 0.010 |
| tools.tests.test_modeling_api.test_contract_signature_mismatch | passed | 0.027 |
| tools.tests.test_modeling_api.test_s5_readable_contract | passed | 0.013 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected_file: ../outside.yml-Expected IR outside examples&#93; | passed | 0.002 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected: {type: model, objects: &#91;&#93;}\n    expected_file: examples/expected-ir.yml-Expected exactly one IR fixture&#93; | passed | 0.002 |
| tools.tests.test_modeling_api.test_s7_geometry_reference | passed | 0.091 |
| tools.tests.test_modeling_api.test_s8_geometry_reference | passed | 0.120 |
| tools.tests.test_modeling_api.test_rotation_overload_contract_and_pages | passed | 0.672 |
| tools.tests.test_modeling_api.test_s44_named_geometry_category | passed | 1.036 |
| tools.tests.test_native_batch.test_reuses_container_but_not_cli_process | passed | 0.003 |
| tools.tests.test_native_batch.test_isolated_mode_keeps_case_mount | passed | 0.002 |
| tools.tests.test_native_batch.test_failed_container_identity_is_not_retried | passed | 0.002 |
| tools.tests.test_native_batch.test_mitcad_pin_is_prepared_once_and_recorded | passed | 0.002 |
| tools.tests.test_native_batch.test_process_records_and_private_home | passed | 0.033 |
| tools.tests.test_native_batch.test_incomplete_process_evidence_fails | passed | 0.002 |
| tools.tests.test_native_batch.test_cleanup_failure_fails_gate | passed | 0.002 |
| tools.tests.test_native_batch.test_requires_explicit_session | passed | 0.001 |
| tools.tests.test_pages.test_junit_totals | passed | 0.000 |
| tools.tests.test_pages.test_coverage | passed | 0.000 |
| tools.tests.test_pages.test_step_model_results_image_first | passed | 0.001 |
| tools.tests.test_pages.test_candidate_model_results_use_candidate_evidence | passed | 0.001 |
| tools.tests.test_pages.test_candidate_model_source_matches_tested_merge | passed | 0.001 |
| tools.tests.test_pages.test_candidate_fetch_does_not_change_checkout | passed | 0.111 |
| tools.tests.test_pages.test_keyword_only_signature_with_enum_default | passed | 0.000 |
| tools.tests.test_pages.test_geometry_pages_from_dev_evidence | passed | 0.002 |
| tools.tests.test_pages.test_historical_tree_qualification | passed | 0.040 |
| tools.tests.test_pages.test_cheatsheet_sketch_quoted_name | passed | 0.000 |
| tools.tests.test_pages.test_nested_logging_stays_with_own_model | passed | 0.001 |
| tools.tests.test_pages.test_planar_move_is_a_transformation | passed | 0.001 |
| tools.tests.test_pages.test_model_authoring_uses_qualified_snapshot | passed | 0.001 |
| tools.tests.test_pages_publish.test_publish_generated_branch | passed | 0.250 |
| tools.tests.test_pr_output.test_claim_validation | passed | 0.000 |
| tools.tests.test_pr_output.test_exclusive_claim | passed | 0.002 |
| tools.tests.test_pr_output.test_evidence_revision_and_path_validation | passed | 0.003 |
| tools.tests.test_pr_output.test_replacement_isolated_and_claim_guard | passed | 0.163 |
| tools.tests.test_runtime.test_reuse_is_job_local_and_preserves_step_evidence | passed | 0.002 |
| tools.tests.test_runtime.test_reused_runtime_still_checks_step_version | passed | 0.002 |
| tools.tests.test_runtime.test_failed_version_does_not_populate_cache | passed | 0.001 |
| tools.tests.test_selection.test_selection | passed | 0.006 |
| tools.tests.test_selection.test_explicit_and_missing_focus | passed | 0.004 |
| tools.tests.test_selection.test_active_step_is_complete_qualification | passed | 0.003 |
| tools.tests.test_selection.test_active_steps_qualify_all_corrected_snapshots | passed | 0.005 |
| tools.tests.test_selection.test_model_collections_are_focused_only | passed | 0.003 |

### unit cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.unit.test_anchors.test_all_named_anchors_and_compositions | passed | 0.015 |
| tests.unit.test_anchors.test_conflicting_anchors&#91;bottom-top&#93; | passed | 0.001 |
| tests.unit.test_anchors.test_conflicting_anchors&#91;bottom-bottom&#93; | passed | 0.000 |
| tests.unit.test_anchors.test_conflicting_anchors&#91;left-right&#93; | passed | 0.000 |
| tests.unit.test_anchors.test_conflicting_anchors&#91;front-back&#93; | passed | 0.000 |
| tests.unit.test_anchors.test_conflicting_anchors&#91;front_bottom_left-left&#93; | passed | 0.000 |
| tests.unit.test_anchors.test_absolute_placement_and_relative_move | passed | 0.001 |
| tests.unit.test_anchors.test_curved_bounds_after_orientation | passed | 0.001 |
| tests.unit.test_anchors.test_invalid_anchor&#91;not_an_anchor&#93; | passed | 0.001 |
| tests.unit.test_anchors.test_invalid_anchor&#91;inner_bottom&#93; | passed | 0.000 |
| tests.unit.test_anchors.test_invalid_anchor&#91;value2&#93; | passed | 0.000 |
| tests.unit.test_anchors.test_invalid_absolute_placement | passed | 0.002 |
| tests.unit.test_anchors.test_composite_inherits_authored_left_origin | passed | 0.003 |
| tests.unit.test_attachment.test_named_references_follow_original_cylinder_axis | passed | 0.001 |
| tests.unit.test_attachment.test_attachment_preserves_owner_and_rotates_references | passed | 0.002 |
| tests.unit.test_attachment.test_attachment_maps_noncenter_constructor_origin | passed | 0.002 |
| tests.unit.test_attachment.test_attachment_axis_and_native_binding | passed | 0.002 |
| tests.unit.test_attachment.test_cartesian_box_mating_and_sphere | passed | 0.001 |
| tests.unit.test_attachment.test_diagonal_frame_mating | passed | 0.001 |
| tests.unit.test_attachment.test_reference_ownership_and_explicit_scope | passed | 0.003 |
| tests.unit.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = Box(1, 2, 3)-2&#93; | passed | 0.004 |
| tests.unit.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = a.move(x=4)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = Box(2, 3, 4); c = a + b-1&#93; | passed | 0.003 |
| tests.unit.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = a; c = a.move(x=4)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = Box(2, 3, 4).on(a.top)-2&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;Rectangle2D(4, 4).extrude(2)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;(Rectangle2D(4, 4) - Circle2D(d=2)).extrude(2)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;with Sketch() as sketch:\n    Rectangle2D(4, 4)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;with Sketch() as sketch:\n    Rectangle2D(4, 4)\nsketch.extrude(2)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_implicit_roots&#91;Box(1, 2, 3); model = Box(2, 3, 4)-1&#93; | passed | 0.002 |
| tests.unit.test_authoring.test_collection_resets_on_error | passed | 0.008 |
| tests.unit.test_backend.test_composite_binds_observed_target | passed | 0.003 |
| tests.unit.test_backend.test_invalid_join_result | passed | 0.002 |
| tests.unit.test_backend.test_lifecycle_and_reopen | passed | 0.001 |
| tests.unit.test_backend.test_unsupported_geometry_does_not_send_commands | passed | 0.001 |
| tests.unit.test_backend.test_missing_runtime | passed | 0.002 |
| tests.unit.test_backend.test_real_session_validates_scripted_responses&#91;not JSON-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_backend.test_real_session_validates_scripted_responses&#91;response1-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_backend.test_real_session_validates_scripted_responses&#91;response2-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.unit.test_backend.test_connector_rejects_unexpected_and_unused_messages | passed | 0.002 |
| tests.unit.test_backend.test_original_error_survives_unused_fixture | passed | 0.002 |
| tests.unit.test_backend.test_invalid_fixture | passed | 0.000 |
| tests.unit.test_backend.test_split_boolean_body_changes | passed | 0.001 |
| tests.unit.test_backend.test_composite_tool_consumes_only_observed_tool | passed | 0.004 |
| tests.unit.test_basic_2d.test_native_command_contract&#91;profile0-sketch.rectangle.rounded-params0&#93; | passed | 0.001 |
| tests.unit.test_basic_2d.test_native_command_contract&#91;profile1-sketch.ellipse-params1&#93; | passed | 0.001 |
| tests.unit.test_basic_2d.test_native_command_contract&#91;profile2-sketch.polygon.circumscribed-params2&#93; | passed | 0.001 |
| tests.unit.test_basic_2d.test_native_command_contract&#91;profile3-sketch.polygon.circumscribed-params3&#93; | passed | 0.001 |
| tests.unit.test_basic_2d.test_polygon_invalid&#91;kwargs0&#93; | passed | 0.000 |
| tests.unit.test_basic_2d.test_polygon_invalid&#91;kwargs1&#93; | passed | 0.000 |
| tests.unit.test_basic_2d.test_polygon_invalid&#91;kwargs2&#93; | passed | 0.000 |
| tests.unit.test_basic_2d.test_polygon_invalid&#91;kwargs3&#93; | passed | 0.001 |
| tests.unit.test_basic_2d.test_shape2d_collection_and_validation | passed | 0.001 |
| tests.unit.test_basic_3d.test_invalid_cone&#91;kwargs0&#93; | passed | 0.000 |
| tests.unit.test_basic_3d.test_invalid_cone&#91;kwargs1&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_invalid_cone&#91;kwargs2&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_invalid_torus&#91;0-5&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_invalid_torus&#91;30-0&#93; | passed | 0.000 |
| tests.unit.test_basic_3d.test_invalid_torus&#91;5-5&#93; | passed | 0.000 |
| tests.unit.test_basic_3d.test_invalid_torus&#91;5-6&#93; | passed | 0.000 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-center&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-bottom&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-top&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-front_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;0-back_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-center&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-front_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;10-back_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-center&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-front_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;40-back_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-center&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-left&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-top&#93; | passed | 0.001 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-front_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_bottom&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_top&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_top_left&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_oriented_cone_bounds&#91;60-back_top_right&#93; | passed | 0.002 |
| tests.unit.test_basic_3d.test_torus_bottom_symbolic_native_center | passed | 0.001 |
| tests.unit.test_basic_3d.test_frustum_axis_x_center | passed | 0.001 |
| tests.unit.test_body_names.test_authored_names_without_backend | passed | 0.001 |
| tests.unit.test_body_names.test_name_propagation | passed | 0.001 |
| tests.unit.test_body_names.test_copy_and_rename_root_semantics | passed | 0.001 |
| tests.unit.test_body_names.test_invalid_body_name&#91;&#93; | passed | 0.001 |
| tests.unit.test_body_names.test_invalid_body_name&#91; &#93; | passed | 0.000 |
| tests.unit.test_body_names.test_invalid_body_name&#91;aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa&#93; | passed | 0.001 |
| tests.unit.test_body_names.test_invalid_body_name&#91;3&#93; | passed | 0.000 |
| tests.unit.test_body_names.test_stale_copy_source_rejected | passed | 0.001 |
| tests.unit.test_body_names.test_copy_is_native_not_a_second_source_realization | passed | 0.001 |
| tests.unit.test_body_names.test_copy_precedes_later_source_cut | passed | 0.001 |
| tests.unit.test_body_names.test_equal_shapes_are_distinct_copy_sources | passed | 0.001 |
| tests.unit.test_body_names.test_explicit_copy_selection_removes_only_source | passed | 0.001 |
| tests.unit.test_body_names.test_duplicate_explicit_final_names_are_rejected | passed | 0.001 |
| tests.unit.test_body_names.test_invalid_native_copy_or_rename_response&#91;4-changes0&#93; | passed | 0.004 |
| tests.unit.test_body_names.test_invalid_native_copy_or_rename_response&#91;4-changes1&#93; | passed | 0.004 |
| tests.unit.test_body_names.test_invalid_native_copy_or_rename_response&#91;4-changes2&#93; | passed | 0.004 |
| tests.unit.test_body_names.test_invalid_native_copy_or_rename_response&#91;5-changes3&#93; | passed | 0.004 |
| tests.unit.test_body_names.test_cross_group_copy_is_not_rebuilt | passed | 0.004 |
| tests.unit.test_body_names.test_copy_within_component_is_one_native_source | passed | 0.001 |
| tests.unit.test_boolean.test_composite_preserves_order | passed | 0.001 |
| tests.unit.test_boolean.test_invalid_operand_and_direct_ir | passed | 0.002 |
| tests.unit.test_boolean.test_ordered_cut_and_intersection | passed | 0.001 |
| tests.unit.test_box.test_box_intent | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-BoxIR&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-Box&#93; | passed | 0.001 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;min-values0-2&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;max-values1-6&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;sqrt-values2-3&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;abs-values3-4&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;round-values4-3&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;floor-values5-3&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_literal_and_symbolic_math&#91;atan-values6-45&#93; | passed | 0.001 |
| tests.unit.test_cadmath.test_function_roles_and_native_expressions | passed | 0.001 |
| tests.unit.test_cadmath.test_atan_role_is_angle | passed | 0.001 |
| tests.unit.test_cadmath.test_sqrt_requires_unitless_input | passed | 0.000 |
| tests.unit.test_cadmath.test_round_matches_cad_tie_convention&#91;2.5-3&#93; | passed | 0.000 |
| tests.unit.test_cadmath.test_round_matches_cad_tie_convention&#91;-2.5--3&#93; | passed | 0.000 |
| tests.unit.test_cadmath.test_round_matches_cad_tie_convention&#91;2.49-2&#93; | passed | 0.001 |
| tests.unit.test_commands.test_native_box_command | passed | 0.000 |
| tests.unit.test_component.test_component_direct_context | passed | 0.000 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A"):\n    pass&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A") as c:\n    Box(1, 2, 3)\nwith c:\n    Box(1, 2, 3)&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;a = Box(1, 2, 3)\nwith Component("A"):\n    a.move(x=3)&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A"):\n    a = Box(1, 2, 3)\na.move(x=3)&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;a = Box(1, 2, 3)\nwith Component("A"):\n    Box(1, 2, 3).on(a.top)&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A"):\n    Rectangle2D(1, 2)&#93; | passed | 0.001 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component(""):\n    Box(1, 2, 3)&#93; | passed | 0.001 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A") as c:\n    Box(1, 2, 3)\nBox(1, 2, 3) + c&#93; | passed | 0.002 |
| tests.unit.test_component.test_failed_scope_restores_root | passed | 0.002 |
| tests.unit.test_component.test_explicit_component_selection | passed | 0.002 |
| tests.unit.test_component_decorator.test_constructor_and_single_shape | passed | 0.001 |
| tests.unit.test_component_decorator.test_declaration_does_not_author_geometry | passed | 0.002 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;return 123&#93; | passed | 0.002 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;return foreign&#93; | passed | 0.002 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;a = Box(1, 2, 3); Box(2, 3, 4); return a&#93; | passed | 0.002 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;pass&#93; | passed | 0.002 |
| tests.unit.test_component_decorator.test_failed_build_restores_root | passed | 0.002 |
| tests.unit.test_component_decorator.test_invalid_class | passed | 0.001 |
| tests.unit.test_component_parameters.test_explicit_constructor_root | passed | 0.002 |
| tests.unit.test_component_parameters.test_inherited_fields_and_fixed_constants | passed | 0.002 |
| tests.unit.test_component_parameters.test_ordinary_component_calls_keep_fixed_defaults | passed | 0.002 |
| tests.unit.test_component_parameters.test_parent_and_local_identity | passed | 0.003 |
| tests.unit.test_component_parameters.test_component_root_diagnostics | passed | 0.002 |
| tests.unit.test_component_parameters.test_invalid_fields&#91;Plate(80, width_mm=70)&#93; | passed | 0.003 |
| tests.unit.test_component_parameters.test_invalid_fields&#91;Plate(other=70)&#93; | passed | 0.002 |
| tests.unit.test_component_parameters.test_distinct_local_parameters_cannot_share_name | passed | 0.002 |
| tests.unit.test_component_parameters.test_root_preserves_passed_parameter_identity | passed | 0.002 |
| tests.unit.test_component_parameters.test_nested_constructor_inputs_remain_ordinary | passed | 0.002 |
| tests.unit.test_composite_reference.test_composite_join_preserves_exact_symbolic_support | passed | 0.002 |
| tests.unit.test_composite_reference.test_local_top_projects_actual_plane_points_and_explicit_face_stays_strict | passed | 0.001 |
| tests.unit.test_composite_reference.test_composite_top_fails_closed&#91;None-FACE_PICK_UNAVAILABLE&#93; | passed | 0.001 |
| tests.unit.test_composite_reference.test_composite_top_fails_closed&#91;point1-AMBIGUOUS_FACE&#93; | passed | 0.001 |
| tests.unit.test_composite_reference.test_composite_attachment_never_falls_back_to_numeric_geometry | passed | 0.003 |
| tests.unit.test_contour.test_names_and_movement | passed | 0.001 |
| tests.unit.test_contour.test_one_native_draw_command&#91;4&#93; | passed | 0.001 |
| tests.unit.test_contour.test_one_native_draw_command&#91;20&#93; | passed | 0.001 |
| tests.unit.test_contour.test_one_native_draw_command&#91;100&#93; | passed | 0.003 |
| tests.unit.test_contour.test_one_native_draw_command&#91;1000&#93; | passed | 0.026 |
| tests.unit.test_contour.test_invalid_vertices&#91;points0&#93; | passed | 0.001 |
| tests.unit.test_contour.test_invalid_vertices&#91;points1&#93; | passed | 0.000 |
| tests.unit.test_contour.test_invalid_vertices&#91;points2&#93; | passed | 0.000 |
| tests.unit.test_contour.test_invalid_vertices&#91;points3&#93; | passed | 0.000 |
| tests.unit.test_contour.test_duplicate_explicit_names | passed | 0.001 |
| tests.unit.test_contour.test_unnamed_vertices_and_edges | passed | 0.001 |
| tests.unit.test_contour.test_inline_vertex_name_collision | passed | 0.000 |
| tests.unit.test_curved_primitives.test_neutral_primitives | passed | 0.001 |
| tests.unit.test_curved_primitives.test_vector_direction_scaling&#91;1e-300&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_vector_direction_scaling&#91;1.0&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_vector_direction_scaling&#91;1e+300&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;True&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;1&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;None&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;inf&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;axis0&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;x&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;bad&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;axis3&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;None&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;0&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;-1&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;True&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;None&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;10&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;inf&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_curved_primitives.test_diagonal_cylinder_center_and_direction | passed | 0.001 |
| tests.unit.test_curved_slots.test_symbolic_radius_and_sweep | passed | 0.001 |
| tests.unit.test_curved_slots.test_invalid_sweep&#91;0&#93; | passed | 0.000 |
| tests.unit.test_curved_slots.test_invalid_sweep&#91;360&#93; | passed | 0.000 |
| tests.unit.test_curved_slots.test_invalid_sweep&#91;359&#93; | passed | 0.000 |
| tests.unit.test_curved_slots.test_collinear_points | passed | 0.000 |
| tests.unit.test_curved_slots.test_end_direction | passed | 0.000 |
| tests.unit.test_curved_slots.test_symbolic_through_point_is_not_silently_baked | passed | 0.000 |
| tests.unit.test_curved_slots.test_major_clockwise_arc | passed | 0.000 |
| tests.unit.test_curved_slots.test_width_cannot_collapse_inner_radius | passed | 0.000 |
| tests.unit.test_dimensioned_constants.test_dimensioned_constant_pattern_count | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_MM-100-100&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_CM-10-100&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_M-0.1-100&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_IN-2-50.8&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_FT-1-304.8&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;ANGLE_DEG-90-90&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_module_constant_canonical_number&#91;ANGLE_RAD-1.5707963267948966-90&#93; | passed | 0.002 |
| tests.unit.test_dimensioned_constants.test_constant_parameter_display_units_are_not_double_scaled | passed | 0.001 |
| tests.unit.test_dimensioned_constants.test_incompatible_dimensioned_constant_rejected | passed | 0.001 |
| tests.unit.test_dimensioned_constants.test_global_constant_usable_in_function_root | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_exact_hole_not_geometrically_equal_new_operand | passed | 0.002 |
| tests.unit.test_direct_pattern_sources.test_earlier_cut_not_last_operation_and_explicit_cut_result | passed | 0.002 |
| tests.unit.test_direct_pattern_sources.test_attached_through_all_extrude_is_applied_operation_not_tool_body | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;linear&#93; | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;rectangular&#93; | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;circular&#93; | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;path&#93; | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_unapplied_unrelated_and_multiply_applied_source_are_rejected | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_model_authoring_csg_root_does_not_require_model_variable | passed | 0.003 |
| tests.unit.test_edge_modifiers.test_fillet_preserves_source_and_selection | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_invalid_radius&#91;0&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_invalid_radius&#91;-1&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_invalid_radius&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_invalid_radius&#91;True&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_empty_selection_rejected | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_select_edges_excludes_seams_and_includes_hole_rim | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_consumer_cardinal_pair_and_direction_ir | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_group_selection_with_curved_adjacency | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_invalid_chamfer_options&#91;options0&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_invalid_chamfer_options&#91;options1&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_invalid_chamfer_options&#91;options2&#93; | passed | 0.000 |
| tests.unit.test_edge_modifiers.test_invalid_chamfer_options&#91;options3&#93; | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_asymmetric_chamfer_intent | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_unqualified_native_flip_is_rejected_before_geometry_plan | passed | 0.001 |
| tests.unit.test_edges_between.test_between_preserves_named_intent_and_reuses_vertex_binding&#91;names0-b&#93; | passed | 0.001 |
| tests.unit.test_edges_between.test_between_preserves_named_intent_and_reuses_vertex_binding&#91;names1-b&#93; | passed | 0.001 |
| tests.unit.test_edges_between.test_between_preserves_named_intent_and_reuses_vertex_binding&#91;names2-a&#93; | passed | 0.001 |
| tests.unit.test_edges_between.test_between_requires_actual_authored_adjacency&#91;names0&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_between_requires_actual_authored_adjacency&#91;names1&#93; | passed | 0.001 |
| tests.unit.test_edges_between.test_between_requires_actual_authored_adjacency&#91;names2&#93; | passed | 0.001 |
| tests.unit.test_edges_between.test_between_requires_two_distinct_exact_names&#91;names0&#93; | passed | 0.000 |
| tests.unit.test_edges_between.test_between_requires_two_distinct_exact_names&#91;names1&#93; | passed | 0.000 |
| tests.unit.test_edges_between.test_between_requires_two_distinct_exact_names&#91;names2&#93; | passed | 0.000 |
| tests.unit.test_edges_between.test_between_does_not_invent_removed_rounded_vertex | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_box_uses_shared_backend_and_observed_identity | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;not JSON-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;&#91;&#93;-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;{"error":"rejected"}-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;{"error":{"code":17,"message":"rejected"}}-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;{"created_bodies":&#91;&#93;,"changed_bodies":&#91;&#93;,"removed_bodies":&#91;&#93;,"bodies":&#91;&#93;}-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_embedded_connector.test_permission_denial_and_guest_scope | passed | 0.000 |
| tests.unit.test_embedded_connector.test_embedded_backend_import_and_execute_without_os_adapters | passed | 0.468 |
| tests.unit.test_embedded_connector.test_timeline_inspection_preserves_nullable_feature_diagnostics | passed | 0.000 |
| tests.unit.test_extrude.test_extent_intent&#91;40-None-bounds0&#93; | passed | 0.001 |
| tests.unit.test_extrude.test_extent_intent&#91;-40-None-bounds1&#93; | passed | 0.001 |
| tests.unit.test_extrude.test_extent_intent&#91;40-negative-bounds2&#93; | passed | 0.001 |
| tests.unit.test_extrude.test_extent_intent&#91;40-both-bounds3&#93; | passed | 0.001 |
| tests.unit.test_extrude.test_extent_intent&#91;distance4-None-bounds4&#93; | passed | 0.001 |
| tests.unit.test_extrude.test_preserve_source_and_symmetry | passed | 0.001 |
| tests.unit.test_extrude.test_explicit_sketch | passed | 0.000 |
| tests.unit.test_extrude.test_invalid_extent&#91;0-None&#93; | passed | 0.001 |
| tests.unit.test_extrude.test_invalid_extent&#91;True-None&#93; | passed | 0.000 |
| tests.unit.test_extrude.test_invalid_extent&#91;nan-None&#93; | passed | 0.000 |
| tests.unit.test_extrude.test_invalid_extent&#91;distance3-None&#93; | passed | 0.000 |
| tests.unit.test_extrude.test_invalid_extent&#91;distance4-None&#93; | passed | 0.000 |
| tests.unit.test_extrude.test_invalid_extent&#91;distance5-both&#93; | passed | 0.000 |
| tests.unit.test_extrude.test_invalid_extent&#91;-40-negative&#93; | passed | 0.000 |
| tests.unit.test_face_extrusion.test_explicit_through_subtraction | passed | 0.002 |
| tests.unit.test_face_extrusion.test_through_requires_face_and_no_other_extent | passed | 0.002 |
| tests.unit.test_faces.test_face_is_neutral_and_does_not_consume_root | passed | 0.001 |
| tests.unit.test_faces.test_native_pick_is_not_centroid | passed | 0.000 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces0-FACE_NOT_FOUND&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces1-FACE_NOT_FOUND&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces2-AMBIGUOUS_FACE&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces3-FACE_PICK_UNAVAILABLE&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces4-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_faces.test_native_body_identity_required | passed | 0.001 |
| tests.unit.test_faces.test_local_hole_selection_uses_actual_modified_receiver | passed | 0.001 |
| tests.unit.test_faces.test_local_cylinder_axis_is_not_component_top | passed | 0.000 |
| tests.unit.test_faces.test_unqualified_composite_reference_is_backend_failure | passed | 0.001 |
| tests.unit.test_hole.test_native_hole_plan&#91;None&#93; | passed | 0.001 |
| tests.unit.test_hole.test_native_hole_plan&#91;4&#93; | passed | 0.001 |
| tests.unit.test_hole.test_parameter_and_named_hole | passed | 0.001 |
| tests.unit.test_hole.test_invalid_hole_diameter&#91;0&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_hole_diameter&#91;-1&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_hole_diameter&#91;True&#93; | passed | 0.000 |
| tests.unit.test_hole.test_hole_requires_placement_but_direction_can_be_unresolved | passed | 0.001 |
| tests.unit.test_hole.test_native_hole_options&#91;hole0-expected0&#93; | passed | 0.001 |
| tests.unit.test_hole.test_native_hole_options&#91;hole1-expected1&#93; | passed | 0.001 |
| tests.unit.test_hole.test_native_hole_options&#91;hole2-expected2&#93; | passed | 0.001 |
| tests.unit.test_hole.test_face_hole_receiver_identity | passed | 0.001 |
| tests.unit.test_hole.test_radius_alternatives_and_symbolic_identity | passed | 0.001 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;Hole-kwargs0&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;Hole-kwargs1&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;Hole-kwargs2&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;CounterboreHole-kwargs3&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;CounterboreHole-kwargs4&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;CountersinkHole-kwargs5&#93; | passed | 0.000 |
| tests.unit.test_hole.test_invalid_radius_alternatives&#91;ThreadedHole-kwargs6&#93; | passed | 0.000 |
| tests.unit.test_hole.test_hole_application_after_fillet_preserves_exact_receiver | passed | 0.001 |
| tests.unit.test_hole.test_hole_family_is_owned_by_primitives3d | passed | 0.000 |
| tests.unit.test_hole.test_extent_contract_across_hole_family&#91;Hole-options0&#93; | passed | 0.001 |
| tests.unit.test_hole.test_extent_contract_across_hole_family&#91;CounterboreHole-options1&#93; | passed | 0.001 |
| tests.unit.test_hole.test_extent_contract_across_hole_family&#91;CountersinkHole-options2&#93; | passed | 0.001 |
| tests.unit.test_hole.test_extent_contract_across_hole_family&#91;ThreadedHole-options3&#93; | passed | 0.001 |
| tests.unit.test_hole_entry.test_native_entry_requires_observed_face_interior | passed | 0.001 |
| tests.unit.test_hole_entry.test_native_entry_rejects_missing_actual_intersection | passed | 0.000 |
| tests.unit.test_hole_entry.test_entry_rays_only_use_observed_planes_at_requested_point | passed | 0.000 |
| tests.unit.test_loader.test_load_user_dimensions | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;other = 1-MODEL_MISSING&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;model = 1-MODEL_INVALID_TYPE&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;model = (-MODEL_SYNTAX_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Shell-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.003 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Model-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;raise NameError('custom')-MODEL_EXECUTION_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;import nonexistent_forge_test_dependency-MODEL_EXECUTION_ERROR&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Box\nmodel = Box(0, 1, 2)-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.test_loader.test_missing_file | passed | 0.001 |
| tests.unit.test_loader.test_shape_substitution | passed | 0.002 |
| tests.unit.test_loader.test_loader_preserves_helpers_and_python_control_flow | passed | 0.002 |
| tests.unit.test_loader.test_loader_rejects_parameter_reassignment&#91;width_mm = 30&#93; | passed | 0.002 |
| tests.unit.test_loader.test_loader_rejects_parameter_reassignment&#91;width_mm += 2&#93; | passed | 0.002 |
| tests.unit.test_loader.test_loader_rejects_parameter_reassignment&#91;for width_mm in range(2):\n    pass&#93; | passed | 0.002 |
| tests.unit.test_loader.test_num_diagnostics_and_dependency | passed | 0.003 |
| tests.unit.test_logging.test_opt_in_and_collision | passed | 0.005 |
| tests.unit.test_logging.test_load_failure_keeps_diagnostic | passed | 0.003 |
| tests.unit.test_logging.test_native_protocol_evidence_from_scripted_connector&#91;False&#93; | passed | 0.008 |
| tests.unit.test_logging.test_native_protocol_evidence_from_scripted_connector&#91;True&#93; | passed | 0.009 |
| tests.unit.test_logging.test_repeated_sessions_and_invalid_level | passed | 0.004 |
| tests.unit.test_logging.test_malformed_response_and_cleanup_preserve_primary_error | passed | 0.009 |
| tests.unit.test_logging.test_failed_native_session_cannot_continue | passed | 0.010 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;absolute_box&#93; | passed | 0.002 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;cone&#93; | passed | 0.001 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;torus&#93; | passed | 0.001 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;parameter_box&#93; | passed | 0.004 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;sketch_plate&#93; | passed | 0.003 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;extrude_cut&#93; | passed | 0.002 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;parameter_plate&#93; | passed | 0.004 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;component_context&#93; | passed | 0.003 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;parameter_plate_function&#93; | passed | 0.003 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;component_parameter_model&#93; | passed | 0.003 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;component_constructor_model&#93; | passed | 0.003 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;shape_pattern_feature&#93; | passed | 0.005 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;fillet_vertical&#93; | passed | 0.002 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;chamfer_vertical&#93; | passed | 0.002 |
| tests.unit.test_memory_compiler.test_file_and_memory_sources_match&#91;chamfer_asymmetric&#93; | passed | 0.003 |
| tests.unit.test_memory_compiler.test_logical_source_name_and_encoding | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_parameter_diagnostic_preserves_source_name | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_warnings_use_injected_logger | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_errors_have_logical_location&#91;from forge import Box\nmodel = Box(\n-MODEL_SYNTAX_ERROR-2&#93; | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_errors_have_logical_location&#91;from forge import MissingSymbol\n-API_SYMBOL_UNAVAILABLE-1&#93; | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_errors_have_logical_location&#91;raise RuntimeError('failed')\n-MODEL_EXECUTION_ERROR-1&#93; | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_errors_have_logical_location&#91;from forge import Box\nmodel = Box(0, 2, 3)\n-INVALID_DIMENSION-2&#93; | passed | 0.001 |
| tests.unit.test_memory_compiler.test_memory_compile_needs_no_application_io | passed | 0.001 |
| tests.unit.test_memory_compiler.test_minimal_warning_sink | passed | 0.001 |
| tests.unit.test_memory_compiler.test_public_source_loader_text_and_bytes | passed | 0.001 |
| tests.unit.test_memory_compiler.test_source_string_is_never_a_path | passed | 0.002 |
| tests.unit.test_memory_compiler.test_public_source_api_without_standalone_imports | passed | 0.272 |
| tests.unit.test_mirror.test_mirror_origin_and_immutable_source&#91;XY-expected0&#93; | passed | 0.001 |
| tests.unit.test_mirror.test_mirror_origin_and_immutable_source&#91;XZ-expected1&#93; | passed | 0.001 |
| tests.unit.test_mirror.test_mirror_origin_and_immutable_source&#91;YZ-expected2&#93; | passed | 0.001 |
| tests.unit.test_mirror.test_mirror_replaces_root | passed | 0.001 |
| tests.unit.test_mirror.test_invalid_mirror_plane | passed | 0.001 |
| tests.unit.test_mirror.test_cross_component_mirror | passed | 0.002 |
| tests.unit.test_mirror.test_invalid_mirror_results&#91;4-changes0&#93; | passed | 0.004 |
| tests.unit.test_mirror.test_invalid_mirror_results&#91;4-changes1&#93; | passed | 0.003 |
| tests.unit.test_mirror.test_invalid_mirror_results&#91;5-changes2&#93; | passed | 0.003 |
| tests.unit.test_mirror.test_invalid_mirror_results&#91;5-changes3&#93; | passed | 0.003 |
| tests.unit.test_mitcad_adapter.test_preflight_retains_exact_source_chain_and_scalar | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model0&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model1&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model2&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model3&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model4&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_actual_face_aliases_use_shared_ambiguity_policy | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_mitcad_tool_payload_validation&#91;payload0-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_mitcad_tool_payload_validation&#91;payload1-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_mitcad_tool_payload_validation&#91;payload2-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_named_references.test_named_collections | passed | 0.001 |
| tests.unit.test_named_references.test_sketch_extrusion_collections | passed | 0.001 |
| tests.unit.test_named_references.test_named_selector_ownership_and_wildcards | passed | 0.001 |
| tests.unit.test_named_references.test_rounded_segments_include_native_fillet_labels | passed | 0.001 |
| tests.unit.test_named_references.test_named_reference_after_sketch_entity_move | passed | 0.001 |
| tests.unit.test_named_references.test_invalid_and_ambiguous_named_selectors | passed | 0.002 |
| tests.unit.test_native_attachment_plan.test_native_attachment_keeps_nonconsuming_support_and_symbolic_offset | passed | 0.001 |
| tests.unit.test_native_attachment_plan.test_native_alignment_command_uses_structured_exact_frames | passed | 0.000 |
| tests.unit.test_native_edge_adjacency.test_nested_face_history_separator | passed | 0.000 |
| tests.unit.test_native_edge_adjacency.test_ambiguous_or_unresolved_names_are_not_guessed | passed | 0.000 |
| tests.unit.test_nested_components.test_nested_named_decorator_and_lookup | passed | 0.001 |
| tests.unit.test_nested_components.test_three_levels_and_assembly_only | passed | 0.000 |
| tests.unit.test_nested_components.test_duplicate_explicit_labels | passed | 0.001 |
| tests.unit.test_nested_components.test_ambiguous_unnamed_children | passed | 0.001 |
| tests.unit.test_nested_components.test_reserved_constructor_name | passed | 0.001 |
| tests.unit.test_nested_components.test_escaped_child&#91;child.move(x=5)&#93; | passed | 0.002 |
| tests.unit.test_nested_components.test_escaped_child&#91;child.copy()&#93; | passed | 0.002 |
| tests.unit.test_nested_components.test_escaped_child&#91;model = child&#93; | passed | 0.002 |
| tests.unit.test_occurrence.test_linked_identity | passed | 0.001 |
| tests.unit.test_occurrence.test_equal_definitions_not_deduplicated | passed | 0.001 |
| tests.unit.test_occurrence.test_incomplete_and_unresolved_source | passed | 0.000 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;with Component('Other'):\\n    part.copy()&#93; | passed | 0.002 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;with Sketch():\\n    part.copy()&#93; | passed | 0.002 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;model = part.copy()&#93; | passed | 0.002 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;Box(1, 2, 3) + part.copy()&#93; | passed | 0.002 |
| tests.unit.test_operation_ir_ownership.test_boolean_and_source_operations_own_authored_origins | passed | 0.001 |
| tests.unit.test_parameter_geometry.test_reachable_parameters_and_native_expressions | passed | 0.002 |
| tests.unit.test_parameter_geometry.test_infer_unit_and_reject_incompatible_unit | passed | 0.001 |
| tests.unit.test_parameter_geometry.test_distinct_declarations_cannot_alias | passed | 0.000 |
| tests.unit.test_parameter_publication.test_derived_and_private_values_keep_dependencies | passed | 0.002 |
| tests.unit.test_parameter_publication.test_explicit_dependent_and_alias_identity | passed | 0.001 |
| tests.unit.test_parameter_publication.test_dimensioned_constant_alias_is_not_an_input | passed | 0.001 |
| tests.unit.test_parameter_publication.test_authoring_guide_examples_are_executable | passed | 0.013 |
| tests.unit.test_parameter_sketch_move.test_parametric_sketch_entity_move | passed | 0.001 |
| tests.unit.test_parameter_sketch_move.test_independent_rectangle_move_retains_corner_dependency | passed | 0.001 |
| tests.unit.test_parameter_transforms.test_symbolic_move_preserves_zero_default_and_native_history | passed | 0.001 |
| tests.unit.test_parameter_transforms.test_symbolic_rotation_uses_degree_role_and_authored_pivot | passed | 0.001 |
| tests.unit.test_parameter_transforms.test_symbolic_absolute_position | passed | 0.001 |
| tests.unit.test_parameter_transforms.test_symbolic_angle_cannot_be_a_length | passed | 0.001 |
| tests.unit.test_parameter_units.test_length_unit_intent&#91;cm-6-60&#93; | passed | 0.001 |
| tests.unit.test_parameter_units.test_length_unit_intent&#91;m-0.06-60&#93; | passed | 0.001 |
| tests.unit.test_parameter_units.test_length_unit_intent&#91;in-2-50.8&#93; | passed | 0.001 |
| tests.unit.test_parameter_units.test_length_unit_intent&#91;ft-1-304.8&#93; | passed | 0.001 |
| tests.unit.test_parameter_units.test_derived_display_unit_does_not_rescale_canonical_expression | passed | 0.001 |
| tests.unit.test_parameter_units.test_radians_use_canonical_degrees_in_rotation | passed | 0.001 |
| tests.unit.test_parameters.test_expression_preserves_named_dependencies | passed | 0.001 |
| tests.unit.test_parameters.test_explicit_control_flow_and_units | passed | 0.001 |
| tests.unit.test_parameters.test_preprocessor_keeps_ordinary_python_scopes | passed | 0.001 |
| tests.unit.test_parameters.test_explicit_parameter_not_rewrapped | passed | 0.000 |
| tests.unit.test_parameters.test_preprocessor_evaluates_rhs_once | passed | 0.000 |
| tests.unit.test_parameters.test_num_returns_plain_numbers_without_mutating_expression | passed | 0.000 |
| tests.unit.test_parameters.test_no_legacy_numeric_snapshot_alias | passed | 0.000 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-center&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-front_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;box-back_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-center&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-front_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;sphere-back_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-center&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-front_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_z-back_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-center&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-front_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-center&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_top_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_symbolic_center_retains_correct_initial_extent | passed | 0.002 |
| tests.unit.test_parametric_placement.test_symbolic_reference_orientation_does_not_read_numeric_bounds | passed | 0.001 |
| tests.unit.test_parametric_placement.test_numeric_only_relative_placement_reports_backend_limitation | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_script_retains_planar_dimensions_and_extrusion | passed | 0.003 |
| tests.unit.test_parametric_sketch.test_symbolic_extrusion_direction&#91;None-positive&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_extrusion_direction&#91;both-symmetric&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_extrusion_direction&#91;negative-negative&#93; | passed | 0.000 |
| tests.unit.test_parametric_sketch.test_direct_symbolic_rectangle | passed | 0.000 |
| tests.unit.test_parametric_sketch.test_symbolic_contour_coordinates_and_radius&#91;polygon&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_contour_coordinates_and_radius&#91;path&#93; | passed | 0.001 |
| tests.unit.test_path.test_equivalent_absolute_relative_and_polygon | passed | 0.001 |
| tests.unit.test_path.test_arc_names_and_batched_straight_runs | passed | 0.001 |
| tests.unit.test_path.test_absolute_arc_matches_relative | passed | 0.001 |
| tests.unit.test_path.test_invalid_path&#91;elements0&#93; | passed | 0.000 |
| tests.unit.test_path.test_invalid_path&#91;elements1&#93; | passed | 0.000 |
| tests.unit.test_path.test_invalid_path&#91;elements2&#93; | passed | 0.001 |
| tests.unit.test_path.test_invalid_path&#91;elements3&#93; | passed | 0.001 |
| tests.unit.test_placement.test_pose_order_and_absolute_position | passed | 0.001 |
| tests.unit.test_placement.test_explicit_component_selection | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement&#91;part.move(x=float('inf'))&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement&#91;part.rotate(z=True)&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement&#91;part.at(rotation=(0, 1))&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement&#91;with Component('Other'):\\n    part.move(x=5)&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement&#91;with Sketch():\\n    part.rotate(z=90)&#93; | passed | 0.002 |
| tests.unit.test_placement.test_outside_scope_and_forward_target | passed | 0.000 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;X-part&#93; | passed | 0.005 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;X-copy&#93; | passed | 0.004 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Y-part&#93; | passed | 0.021 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Y-copy&#93; | passed | 0.005 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Z-part&#93; | passed | 0.004 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Z-copy&#93; | passed | 0.005 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;angle=45-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;angle=45-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, 45, x=0-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, 45, x=0-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;axis=Axis.Z, angle=45, z=0-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;axis=Axis.Z, angle=45, z=0-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;45, 0-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;45, 0-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;'Z', 45-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;'Z', 45-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, True-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, True-copy&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;z=float('nan')-part&#93; | passed | 0.002 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;z=float('nan')-copy&#93; | passed | 0.002 |
| tests.unit.test_primitive_ir_ownership.test_primitive_owns_neutral_support&#91;shape0-extent0&#93; | passed | 0.001 |
| tests.unit.test_primitive_ir_ownership.test_primitive_owns_neutral_support&#91;shape1-extent1&#93; | passed | 0.001 |
| tests.unit.test_primitive_ir_ownership.test_primitive_owns_neutral_support&#91;shape2-extent2&#93; | passed | 0.001 |
| tests.unit.test_primitive_ir_ownership.test_primitive_owns_neutral_support&#91;shape3-extent3&#93; | passed | 0.000 |
| tests.unit.test_primitive_ir_ownership.test_primitive_owns_neutral_support&#91;shape4-extent4&#93; | passed | 0.000 |
| tests.unit.test_primitive_ir_ownership.test_symbolic_support_retains_authored_parameter | passed | 0.000 |
| tests.unit.test_profile_ir_ownership.test_profile_owners_preserve_identity_and_serialization | passed | 0.001 |
| tests.unit.test_profile_ir_ownership.test_target_dependent_primitive_keeps_receiver_and_type_identity | passed | 0.001 |
| tests.unit.test_profile_selection.test_point_selection | passed | 0.001 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points0&#93; | passed | 0.000 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points1&#93; | passed | 0.000 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points2&#93; | passed | 0.000 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points3&#93; | passed | 0.000 |
| tests.unit.test_profile_selection.test_pattern_subset_and_complement | passed | 0.001 |
| tests.unit.test_profile_selection.test_other_sketch_is_rejected | passed | 0.000 |
| tests.unit.test_profiles.test_independent_planar_values_and_operators | passed | 0.001 |
| tests.unit.test_profiles.test_independent_move_returns_new_value | passed | 0.000 |
| tests.unit.test_profiles.test_boolean_is_not_contour_collection | passed | 0.001 |
| tests.unit.test_profiles.test_reject_mixed_dimensions | passed | 0.001 |
| tests.unit.test_profiles.test_load_profile_expression | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_defaults_overrides_and_helpers | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_existing_parameter_identity | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_ordinary_bare_call_and_private_arguments | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_arguments_and_root_called_once | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_root_diagnostics | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_invalid_root&#91;def plate(*args):\n    return Box(1, 2, 3)\nmodel = plate(1)\n-ROOT_VARIADIC_ARGUMENTS&#93; | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_invalid_root&#91;def plate(width_mm):\n    return Box(width_mm, 2, 3)\nmodel = plate()\n-ROOT_ARGUMENTS_INVALID&#93; | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_invalid_root&#91;width_mm = 10\ndef plate(width_mm=20):\n    return Box(width_mm, 2, 3)\nmodel = plate()\n-PARAMETER_NAME_CONFLICT&#93; | passed | 0.002 |
| tests.unit.test_root_parameter_binding.test_invalid_root&#91;def plate(width_mm=20):\n    return Box(width_mm, 2, 3)\nmodel = plate()\nmodel = Box(1, 2, 3)\n-AMBIGUOUS_MODEL_ROOT&#93; | passed | 0.001 |
| tests.unit.test_root_parameter_binding.test_invalid_root&#91;def plate(width_mm=20):\n    return Box(width_mm, 2, 3)\nplate = lambda: Box(1, 2, 3)\nmodel = plate()\n-AMBIGUOUS_MODEL_ROOT&#93; | passed | 0.001 |
| tests.unit.test_root_parameter_binding.test_decorated_functions_are_not_rewritten | passed | 0.002 |
| tests.unit.test_rotate.test_rotation_preserves_authored_origin_and_name | passed | 0.001 |
| tests.unit.test_rotate.test_zero_rotation_is_noop | passed | 0.000 |
| tests.unit.test_rotate.test_invalid_angles&#91;inf&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_invalid_angles&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_rotate.test_invalid_angles&#91;45&#93; | passed | 0.000 |
| tests.unit.test_rotate.test_invalid_angles&#91;True&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_matrix_fixes_moved_pivot | passed | 0.000 |
| tests.unit.test_rotate.test_ordered_xyz_matrix | passed | 0.000 |
| tests.unit.test_rotate.test_rotate_copy_keeps_source_realization_single | passed | 0.001 |
| tests.unit.test_rotate.test_invalid_native_rotation_response&#91;changes0&#93; | passed | 0.003 |
| tests.unit.test_rotate.test_invalid_native_rotation_response&#91;changes1&#93; | passed | 0.003 |
| tests.unit.test_rotate.test_invalid_native_rotation_response&#91;changes2&#93; | passed | 0.003 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;0-X-x&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;0-Y-y&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;0-Z-z&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;45-X-x&#93; | passed | 0.002 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;45-Y-y&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;45-Z-z&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;-90-X-x&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;-90-Y-y&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_axis_angle_and_xyz_forms_are_identical&#91;-90-Z-z&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_invalid_rotation_call_forms&#91;args0-kwargs0&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_invalid_rotation_call_forms&#91;args1-kwargs1&#93; | passed | 0.000 |
| tests.unit.test_rotate.test_invalid_rotation_call_forms&#91;args2-kwargs2&#93; | passed | 0.001 |
| tests.unit.test_rotate.test_invalid_rotation_call_forms&#91;args3-kwargs3&#93; | passed | 0.000 |
| tests.unit.test_rotate.test_invalid_rotation_call_forms&#91;args4-kwargs4&#93; | passed | 0.000 |
| tests.unit.test_rotate.test_invalid_rotation_call_forms&#91;args5-kwargs5&#93; | passed | 0.000 |
| tests.unit.test_rotate.test_positional_xyz_is_not_accepted | passed | 0.000 |
| tests.unit.test_round_dimensions.test_sphere_retains_legacy_positional_radius | passed | 0.000 |
| tests.unit.test_round_dimensions.test_radius_diameter_equivalent_intent | passed | 0.001 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs0&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs1&#93; | passed | 0.001 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs2&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs3&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs4&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs5&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs6&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs7&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs8&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs9&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cylinder-kwargs10&#93; | passed | 0.001 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cylinder-kwargs11&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cylinder-kwargs12&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs13&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs14&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs15&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs16&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs17&#93; | passed | 0.000 |
| tests.unit.test_round_dimensions.test_symbolic_size_conversion_retains_parameter_identity | passed | 0.001 |
| tests.unit.test_rounded_contour.test_native_fillet_plan_and_names | passed | 0.001 |
| tests.unit.test_rounded_contour.test_bad_radius&#91;0&#93; | passed | 0.000 |
| tests.unit.test_rounded_contour.test_bad_radius&#91;-1&#93; | passed | 0.001 |
| tests.unit.test_rounded_contour.test_bad_radius&#91;inf&#93; | passed | 0.000 |
| tests.unit.test_rounded_contour.test_generated_label_collision | passed | 0.001 |
| tests.unit.test_rounded_contour.test_mixed_inline_names_and_radii | passed | 0.001 |
| tests.unit.test_session_notifications.test_notifications_are_not_responses | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message0&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message1&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message2&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message3&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message4&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message5&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;message6&#93; | passed | 0.001 |
| tests.unit.test_session_notifications.test_notification_flood_is_bounded | passed | 0.011 |
| tests.unit.test_shape_patterns.test_grid_plane_and_count | passed | 0.001 |
| tests.unit.test_shape_patterns.test_named_cut_is_distinct_from_body | passed | 0.001 |
| tests.unit.test_shape_patterns.test_wrong_feature_owner | passed | 0.001 |
| tests.unit.test_shape_patterns.test_empty_feature | passed | 0.000 |
| tests.unit.test_shape_patterns.test_terminal_body_pattern | passed | 0.001 |
| tests.unit.test_shape_patterns.test_solid_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | passed | 0.001 |
| tests.unit.test_shape_patterns.test_solid_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | passed | 0.001 |
| tests.unit.test_shape_patterns.test_solid_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | passed | 0.001 |
| tests.unit.test_shape_patterns.test_old_solid_alignment_is_rejected&#91;left&#93; | passed | 0.000 |
| tests.unit.test_shape_patterns.test_old_solid_alignment_is_rejected&#91;right&#93; | passed | 0.000 |
| tests.unit.test_shape_patterns.test_old_solid_alignment_is_rejected&#91;invalid&#93; | passed | 0.000 |
| tests.unit.test_shared_backend_execution.test_opaque_identity_lifecycle_and_owner_scope | passed | 0.001 |
| tests.unit.test_shared_backend_execution.test_copy_retains_source_and_split_requires_single_operand | passed | 0.001 |
| tests.unit.test_shared_backend_execution.test_reject_stale_duplicate_and_missing_results | passed | 0.002 |
| tests.unit.test_shared_backend_references.test_planar_policy_has_no_native_handle_assumptions | passed | 0.000 |
| tests.unit.test_shared_backend_references.test_shared_policy_fails_closed&#91;normals0-FACE_NOT_FOUND&#93; | passed | 0.001 |
| tests.unit.test_shared_backend_references.test_shared_policy_fails_closed&#91;normals1-AMBIGUOUS_FACE&#93; | passed | 0.001 |
| tests.unit.test_shared_backend_references.test_shared_policy_fails_closed&#91;normals2-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_sketch_context.test_sketch_collects_each_entity_once | passed | 0.001 |
| tests.unit.test_sketch_context.test_context_restored_on_error | passed | 0.001 |
| tests.unit.test_sketch_context.test_invalid_entity_does_not_register | passed | 0.000 |
| tests.unit.test_sketch_context.test_loader_accepts_sketch | passed | 0.002 |
| tests.unit.test_sketch_patterns.test_typed_grid_and_derived_count | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_circular_and_mirror_chain_retains_source | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_invalid_count&#91;0&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_count&#91;-1&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_count&#91;2.5&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_count&#91;True&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_count&#91;501&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_wrong_owner_and_closed_scope | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_dimension_mismatch_rejected | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_incompatible_ratio_rejected | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_grid_binding_uses_observed_positions_not_return_order | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_invalid_suppression&#91;indices0&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_suppression&#91;indices1&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_suppression&#91;indices2&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_suppression&#91;indices3&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_rectangular_pairs_and_shared_spacing | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_linear_vector_and_local_direction | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_invalid_linear_direction&#91;Z&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_linear_direction&#91;direction1&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_invalid_linear_direction&#91;direction2&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_rectangular_requires_two_counts | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_old_public_alignment_is_rejected&#91;left&#93; | passed | 0.000 |
| tests.unit.test_sketch_patterns.test_old_public_alignment_is_rejected&#91;right&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_old_public_alignment_is_rejected&#91;invalid&#93; | passed | 0.001 |
| tests.unit.test_specialized_translators.test_specialized_box_coordinate_convention | passed | 0.000 |
| tests.unit.test_specialized_translators.test_sketch_translation_is_an_ordered_command_list | passed | 0.000 |
| tests.unit.test_straight_slots.test_slot_measurement_roles&#91;SlotCenterToCenter2D-20&#93; | passed | 0.001 |
| tests.unit.test_straight_slots.test_slot_measurement_roles&#91;SlotOverall2D-20&#93; | passed | 0.000 |
| tests.unit.test_straight_slots.test_slot_measurement_roles&#91;SlotCenterPoint2D-40&#93; | passed | 0.000 |
| tests.unit.test_straight_slots.test_symbolic_straight_slot_keeps_endpoint_and_width_dependencies | passed | 0.001 |
| tests.unit.test_straight_slots.test_symbolic_diagonal_slot_fails_as_backend_limit | passed | 0.000 |
| tests.unit.test_straight_slots.test_degenerate_slots&#91;SlotOverall2D-p00-p10-8&#93; | passed | 0.001 |
| tests.unit.test_straight_slots.test_degenerate_slots&#91;SlotCenterToCenter2D-p01-p11-8&#93; | passed | 0.001 |
| tests.unit.test_straight_slots.test_degenerate_slots&#91;SlotCenterPoint2D-p02-p12-0&#93; | passed | 0.001 |
| tests.unit.test_surface_placement.test_on_uses_local_bottom_and_surface_offsets | passed | 0.002 |
| tests.unit.test_surface_placement.test_on_moved_and_rotated_target | passed | 0.001 |
| tests.unit.test_surface_placement.test_align_preserves_tangents_and_orientation | passed | 0.001 |
| tests.unit.test_surface_placement.test_align_opposed_normals_and_noop | passed | 0.001 |
| tests.unit.test_surface_placement.test_invalid_placement_rejected | passed | 0.002 |
| tests.unit.test_translation.test_box_translation&#91;dimensions0-corner0&#93; | passed | 0.001 |
| tests.unit.test_translation.test_box_translation&#91;dimensions1-corner1&#93; | passed | 0.001 |
| tests.unit.test_translation.test_nested_placement | passed | 0.002 |
| tests.unit.test_translation.test_repeated_body_moves_preserve_history | passed | 0.001 |
| tests.unit.test_translation.test_two_composite_unions_are_not_flattened | passed | 0.001 |
| tests.unit.test_translation.test_plan_multiple_objects | passed | 0.001 |
| tests.unit.test_translation.test_composite_tool_is_not_flattened | passed | 0.001 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets0&#93; | passed | 0.001 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets1&#93; | passed | 0.001 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets2&#93; | passed | 0.001 |
| tests.unit.test_translation_intent.test_move_preserves_composition_order | passed | 0.001 |
| tests.unit.test_translation_intent.test_invalid_move&#91;inf&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;True&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;2&#93; | passed | 0.001 |
| tests.unit.test_translation_intent.test_invalid_move&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&#93; | passed | 0.002 |

Line coverage: **81.0%**

## Raw evidence

- [api-examples/body.copy/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.copy/1.json)
- [api-examples/body.face/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.face/1.json)
- [api-examples/body.face/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.face/2.json)
- [api-examples/body.name/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.name/1.json)
- [api-examples/body.rename/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.rename/1.json)
- [api-examples/body.segments/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.segments/1.json)
- [api-examples/body.vertices/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/body.vertices/1.json)
- [api-examples/booleans.add/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.add/1.json)
- [api-examples/booleans.add/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.add/2.json)
- [api-examples/booleans.cut/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.cut/1.json)
- [api-examples/booleans.cut/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.cut/2.json)
- [api-examples/booleans.cut/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.cut/3.json)
- [api-examples/booleans.cut/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.cut/4.json)
- [api-examples/booleans.cut/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.cut/5.json)
- [api-examples/booleans.cut2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.cut2d/1.json)
- [api-examples/booleans.intersect/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.intersect/1.json)
- [api-examples/booleans.intersect/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.intersect/2.json)
- [api-examples/booleans.intersect/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.intersect/3.json)
- [api-examples/booleans.intersect/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.intersect/4.json)
- [api-examples/booleans.intersect2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.intersect2d/1.json)
- [api-examples/booleans.union/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.union/1.json)
- [api-examples/booleans.union/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.union/2.json)
- [api-examples/booleans.union/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.union/3.json)
- [api-examples/booleans.union/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.union/4.json)
- [api-examples/booleans.union/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.union/5.json)
- [api-examples/booleans.union2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/booleans.union2d/1.json)
- [api-examples/cadmath.abs/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.abs/1.json)
- [api-examples/cadmath.atan/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.atan/1.json)
- [api-examples/cadmath.floor/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.floor/1.json)
- [api-examples/cadmath.max/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.max/1.json)
- [api-examples/cadmath.min/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.min/1.json)
- [api-examples/cadmath.round/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.round/1.json)
- [api-examples/cadmath.sqrt/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/cadmath.sqrt/1.json)
- [api-examples/components.at-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.at-component/1.json)
- [api-examples/components.at-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.at-occurrence/1.json)
- [api-examples/components.child-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.child-component/1.json)
- [api-examples/components.child-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.child-occurrence/1.json)
- [api-examples/components.child-reference/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.child-reference/1.json)
- [api-examples/components.component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.component/1.json)
- [api-examples/components.copy-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.copy-occurrence/1.json)
- [api-examples/components.copy/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.copy/1.json)
- [api-examples/components.decorator/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.decorator/1.json)
- [api-examples/components.decorator/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.decorator/2.json)
- [api-examples/components.move-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.move-component/1.json)
- [api-examples/components.move-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.move-occurrence/1.json)
- [api-examples/components.rotate-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.rotate-component/1.json)
- [api-examples/components.rotate-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/components.rotate-occurrence/1.json)
- [api-examples/features.chamfer/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.chamfer/1.json)
- [api-examples/features.chamfer/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.chamfer/2.json)
- [api-examples/features.extrude-sketch/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/1.json)
- [api-examples/features.extrude-sketch/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/2.json)
- [api-examples/features.extrude-sketch/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/3.json)
- [api-examples/features.extrude-sketch/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/4.json)
- [api-examples/features.extrude-sketch/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/5.json)
- [api-examples/features.extrude-sketch/6.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/6.json)
- [api-examples/features.extrude-sketch/7.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude-sketch/7.json)
- [api-examples/features.extrude/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/1.json)
- [api-examples/features.extrude/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/2.json)
- [api-examples/features.extrude/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/3.json)
- [api-examples/features.extrude/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/4.json)
- [api-examples/features.extrude/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/5.json)
- [api-examples/features.extrude/6.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/6.json)
- [api-examples/features.extrude/7.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/7.json)
- [api-examples/features.extrude/8.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.extrude/8.json)
- [api-examples/features.feature/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.feature/1.json)
- [api-examples/features.fillet/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.fillet/1.json)
- [api-examples/features.fillet/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.fillet/2.json)
- [api-examples/features.fillet/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.fillet/3.json)
- [api-examples/features.shape-circular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.shape-circular-pattern/1.json)
- [api-examples/features.shape-linear-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.shape-linear-pattern/1.json)
- [api-examples/features.shape-linear-pattern/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.shape-linear-pattern/2.json)
- [api-examples/features.shape-path-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.shape-path-pattern/1.json)
- [api-examples/features.shape-rectangular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.shape-rectangular-pattern/1.json)
- [api-examples/features.shape-rectangular-pattern/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/features.shape-rectangular-pattern/2.json)
- [api-examples/parameters.half/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/parameters.half/1.json)
- [api-examples/parameters.midpoint/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/parameters.midpoint/1.json)
- [api-examples/parameters.num/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/parameters.num/1.json)
- [api-examples/parameters.parameter/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/parameters.parameter/1.json)
- [api-examples/parameters.parameter/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/parameters.parameter/2.json)
- [api-examples/parameters.parameter/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/parameters.parameter/3.json)
- [api-examples/primitives2d.arc-by/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.arc-by/1.json)
- [api-examples/primitives2d.arc-to/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.arc-to/1.json)
- [api-examples/primitives2d.circle/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.circle/1.json)
- [api-examples/primitives2d.circle/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.circle/2.json)
- [api-examples/primitives2d.circle/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.circle/3.json)
- [api-examples/primitives2d.close/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.close/1.json)
- [api-examples/primitives2d.down/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.down/1.json)
- [api-examples/primitives2d.ellipse/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.ellipse/1.json)
- [api-examples/primitives2d.left/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.left/1.json)
- [api-examples/primitives2d.line-by/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.line-by/1.json)
- [api-examples/primitives2d.line-to/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.line-to/1.json)
- [api-examples/primitives2d.path/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.path/1.json)
- [api-examples/primitives2d.path/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.path/2.json)
- [api-examples/primitives2d.polygon/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.polygon/1.json)
- [api-examples/primitives2d.polygon/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.polygon/2.json)
- [api-examples/primitives2d.polygon/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.polygon/3.json)
- [api-examples/primitives2d.rectangle/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.rectangle/1.json)
- [api-examples/primitives2d.rectangle/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.rectangle/2.json)
- [api-examples/primitives2d.regular-polygon/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.regular-polygon/1.json)
- [api-examples/primitives2d.right/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.right/1.json)
- [api-examples/primitives2d.rounded-rectangle/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.rounded-rectangle/1.json)
- [api-examples/primitives2d.slot-arc-center/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.slot-arc-center/1.json)
- [api-examples/primitives2d.slot-arc-three-point/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.slot-arc-three-point/1.json)
- [api-examples/primitives2d.slot-center-point/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.slot-center-point/1.json)
- [api-examples/primitives2d.slot-center-to-center/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.slot-center-to-center/1.json)
- [api-examples/primitives2d.slot-overall/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.slot-overall/1.json)
- [api-examples/primitives2d.start/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.start/1.json)
- [api-examples/primitives2d.up/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives2d.up/1.json)
- [api-examples/primitives3d.box/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.box/1.json)
- [api-examples/primitives3d.box/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.box/2.json)
- [api-examples/primitives3d.box/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.box/3.json)
- [api-examples/primitives3d.cone/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cone/1.json)
- [api-examples/primitives3d.cone/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cone/2.json)
- [api-examples/primitives3d.counterbore-hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.counterbore-hole/1.json)
- [api-examples/primitives3d.countersink-hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.countersink-hole/1.json)
- [api-examples/primitives3d.cylinder/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/1.json)
- [api-examples/primitives3d.cylinder/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/2.json)
- [api-examples/primitives3d.cylinder/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/3.json)
- [api-examples/primitives3d.cylinder/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/4.json)
- [api-examples/primitives3d.cylinder/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/5.json)
- [api-examples/primitives3d.cylinder/6.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/6.json)
- [api-examples/primitives3d.cylinder/7.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/7.json)
- [api-examples/primitives3d.cylinder/8.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/8.json)
- [api-examples/primitives3d.cylinder/9.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.cylinder/9.json)
- [api-examples/primitives3d.hole-at/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.hole-at/1.json)
- [api-examples/primitives3d.hole-on/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.hole-on/1.json)
- [api-examples/primitives3d.hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.hole/1.json)
- [api-examples/primitives3d.sphere/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.sphere/1.json)
- [api-examples/primitives3d.sphere/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.sphere/2.json)
- [api-examples/primitives3d.sphere/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.sphere/3.json)
- [api-examples/primitives3d.sphere/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.sphere/4.json)
- [api-examples/primitives3d.threaded-hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.threaded-hole/1.json)
- [api-examples/primitives3d.torus/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/primitives3d.torus/1.json)
- [api-examples/shape2d.named-geometry.segments/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/shape2d.named-geometry.segments/1.json)
- [api-examples/shape2d.named-geometry.vertices/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/shape2d.named-geometry.vertices/1.json)
- [api-examples/sketch.circular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.circular-pattern/1.json)
- [api-examples/sketch.exclude/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.exclude/1.json)
- [api-examples/sketch.linear-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.linear-pattern/1.json)
- [api-examples/sketch.mirror/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.mirror/1.json)
- [api-examples/sketch.rectangular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.rectangular-pattern/1.json)
- [api-examples/sketch.select/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.select/1.json)
- [api-examples/sketch.sketch/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.sketch/1.json)
- [api-examples/sketch.sketch/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/sketch.sketch/2.json)
- [api-examples/transformations.align/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.align/1.json)
- [api-examples/transformations.at/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.at/1.json)
- [api-examples/transformations.at/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.at/2.json)
- [api-examples/transformations.at/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.at/3.json)
- [api-examples/transformations.attach/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.attach/1.json)
- [api-examples/transformations.attach/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.attach/2.json)
- [api-examples/transformations.attach/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.attach/3.json)
- [api-examples/transformations.mirror/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.mirror/1.json)
- [api-examples/transformations.move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.move/1.json)
- [api-examples/transformations.move/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.move/2.json)
- [api-examples/transformations.move/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.move/3.json)
- [api-examples/transformations.move/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.move/4.json)
- [api-examples/transformations.move2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.move2d/1.json)
- [api-examples/transformations.move2d/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.move2d/2.json)
- [api-examples/transformations.on/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.on/1.json)
- [api-examples/transformations.on/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.on/2.json)
- [api-examples/transformations.on/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.on/3.json)
- [api-examples/transformations.rotate/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.rotate/1.json)
- [api-examples/transformations.rotate/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/api-examples/transformations.rotate/2.json)
- [composition.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/composition.json)
- [docs/api.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/docs/api.json)
- [docs/cheatsheet.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/docs/cheatsheet.md)
- [docs/concepts.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/docs/concepts.md)
- [docs/modeling.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/docs/modeling.json)
- [docs/modeling.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/docs/modeling.md)
- [docs/reference.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/docs/reference.md)
- [examples/absolute_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/execution.json)
- [examples/absolute_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/ir.json)
- [examples/absolute_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/model.sc)
- [examples/absolute_box/native-sessions/launch.gW8AAa ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/native-sessions/launch.gW8AAa)
- [examples/absolute_box/native-sessions/launch.gW8AAa.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/native-sessions/launch.gW8AAa.done)
- [examples/absolute_box/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/preview.png)
- [examples/absolute_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/session.json)
- [examples/absolute_box/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/session.md)
- [examples/absolute_box/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/solidcraft.stderr.log)
- [examples/absolute_box/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_box/verification.json)
- [examples/absolute_composite/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/execution.json)
- [examples/absolute_composite/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/ir.json)
- [examples/absolute_composite/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/model.sc)
- [examples/absolute_composite/native-sessions/launch.doGwnB ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/native-sessions/launch.doGwnB)
- [examples/absolute_composite/native-sessions/launch.doGwnB.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/native-sessions/launch.doGwnB.done)
- [examples/absolute_composite/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/preview.png)
- [examples/absolute_composite/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/session.json)
- [examples/absolute_composite/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/session.md)
- [examples/absolute_composite/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/solidcraft.stderr.log)
- [examples/absolute_composite/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_composite/verification.json)
- [examples/absolute_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/execution.json)
- [examples/absolute_sphere/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/ir.json)
- [examples/absolute_sphere/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/model.sc)
- [examples/absolute_sphere/native-sessions/launch.MoBMWT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/native-sessions/launch.MoBMWT)
- [examples/absolute_sphere/native-sessions/launch.MoBMWT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/native-sessions/launch.MoBMWT.done)
- [examples/absolute_sphere/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/preview.png)
- [examples/absolute_sphere/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/session.json)
- [examples/absolute_sphere/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/session.md)
- [examples/absolute_sphere/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/solidcraft.stderr.log)
- [examples/absolute_sphere/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/absolute_sphere/verification.json)
- [examples/align_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/execution.json)
- [examples/align_top/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/ir.json)
- [examples/align_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/model.sc)
- [examples/align_top/native-sessions/launch.seHt0J ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/native-sessions/launch.seHt0J)
- [examples/align_top/native-sessions/launch.seHt0J.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/native-sessions/launch.seHt0J.done)
- [examples/align_top/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/preview.png)
- [examples/align_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/session.json)
- [examples/align_top/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/session.md)
- [examples/align_top/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/solidcraft.stderr.log)
- [examples/align_top/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/align_top/verification.json)
- [examples/anchor_corner/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/execution.json)
- [examples/anchor_corner/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/ir.json)
- [examples/anchor_corner/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/model.sc)
- [examples/anchor_corner/native-sessions/launch.L2t6Go ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/native-sessions/launch.L2t6Go)
- [examples/anchor_corner/native-sessions/launch.L2t6Go.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/native-sessions/launch.L2t6Go.done)
- [examples/anchor_corner/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/preview.png)
- [examples/anchor_corner/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/session.json)
- [examples/anchor_corner/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/session.md)
- [examples/anchor_corner/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/solidcraft.stderr.log)
- [examples/anchor_corner/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_corner/verification.json)
- [examples/anchor_edit_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_box/model.sc)
- [examples/anchor_edit_box/native-sessions/launch.bXQKQF ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_box/native-sessions/launch.bXQKQF)
- [examples/anchor_edit_box/native-sessions/launch.bXQKQF.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_box/native-sessions/launch.bXQKQF.done)
- [examples/anchor_edit_cylinder_diag/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_diag/model.sc)
- [examples/anchor_edit_cylinder_diag/native-sessions/launch.fwrCZT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_diag/native-sessions/launch.fwrCZT)
- [examples/anchor_edit_cylinder_diag/native-sessions/launch.fwrCZT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_diag/native-sessions/launch.fwrCZT.done)
- [examples/anchor_edit_cylinder_x/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_x/model.sc)
- [examples/anchor_edit_cylinder_x/native-sessions/launch.A1UmdC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_x/native-sessions/launch.A1UmdC)
- [examples/anchor_edit_cylinder_x/native-sessions/launch.A1UmdC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_cylinder_x/native-sessions/launch.A1UmdC.done)
- [examples/anchor_edit_hole/native-sessions/launch.OG9AW7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_hole/native-sessions/launch.OG9AW7)
- [examples/anchor_edit_hole/native-sessions/launch.OG9AW7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_hole/native-sessions/launch.OG9AW7.done)
- [examples/anchor_edit_sphere/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_sphere/model.sc)
- [examples/anchor_edit_sphere/native-sessions/launch.uMTWYl ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_sphere/native-sessions/launch.uMTWYl)
- [examples/anchor_edit_sphere/native-sessions/launch.uMTWYl.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchor_edit_sphere/native-sessions/launch.uMTWYl.done)
- [examples/anchored_cylinder/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/execution.json)
- [examples/anchored_cylinder/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/ir.json)
- [examples/anchored_cylinder/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/model.sc)
- [examples/anchored_cylinder/native-sessions/launch.tdndkm ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/native-sessions/launch.tdndkm)
- [examples/anchored_cylinder/native-sessions/launch.tdndkm.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/native-sessions/launch.tdndkm.done)
- [examples/anchored_cylinder/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/preview.png)
- [examples/anchored_cylinder/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/session.json)
- [examples/anchored_cylinder/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/session.md)
- [examples/anchored_cylinder/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/solidcraft.stderr.log)
- [examples/anchored_cylinder/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/anchored_cylinder/verification.json)
- [examples/arc_center_slot/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/execution.json)
- [examples/arc_center_slot/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/ir.json)
- [examples/arc_center_slot/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/model.sc)
- [examples/arc_center_slot/native-sessions/launch.4quClx ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/native-sessions/launch.4quClx)
- [examples/arc_center_slot/native-sessions/launch.4quClx.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/native-sessions/launch.4quClx.done)
- [examples/arc_center_slot/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/preview.png)
- [examples/arc_center_slot/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/session.json)
- [examples/arc_center_slot/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_center_slot/verification.json)
- [examples/arc_three_point_slot/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/execution.json)
- [examples/arc_three_point_slot/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/ir.json)
- [examples/arc_three_point_slot/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/model.sc)
- [examples/arc_three_point_slot/native-sessions/launch.3IzHdd ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/native-sessions/launch.3IzHdd)
- [examples/arc_three_point_slot/native-sessions/launch.3IzHdd.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/native-sessions/launch.3IzHdd.done)
- [examples/arc_three_point_slot/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/preview.png)
- [examples/arc_three_point_slot/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/session.json)
- [examples/arc_three_point_slot/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/arc_three_point_slot/verification.json)
- [examples/attach_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/execution.json)
- [examples/attach_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/ir.json)
- [examples/attach_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/model.sc)
- [examples/attach_cut/native-sessions/launch.STNgYv ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/native-sessions/launch.STNgYv)
- [examples/attach_cut/native-sessions/launch.STNgYv.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/native-sessions/launch.STNgYv.done)
- [examples/attach_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/preview.png)
- [examples/attach_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/session.json)
- [examples/attach_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/session.md)
- [examples/attach_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/solidcraft.stderr.log)
- [examples/attach_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_cut/verification.json)
- [examples/attach_side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/execution.json)
- [examples/attach_side/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/ir.json)
- [examples/attach_side/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/model.sc)
- [examples/attach_side/native-sessions/launch.hORsdG ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/native-sessions/launch.hORsdG)
- [examples/attach_side/native-sessions/launch.hORsdG.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/native-sessions/launch.hORsdG.done)
- [examples/attach_side/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/preview.png)
- [examples/attach_side/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/session.json)
- [examples/attach_side/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/session.md)
- [examples/attach_side/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/solidcraft.stderr.log)
- [examples/attach_side/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_side/verification.json)
- [examples/attach_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/execution.json)
- [examples/attach_top/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/ir.json)
- [examples/attach_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/model.sc)
- [examples/attach_top/native-sessions/launch.rNRSv4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/native-sessions/launch.rNRSv4)
- [examples/attach_top/native-sessions/launch.rNRSv4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/native-sessions/launch.rNRSv4.done)
- [examples/attach_top/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/preview.png)
- [examples/attach_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/session.json)
- [examples/attach_top/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/session.md)
- [examples/attach_top/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/solidcraft.stderr.log)
- [examples/attach_top/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/attach_top/verification.json)
- [examples/body_copy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/execution.json)
- [examples/body_copy/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/ir.json)
- [examples/body_copy/logs/20261203-103336/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/diagnostics.json)
- [examples/body_copy/logs/20261203-103336/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/forge.log)
- [examples/body_copy/logs/20261203-103336/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/solidcraft/backend.json)
- [examples/body_copy/logs/20261203-103336/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/solidcraft/session.json)
- [examples/body_copy/logs/20261203-103336/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/logs/20261203-103336/solidcraft/stderr.log)
- [examples/body_copy/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/model.sc)
- [examples/body_copy/native-sessions/launch.LSVlJw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/native-sessions/launch.LSVlJw)
- [examples/body_copy/native-sessions/launch.LSVlJw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/native-sessions/launch.LSVlJw.done)
- [examples/body_copy/native-sessions/launch.uTmOyU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/native-sessions/launch.uTmOyU)
- [examples/body_copy/native-sessions/launch.uTmOyU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/native-sessions/launch.uTmOyU.done)
- [examples/body_copy/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/preview.png)
- [examples/body_copy/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/reopen-session.json)
- [examples/body_copy/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/session.json)
- [examples/body_copy/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_copy/verification.json)
- [examples/body_name_mirror/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/execution.json)
- [examples/body_name_mirror/logs/20261203-103337/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/diagnostics.json)
- [examples/body_name_mirror/logs/20261203-103337/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/forge.log)
- [examples/body_name_mirror/logs/20261203-103337/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/solidcraft/backend.json)
- [examples/body_name_mirror/logs/20261203-103337/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/solidcraft/session.json)
- [examples/body_name_mirror/logs/20261203-103337/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/logs/20261203-103337/solidcraft/stderr.log)
- [examples/body_name_mirror/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/model.sc)
- [examples/body_name_mirror/native-sessions/launch.G1M9Hv ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/native-sessions/launch.G1M9Hv)
- [examples/body_name_mirror/native-sessions/launch.G1M9Hv.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/native-sessions/launch.G1M9Hv.done)
- [examples/body_name_mirror/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/session.json)
- [examples/body_name_mirror/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_mirror/verification.json)
- [examples/body_name_named_extrusion/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/execution.json)
- [examples/body_name_named_extrusion/logs/20261203-103337/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/diagnostics.json)
- [examples/body_name_named_extrusion/logs/20261203-103337/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/forge.log)
- [examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/backend.json)
- [examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/session.json)
- [examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/logs/20261203-103337/solidcraft/stderr.log)
- [examples/body_name_named_extrusion/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/model.sc)
- [examples/body_name_named_extrusion/native-sessions/launch.U1dbyk ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/native-sessions/launch.U1dbyk)
- [examples/body_name_named_extrusion/native-sessions/launch.U1dbyk.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/native-sessions/launch.U1dbyk.done)
- [examples/body_name_named_extrusion/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/session.json)
- [examples/body_name_named_extrusion/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_extrusion/verification.json)
- [examples/body_name_named_union/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/execution.json)
- [examples/body_name_named_union/logs/20261203-103338/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/diagnostics.json)
- [examples/body_name_named_union/logs/20261203-103338/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/forge.log)
- [examples/body_name_named_union/logs/20261203-103338/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/solidcraft/backend.json)
- [examples/body_name_named_union/logs/20261203-103338/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/solidcraft/session.json)
- [examples/body_name_named_union/logs/20261203-103338/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/logs/20261203-103338/solidcraft/stderr.log)
- [examples/body_name_named_union/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/model.sc)
- [examples/body_name_named_union/native-sessions/launch.8YzORt ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/native-sessions/launch.8YzORt)
- [examples/body_name_named_union/native-sessions/launch.8YzORt.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/native-sessions/launch.8YzORt.done)
- [examples/body_name_named_union/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/session.json)
- [examples/body_name_named_union/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_named_union/verification.json)
- [examples/body_name_rotation/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/execution.json)
- [examples/body_name_rotation/logs/20261203-103338/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/diagnostics.json)
- [examples/body_name_rotation/logs/20261203-103338/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/forge.log)
- [examples/body_name_rotation/logs/20261203-103338/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/solidcraft/backend.json)
- [examples/body_name_rotation/logs/20261203-103338/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/solidcraft/session.json)
- [examples/body_name_rotation/logs/20261203-103338/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/logs/20261203-103338/solidcraft/stderr.log)
- [examples/body_name_rotation/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/model.sc)
- [examples/body_name_rotation/native-sessions/launch.EmmGtG ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/native-sessions/launch.EmmGtG)
- [examples/body_name_rotation/native-sessions/launch.EmmGtG.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/native-sessions/launch.EmmGtG.done)
- [examples/body_name_rotation/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/session.json)
- [examples/body_name_rotation/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_rotation/verification.json)
- [examples/body_name_same_name/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/execution.json)
- [examples/body_name_same_name/logs/20261203-103338/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/diagnostics.json)
- [examples/body_name_same_name/logs/20261203-103338/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/forge.log)
- [examples/body_name_same_name/logs/20261203-103338/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/solidcraft/backend.json)
- [examples/body_name_same_name/logs/20261203-103338/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/solidcraft/session.json)
- [examples/body_name_same_name/logs/20261203-103338/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/logs/20261203-103338/solidcraft/stderr.log)
- [examples/body_name_same_name/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/model.sc)
- [examples/body_name_same_name/native-sessions/launch.BVBoaK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/native-sessions/launch.BVBoaK)
- [examples/body_name_same_name/native-sessions/launch.BVBoaK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/native-sessions/launch.BVBoaK.done)
- [examples/body_name_same_name/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/session.json)
- [examples/body_name_same_name/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_same_name/verification.json)
- [examples/body_name_source_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/execution.json)
- [examples/body_name_source_cut/logs/20261203-103338/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/diagnostics.json)
- [examples/body_name_source_cut/logs/20261203-103338/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/forge.log)
- [examples/body_name_source_cut/logs/20261203-103338/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/solidcraft/backend.json)
- [examples/body_name_source_cut/logs/20261203-103338/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/solidcraft/session.json)
- [examples/body_name_source_cut/logs/20261203-103338/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/logs/20261203-103338/solidcraft/stderr.log)
- [examples/body_name_source_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/model.sc)
- [examples/body_name_source_cut/native-sessions/launch.Oh9ga6 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/native-sessions/launch.Oh9ga6)
- [examples/body_name_source_cut/native-sessions/launch.Oh9ga6.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/native-sessions/launch.Oh9ga6.done)
- [examples/body_name_source_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/session.json)
- [examples/body_name_source_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_source_cut/verification.json)
- [examples/body_name_unnamed/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/execution.json)
- [examples/body_name_unnamed/logs/20261203-103337/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/diagnostics.json)
- [examples/body_name_unnamed/logs/20261203-103337/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/forge.log)
- [examples/body_name_unnamed/logs/20261203-103337/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/solidcraft/backend.json)
- [examples/body_name_unnamed/logs/20261203-103337/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/solidcraft/session.json)
- [examples/body_name_unnamed/logs/20261203-103337/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/logs/20261203-103337/solidcraft/stderr.log)
- [examples/body_name_unnamed/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/model.sc)
- [examples/body_name_unnamed/native-sessions/launch.M4Ye9F ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/native-sessions/launch.M4Ye9F)
- [examples/body_name_unnamed/native-sessions/launch.M4Ye9F.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/native-sessions/launch.M4Ye9F.done)
- [examples/body_name_unnamed/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/session.json)
- [examples/body_name_unnamed/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/body_name_unnamed/verification.json)
- [examples/center_point_False_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_False_edit/model.sc)
- [examples/center_point_False_edit/native-sessions/launch.QC8Jf5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_False_edit/native-sessions/launch.QC8Jf5)
- [examples/center_point_False_edit/native-sessions/launch.QC8Jf5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_False_edit/native-sessions/launch.QC8Jf5.done)
- [examples/center_point_False_edit/native-sessions/launch.urYxpu ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_False_edit/native-sessions/launch.urYxpu)
- [examples/center_point_False_edit/native-sessions/launch.urYxpu.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_False_edit/native-sessions/launch.urYxpu.done)
- [examples/center_point_True_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_True_edit/model.sc)
- [examples/center_point_True_edit/native-sessions/launch.2R8A9q ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_True_edit/native-sessions/launch.2R8A9q)
- [examples/center_point_True_edit/native-sessions/launch.2R8A9q.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_True_edit/native-sessions/launch.2R8A9q.done)
- [examples/center_point_True_edit/native-sessions/launch.M6MY1B ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_True_edit/native-sessions/launch.M6MY1B)
- [examples/center_point_True_edit/native-sessions/launch.M6MY1B.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_True_edit/native-sessions/launch.M6MY1B.done)
- [examples/center_point_slot/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/execution.json)
- [examples/center_point_slot/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/ir.json)
- [examples/center_point_slot/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/model.sc)
- [examples/center_point_slot/native-sessions/launch.ijaEbH ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/native-sessions/launch.ijaEbH)
- [examples/center_point_slot/native-sessions/launch.ijaEbH.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/native-sessions/launch.ijaEbH.done)
- [examples/center_point_slot/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/preview.png)
- [examples/center_point_slot/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/session.json)
- [examples/center_point_slot/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_point_slot/verification.json)
- [examples/center_to_center_False_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_False_edit/model.sc)
- [examples/center_to_center_False_edit/native-sessions/launch.DbNrsL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_False_edit/native-sessions/launch.DbNrsL)
- [examples/center_to_center_False_edit/native-sessions/launch.DbNrsL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_False_edit/native-sessions/launch.DbNrsL.done)
- [examples/center_to_center_False_edit/native-sessions/launch.Ta5P8p ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_False_edit/native-sessions/launch.Ta5P8p)
- [examples/center_to_center_False_edit/native-sessions/launch.Ta5P8p.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_False_edit/native-sessions/launch.Ta5P8p.done)
- [examples/center_to_center_True_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_True_edit/model.sc)
- [examples/center_to_center_True_edit/native-sessions/launch.ccdy56 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_True_edit/native-sessions/launch.ccdy56)
- [examples/center_to_center_True_edit/native-sessions/launch.ccdy56.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_True_edit/native-sessions/launch.ccdy56.done)
- [examples/center_to_center_True_edit/native-sessions/launch.rPgP0v ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_True_edit/native-sessions/launch.rPgP0v)
- [examples/center_to_center_True_edit/native-sessions/launch.rPgP0v.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_True_edit/native-sessions/launch.rPgP0v.done)
- [examples/center_to_center_slot/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/execution.json)
- [examples/center_to_center_slot/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/ir.json)
- [examples/center_to_center_slot/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/model.sc)
- [examples/center_to_center_slot/native-sessions/launch.gsqL0q ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/native-sessions/launch.gsqL0q)
- [examples/center_to_center_slot/native-sessions/launch.gsqL0q.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/native-sessions/launch.gsqL0q.done)
- [examples/center_to_center_slot/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/preview.png)
- [examples/center_to_center_slot/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/session.json)
- [examples/center_to_center_slot/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/center_to_center_slot/verification.json)
- [examples/chamfer_asymmetric/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/edited.sc)
- [examples/chamfer_asymmetric/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/execution.json)
- [examples/chamfer_asymmetric/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/ir.json)
- [examples/chamfer_asymmetric/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/model.sc)
- [examples/chamfer_asymmetric/native-sessions/launch.e5ZJgk ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/native-sessions/launch.e5ZJgk)
- [examples/chamfer_asymmetric/native-sessions/launch.e5ZJgk.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/native-sessions/launch.e5ZJgk.done)
- [examples/chamfer_asymmetric/native-sessions/launch.q0tp8j ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/native-sessions/launch.q0tp8j)
- [examples/chamfer_asymmetric/native-sessions/launch.q0tp8j.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/native-sessions/launch.q0tp8j.done)
- [examples/chamfer_asymmetric/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/preview.png)
- [examples/chamfer_asymmetric/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/reopen-session.json)
- [examples/chamfer_asymmetric/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/session.json)
- [examples/chamfer_asymmetric/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_asymmetric/verification.json)
- [examples/chamfer_selection_all/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_all/model.sc)
- [examples/chamfer_selection_all/native-sessions/launch.BhIKg4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_all/native-sessions/launch.BhIKg4)
- [examples/chamfer_selection_all/native-sessions/launch.BhIKg4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_all/native-sessions/launch.BhIKg4.done)
- [examples/chamfer_selection_all/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_all/session.json)
- [examples/chamfer_selection_cylinder/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_cylinder/model.sc)
- [examples/chamfer_selection_cylinder/native-sessions/launch.M5slrU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_cylinder/native-sessions/launch.M5slrU)
- [examples/chamfer_selection_cylinder/native-sessions/launch.M5slrU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_cylinder/native-sessions/launch.M5slrU.done)
- [examples/chamfer_selection_cylinder/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_cylinder/session.json)
- [examples/chamfer_selection_hole/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_hole/model.sc)
- [examples/chamfer_selection_hole/native-sessions/launch.MqPjhU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_hole/native-sessions/launch.MqPjhU)
- [examples/chamfer_selection_hole/native-sessions/launch.MqPjhU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_hole/native-sessions/launch.MqPjhU.done)
- [examples/chamfer_selection_hole/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_hole/session.json)
- [examples/chamfer_selection_horizontal/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_horizontal/model.sc)
- [examples/chamfer_selection_horizontal/native-sessions/launch.Y9yyEW ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_horizontal/native-sessions/launch.Y9yyEW)
- [examples/chamfer_selection_horizontal/native-sessions/launch.Y9yyEW.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_horizontal/native-sessions/launch.Y9yyEW.done)
- [examples/chamfer_selection_horizontal/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_horizontal/session.json)
- [examples/chamfer_selection_pair/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_pair/model.sc)
- [examples/chamfer_selection_pair/native-sessions/launch.tgeiIK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_pair/native-sessions/launch.tgeiIK)
- [examples/chamfer_selection_pair/native-sessions/launch.tgeiIK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_pair/native-sessions/launch.tgeiIK.done)
- [examples/chamfer_selection_pair/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_pair/session.json)
- [examples/chamfer_selection_parallel/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_parallel/model.sc)
- [examples/chamfer_selection_parallel/native-sessions/launch.rdlKFe ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_parallel/native-sessions/launch.rdlKFe)
- [examples/chamfer_selection_parallel/native-sessions/launch.rdlKFe.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_parallel/native-sessions/launch.rdlKFe.done)
- [examples/chamfer_selection_parallel/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_parallel/session.json)
- [examples/chamfer_selection_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_top/model.sc)
- [examples/chamfer_selection_top/native-sessions/launch.9pha9s ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_top/native-sessions/launch.9pha9s)
- [examples/chamfer_selection_top/native-sessions/launch.9pha9s.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_top/native-sessions/launch.9pha9s.done)
- [examples/chamfer_selection_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_selection_top/session.json)
- [examples/chamfer_vertical/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/edited.sc)
- [examples/chamfer_vertical/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/execution.json)
- [examples/chamfer_vertical/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/ir.json)
- [examples/chamfer_vertical/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/model.sc)
- [examples/chamfer_vertical/native-sessions/launch.dRVi8C ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/native-sessions/launch.dRVi8C)
- [examples/chamfer_vertical/native-sessions/launch.dRVi8C.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/native-sessions/launch.dRVi8C.done)
- [examples/chamfer_vertical/native-sessions/launch.iTd7vw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/native-sessions/launch.iTd7vw)
- [examples/chamfer_vertical/native-sessions/launch.iTd7vw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/native-sessions/launch.iTd7vw.done)
- [examples/chamfer_vertical/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/preview.png)
- [examples/chamfer_vertical/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/reopen-session.json)
- [examples/chamfer_vertical/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/session.json)
- [examples/chamfer_vertical/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/chamfer_vertical/verification.json)
- [examples/component_constructor_model/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/execution.json)
- [examples/component_constructor_model/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/ir.json)
- [examples/component_constructor_model/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/model.sc)
- [examples/component_constructor_model/native-sessions/launch.EmwYaE ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/native-sessions/launch.EmwYaE)
- [examples/component_constructor_model/native-sessions/launch.EmwYaE.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/native-sessions/launch.EmwYaE.done)
- [examples/component_constructor_model/native-sessions/launch.Fhl5hc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/native-sessions/launch.Fhl5hc)
- [examples/component_constructor_model/native-sessions/launch.Fhl5hc.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/native-sessions/launch.Fhl5hc.done)
- [examples/component_constructor_model/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/preview.png)
- [examples/component_constructor_model/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/reopen-session.json)
- [examples/component_constructor_model/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/session.json)
- [examples/component_constructor_model/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_constructor_model/verification.json)
- [examples/component_context/components.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/components.json)
- [examples/component_context/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/execution.json)
- [examples/component_context/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/ir.json)
- [examples/component_context/logs/20261203-103342/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/diagnostics.json)
- [examples/component_context/logs/20261203-103342/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/forge.log)
- [examples/component_context/logs/20261203-103342/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/solidcraft/backend.json)
- [examples/component_context/logs/20261203-103342/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/solidcraft/session.json)
- [examples/component_context/logs/20261203-103342/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/logs/20261203-103342/solidcraft/stderr.log)
- [examples/component_context/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/model.sc)
- [examples/component_context/native-sessions/launch.7Kw6rp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/native-sessions/launch.7Kw6rp)
- [examples/component_context/native-sessions/launch.7Kw6rp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/native-sessions/launch.7Kw6rp.done)
- [examples/component_context/native-sessions/launch.Tt5xEO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/native-sessions/launch.Tt5xEO)
- [examples/component_context/native-sessions/launch.Tt5xEO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/native-sessions/launch.Tt5xEO.done)
- [examples/component_context/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/preview.png)
- [examples/component_context/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/reopen-session.json)
- [examples/component_context/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/session.json)
- [examples/component_context/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_context/verification.json)
- [examples/component_decorator/components.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/components.json)
- [examples/component_decorator/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/execution.json)
- [examples/component_decorator/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/ir.json)
- [examples/component_decorator/logs/20261203-103342/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/diagnostics.json)
- [examples/component_decorator/logs/20261203-103342/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/forge.log)
- [examples/component_decorator/logs/20261203-103342/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/solidcraft/backend.json)
- [examples/component_decorator/logs/20261203-103342/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/solidcraft/session.json)
- [examples/component_decorator/logs/20261203-103342/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/logs/20261203-103342/solidcraft/stderr.log)
- [examples/component_decorator/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/model.sc)
- [examples/component_decorator/native-sessions/launch.2QNflY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/native-sessions/launch.2QNflY)
- [examples/component_decorator/native-sessions/launch.2QNflY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/native-sessions/launch.2QNflY.done)
- [examples/component_decorator/native-sessions/launch.K4Ebec ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/native-sessions/launch.K4Ebec)
- [examples/component_decorator/native-sessions/launch.K4Ebec.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/native-sessions/launch.K4Ebec.done)
- [examples/component_decorator/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/preview.png)
- [examples/component_decorator/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/reopen-session.json)
- [examples/component_decorator/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/session.json)
- [examples/component_decorator/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_decorator/verification.json)
- [examples/component_parameter_model/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/execution.json)
- [examples/component_parameter_model/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/ir.json)
- [examples/component_parameter_model/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/model.sc)
- [examples/component_parameter_model/native-sessions/launch.G4Kei2 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/native-sessions/launch.G4Kei2)
- [examples/component_parameter_model/native-sessions/launch.G4Kei2.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/native-sessions/launch.G4Kei2.done)
- [examples/component_parameter_model/native-sessions/launch.vw6KF9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/native-sessions/launch.vw6KF9)
- [examples/component_parameter_model/native-sessions/launch.vw6KF9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/native-sessions/launch.vw6KF9.done)
- [examples/component_parameter_model/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/preview.png)
- [examples/component_parameter_model/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/reopen-session.json)
- [examples/component_parameter_model/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/session.json)
- [examples/component_parameter_model/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_model/verification.json)
- [examples/component_parameter_scope_probe/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/edited.sc)
- [examples/component_parameter_scope_probe/model.py ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/model.py)
- [examples/component_parameter_scope_probe/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/model.sc)
- [examples/component_parameter_scope_probe/native-sessions/launch.IBzPH5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/native-sessions/launch.IBzPH5)
- [examples/component_parameter_scope_probe/native-sessions/launch.IBzPH5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/native-sessions/launch.IBzPH5.done)
- [examples/component_parameter_scope_probe/native-sessions/launch.v8vZ4x ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/native-sessions/launch.v8vZ4x)
- [examples/component_parameter_scope_probe/native-sessions/launch.v8vZ4x.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/native-sessions/launch.v8vZ4x.done)
- [examples/component_parameter_scope_probe/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/reopen-session.json)
- [examples/component_parameter_scope_probe/scope-evidence.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/scope-evidence.json)
- [examples/component_parameter_scope_probe/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_parameter_scope_probe/session.json)
- [examples/component_siblings/components.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/components.json)
- [examples/component_siblings/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/execution.json)
- [examples/component_siblings/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/ir.json)
- [examples/component_siblings/logs/20261203-103343/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/diagnostics.json)
- [examples/component_siblings/logs/20261203-103343/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/forge.log)
- [examples/component_siblings/logs/20261203-103343/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/solidcraft/backend.json)
- [examples/component_siblings/logs/20261203-103343/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/solidcraft/session.json)
- [examples/component_siblings/logs/20261203-103343/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/logs/20261203-103343/solidcraft/stderr.log)
- [examples/component_siblings/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/model.sc)
- [examples/component_siblings/native-sessions/launch.bQrZd9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/native-sessions/launch.bQrZd9)
- [examples/component_siblings/native-sessions/launch.bQrZd9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/native-sessions/launch.bQrZd9.done)
- [examples/component_siblings/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/preview.png)
- [examples/component_siblings/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/session.json)
- [examples/component_siblings/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/component_siblings/verification.json)
- [examples/composite_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/execution.json)
- [examples/composite_intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/ir.json)
- [examples/composite_intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/model.sc)
- [examples/composite_intersect/native-sessions/launch.MRLEGR ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/native-sessions/launch.MRLEGR)
- [examples/composite_intersect/native-sessions/launch.MRLEGR.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/native-sessions/launch.MRLEGR.done)
- [examples/composite_intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/preview.png)
- [examples/composite_intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/session.json)
- [examples/composite_intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/session.md)
- [examples/composite_intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/solidcraft.stderr.log)
- [examples/composite_intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_intersect/verification.json)
- [examples/composite_top_offset/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_offset/model.sc)
- [examples/composite_top_offset/native-sessions/launch.8jR10M ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_offset/native-sessions/launch.8jR10M)
- [examples/composite_top_offset/native-sessions/launch.8jR10M.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_offset/native-sessions/launch.8jR10M.done)
- [examples/composite_top_offset/native-sessions/launch.ptNZz1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_offset/native-sessions/launch.ptNZz1)
- [examples/composite_top_offset/native-sessions/launch.ptNZz1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_offset/native-sessions/launch.ptNZz1.done)
- [examples/composite_top_stepped_box/native-sessions/launch.ehGCOE ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_stepped_box/native-sessions/launch.ehGCOE)
- [examples/composite_top_stepped_box/native-sessions/launch.ehGCOE.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_stepped_box/native-sessions/launch.ehGCOE.done)
- [examples/composite_top_tie/native-sessions/launch.KQ58PZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_tie/native-sessions/launch.KQ58PZ)
- [examples/composite_top_tie/native-sessions/launch.KQ58PZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/composite_top_tie/native-sessions/launch.KQ58PZ.done)
- [examples/cone/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/execution.json)
- [examples/cone/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/ir.json)
- [examples/cone/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/model.sc)
- [examples/cone/native-sessions/launch.2vZ2Rm ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/native-sessions/launch.2vZ2Rm)
- [examples/cone/native-sessions/launch.2vZ2Rm.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/native-sessions/launch.2vZ2Rm.done)
- [examples/cone/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/preview.png)
- [examples/cone/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/session.json)
- [examples/cone/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone/verification.json)
- [examples/cone_axial_0/native-sessions/launch.7Dvaji ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_0/native-sessions/launch.7Dvaji)
- [examples/cone_axial_0/native-sessions/launch.7Dvaji.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_0/native-sessions/launch.7Dvaji.done)
- [examples/cone_axial_20/native-sessions/launch.lFt291 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_20/native-sessions/launch.lFt291)
- [examples/cone_axial_20/native-sessions/launch.lFt291.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_20/native-sessions/launch.lFt291.done)
- [examples/cone_axial_40/native-sessions/launch.G2gyIT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_40/native-sessions/launch.G2gyIT)
- [examples/cone_axial_40/native-sessions/launch.G2gyIT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_40/native-sessions/launch.G2gyIT.done)
- [examples/cone_axial_60/native-sessions/launch.ua612k ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_60/native-sessions/launch.ua612k)
- [examples/cone_axial_60/native-sessions/launch.ua612k.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_axial_60/native-sessions/launch.ua612k.done)
- [examples/cone_component_copy/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_component_copy/model.sc)
- [examples/cone_component_copy/native-sessions/launch.V0u8gT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_component_copy/native-sessions/launch.V0u8gT)
- [examples/cone_component_copy/native-sessions/launch.V0u8gT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_component_copy/native-sessions/launch.V0u8gT.done)
- [examples/cone_cut/native-sessions/launch.SYpTRF ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_cut/native-sessions/launch.SYpTRF)
- [examples/cone_cut/native-sessions/launch.SYpTRF.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_cut/native-sessions/launch.SYpTRF.done)
- [examples/cone_diagonal_edit/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/edited.sc)
- [examples/cone_diagonal_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/model.sc)
- [examples/cone_diagonal_edit/native-sessions/launch.T00oCf ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/native-sessions/launch.T00oCf)
- [examples/cone_diagonal_edit/native-sessions/launch.T00oCf.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/native-sessions/launch.T00oCf.done)
- [examples/cone_diagonal_edit/native-sessions/launch.a84qtG ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/native-sessions/launch.a84qtG)
- [examples/cone_diagonal_edit/native-sessions/launch.a84qtG.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_diagonal_edit/native-sessions/launch.a84qtG.done)
- [examples/cone_intersect/native-sessions/launch.rvm8Pj ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_intersect/native-sessions/launch.rvm8Pj)
- [examples/cone_intersect/native-sessions/launch.rvm8Pj.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_intersect/native-sessions/launch.rvm8Pj.done)
- [examples/cone_join/native-sessions/launch.D6jH7O ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_join/native-sessions/launch.D6jH7O)
- [examples/cone_join/native-sessions/launch.D6jH7O.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_join/native-sessions/launch.D6jH7O.done)
- [examples/cone_mirror/native-sessions/launch.nOzzaQ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_mirror/native-sessions/launch.nOzzaQ)
- [examples/cone_mirror/native-sessions/launch.nOzzaQ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_mirror/native-sessions/launch.nOzzaQ.done)
- [examples/cone_pattern/native-sessions/launch.zrAjdk ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_pattern/native-sessions/launch.zrAjdk)
- [examples/cone_pattern/native-sessions/launch.zrAjdk.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cone_pattern/native-sessions/launch.zrAjdk.done)
- [examples/consumer_bolted_flange/commands.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/commands.json)
- [examples/consumer_bolted_flange/edited.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/edited.png)
- [examples/consumer_bolted_flange/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/edited.sc)
- [examples/consumer_bolted_flange/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/ir.json)
- [examples/consumer_bolted_flange/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/model.sc)
- [examples/consumer_bolted_flange/native-sessions/launch.OxTaeE ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/native-sessions/launch.OxTaeE)
- [examples/consumer_bolted_flange/native-sessions/launch.OxTaeE.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/native-sessions/launch.OxTaeE.done)
- [examples/consumer_bolted_flange/native-sessions/launch.vjuUef ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/native-sessions/launch.vjuUef)
- [examples/consumer_bolted_flange/native-sessions/launch.vjuUef.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/native-sessions/launch.vjuUef.done)
- [examples/consumer_bolted_flange/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/preview.png)
- [examples/consumer_bolted_flange/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/reopen-session.json)
- [examples/consumer_bolted_flange/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bolted_flange/session.json)
- [examples/consumer_bracket/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/edited.sc)
- [examples/consumer_bracket/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/execution.json)
- [examples/consumer_bracket/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/ir.json)
- [examples/consumer_bracket/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/model.sc)
- [examples/consumer_bracket/native-sessions/launch.W8iC3d ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/native-sessions/launch.W8iC3d)
- [examples/consumer_bracket/native-sessions/launch.W8iC3d.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/native-sessions/launch.W8iC3d.done)
- [examples/consumer_bracket/native-sessions/launch.YpHgTs ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/native-sessions/launch.YpHgTs)
- [examples/consumer_bracket/native-sessions/launch.YpHgTs.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/native-sessions/launch.YpHgTs.done)
- [examples/consumer_bracket/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/preview.png)
- [examples/consumer_bracket/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/reopen-session.json)
- [examples/consumer_bracket/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/session.json)
- [examples/consumer_bracket/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_bracket/verification.json)
- [examples/consumer_plate/edited.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/edited.png)
- [examples/consumer_plate/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/edited.sc)
- [examples/consumer_plate/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/execution.json)
- [examples/consumer_plate/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/ir.json)
- [examples/consumer_plate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/model.sc)
- [examples/consumer_plate/native-sessions/launch.jGDQnU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/native-sessions/launch.jGDQnU)
- [examples/consumer_plate/native-sessions/launch.jGDQnU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/native-sessions/launch.jGDQnU.done)
- [examples/consumer_plate/native-sessions/launch.pEKddN ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/native-sessions/launch.pEKddN)
- [examples/consumer_plate/native-sessions/launch.pEKddN.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/native-sessions/launch.pEKddN.done)
- [examples/consumer_plate/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/preview.png)
- [examples/consumer_plate/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/reopen-session.json)
- [examples/consumer_plate/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/session.json)
- [examples/consumer_plate/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/consumer_plate/verification.json)
- [examples/containing_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/execution.json)
- [examples/containing_intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/ir.json)
- [examples/containing_intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/model.sc)
- [examples/containing_intersect/native-sessions/launch.w9it15 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/native-sessions/launch.w9it15)
- [examples/containing_intersect/native-sessions/launch.w9it15.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/native-sessions/launch.w9it15.done)
- [examples/containing_intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/preview.png)
- [examples/containing_intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/session.json)
- [examples/containing_intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/session.md)
- [examples/containing_intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/solidcraft.stderr.log)
- [examples/containing_intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/containing_intersect/verification.json)
- [examples/curved_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/execution.json)
- [examples/curved_intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/ir.json)
- [examples/curved_intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/model.sc)
- [examples/curved_intersect/native-sessions/launch.hGdGEs ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/native-sessions/launch.hGdGEs)
- [examples/curved_intersect/native-sessions/launch.hGdGEs.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/native-sessions/launch.hGdGEs.done)
- [examples/curved_intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/preview.png)
- [examples/curved_intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/session.json)
- [examples/curved_intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/session.md)
- [examples/curved_intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/solidcraft.stderr.log)
- [examples/curved_intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_intersect/verification.json)
- [examples/curved_slot_edit/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/edited.sc)
- [examples/curved_slot_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/model.sc)
- [examples/curved_slot_edit/native-sessions/launch.XT9BU2 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/native-sessions/launch.XT9BU2)
- [examples/curved_slot_edit/native-sessions/launch.XT9BU2.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/native-sessions/launch.XT9BU2.done)
- [examples/curved_slot_edit/native-sessions/launch.canXiF ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/native-sessions/launch.canXiF)
- [examples/curved_slot_edit/native-sessions/launch.canXiF.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_edit/native-sessions/launch.canXiF.done)
- [examples/curved_slot_mirror/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_mirror/model.sc)
- [examples/curved_slot_mirror/native-sessions/launch.SWceWA ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_mirror/native-sessions/launch.SWceWA)
- [examples/curved_slot_mirror/native-sessions/launch.SWceWA.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_mirror/native-sessions/launch.SWceWA.done)
- [examples/curved_slot_mirror/native-sessions/launch.eCVmK5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_mirror/native-sessions/launch.eCVmK5)
- [examples/curved_slot_mirror/native-sessions/launch.eCVmK5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_mirror/native-sessions/launch.eCVmK5.done)
- [examples/curved_slot_pattern/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_pattern/model.sc)
- [examples/curved_slot_pattern/native-sessions/launch.6HlCsC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_pattern/native-sessions/launch.6HlCsC)
- [examples/curved_slot_pattern/native-sessions/launch.6HlCsC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_pattern/native-sessions/launch.6HlCsC.done)
- [examples/curved_slot_pattern/native-sessions/launch.RwL1CI ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_pattern/native-sessions/launch.RwL1CI)
- [examples/curved_slot_pattern/native-sessions/launch.RwL1CI.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_pattern/native-sessions/launch.RwL1CI.done)
- [examples/curved_slot_selection/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_selection/model.sc)
- [examples/curved_slot_selection/native-sessions/launch.YnFaTz ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_selection/native-sessions/launch.YnFaTz)
- [examples/curved_slot_selection/native-sessions/launch.YnFaTz.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_selection/native-sessions/launch.YnFaTz.done)
- [examples/curved_slot_selection/native-sessions/launch.lcchPo ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_selection/native-sessions/launch.lcchPo)
- [examples/curved_slot_selection/native-sessions/launch.lcchPo.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_slot_selection/native-sessions/launch.lcchPo.done)
- [examples/curved_width_clockwise/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/edited.sc)
- [examples/curved_width_clockwise/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/model.sc)
- [examples/curved_width_clockwise/native-sessions/launch.9RLBiW ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/native-sessions/launch.9RLBiW)
- [examples/curved_width_clockwise/native-sessions/launch.9RLBiW.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/native-sessions/launch.9RLBiW.done)
- [examples/curved_width_clockwise/native-sessions/launch.Kj6UxU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/native-sessions/launch.Kj6UxU)
- [examples/curved_width_clockwise/native-sessions/launch.Kj6UxU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/native-sessions/launch.Kj6UxU.done)
- [examples/curved_width_clockwise/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_clockwise/probe.json)
- [examples/curved_width_end/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/edited.sc)
- [examples/curved_width_end/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/model.sc)
- [examples/curved_width_end/native-sessions/launch.rWLjOo ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/native-sessions/launch.rWLjOo)
- [examples/curved_width_end/native-sessions/launch.rWLjOo.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/native-sessions/launch.rWLjOo.done)
- [examples/curved_width_end/native-sessions/launch.zp76zJ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/native-sessions/launch.zp76zJ)
- [examples/curved_width_end/native-sessions/launch.zp76zJ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/native-sessions/launch.zp76zJ.done)
- [examples/curved_width_end/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_end/probe.json)
- [examples/curved_width_major/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/edited.sc)
- [examples/curved_width_major/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/model.sc)
- [examples/curved_width_major/native-sessions/launch.0fUG40 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/native-sessions/launch.0fUG40)
- [examples/curved_width_major/native-sessions/launch.0fUG40.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/native-sessions/launch.0fUG40.done)
- [examples/curved_width_major/native-sessions/launch.p0Oaqh ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/native-sessions/launch.p0Oaqh)
- [examples/curved_width_major/native-sessions/launch.p0Oaqh.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/native-sessions/launch.p0Oaqh.done)
- [examples/curved_width_major/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_major/probe.json)
- [examples/curved_width_three_major/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/edited.sc)
- [examples/curved_width_three_major/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/model.sc)
- [examples/curved_width_three_major/native-sessions/launch.WXqBNX ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/native-sessions/launch.WXqBNX)
- [examples/curved_width_three_major/native-sessions/launch.WXqBNX.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/native-sessions/launch.WXqBNX.done)
- [examples/curved_width_three_major/native-sessions/launch.tGjMAS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/native-sessions/launch.tGjMAS)
- [examples/curved_width_three_major/native-sessions/launch.tGjMAS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/native-sessions/launch.tGjMAS.done)
- [examples/curved_width_three_major/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/curved_width_three_major/probe.json)
- [examples/cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/execution.json)
- [examples/cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/ir.json)
- [examples/cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/model.sc)
- [examples/cut/native-sessions/launch.mwubyQ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/native-sessions/launch.mwubyQ)
- [examples/cut/native-sessions/launch.mwubyQ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/native-sessions/launch.mwubyQ.done)
- [examples/cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/preview.png)
- [examples/cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/session.json)
- [examples/cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/session.md)
- [examples/cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/solidcraft.stderr.log)
- [examples/cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cut/verification.json)
- [examples/cylinder_arbitrary/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/execution.json)
- [examples/cylinder_arbitrary/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/ir.json)
- [examples/cylinder_arbitrary/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/model.sc)
- [examples/cylinder_arbitrary/native-sessions/launch.avfEOe ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/native-sessions/launch.avfEOe)
- [examples/cylinder_arbitrary/native-sessions/launch.avfEOe.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/native-sessions/launch.avfEOe.done)
- [examples/cylinder_arbitrary/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/preview.png)
- [examples/cylinder_arbitrary/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/session.json)
- [examples/cylinder_arbitrary/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/session.md)
- [examples/cylinder_arbitrary/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/solidcraft.stderr.log)
- [examples/cylinder_arbitrary/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_arbitrary/verification.json)
- [examples/cylinder_diagonal/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/execution.json)
- [examples/cylinder_diagonal/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/ir.json)
- [examples/cylinder_diagonal/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/model.sc)
- [examples/cylinder_diagonal/native-sessions/launch.ELwJNh ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/native-sessions/launch.ELwJNh)
- [examples/cylinder_diagonal/native-sessions/launch.ELwJNh.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/native-sessions/launch.ELwJNh.done)
- [examples/cylinder_diagonal/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/preview.png)
- [examples/cylinder_diagonal/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/session.json)
- [examples/cylinder_diagonal/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/session.md)
- [examples/cylinder_diagonal/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/solidcraft.stderr.log)
- [examples/cylinder_diagonal/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_diagonal/verification.json)
- [examples/cylinder_negative/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/execution.json)
- [examples/cylinder_negative/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/ir.json)
- [examples/cylinder_negative/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/model.sc)
- [examples/cylinder_negative/native-sessions/launch.ELH8L4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/native-sessions/launch.ELH8L4)
- [examples/cylinder_negative/native-sessions/launch.ELH8L4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/native-sessions/launch.ELH8L4.done)
- [examples/cylinder_negative/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/preview.png)
- [examples/cylinder_negative/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/session.json)
- [examples/cylinder_negative/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/session.md)
- [examples/cylinder_negative/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/solidcraft.stderr.log)
- [examples/cylinder_negative/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_negative/verification.json)
- [examples/cylinder_scaled/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/execution.json)
- [examples/cylinder_scaled/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/ir.json)
- [examples/cylinder_scaled/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/model.sc)
- [examples/cylinder_scaled/native-sessions/launch.BW0oVF ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/native-sessions/launch.BW0oVF)
- [examples/cylinder_scaled/native-sessions/launch.BW0oVF.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/native-sessions/launch.BW0oVF.done)
- [examples/cylinder_scaled/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/preview.png)
- [examples/cylinder_scaled/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/session.json)
- [examples/cylinder_scaled/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/session.md)
- [examples/cylinder_scaled/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/solidcraft.stderr.log)
- [examples/cylinder_scaled/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_scaled/verification.json)
- [examples/cylinder_x/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/execution.json)
- [examples/cylinder_x/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/ir.json)
- [examples/cylinder_x/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/model.sc)
- [examples/cylinder_x/native-sessions/launch.5nnbhR ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/native-sessions/launch.5nnbhR)
- [examples/cylinder_x/native-sessions/launch.5nnbhR.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/native-sessions/launch.5nnbhR.done)
- [examples/cylinder_x/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/preview.png)
- [examples/cylinder_x/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/session.json)
- [examples/cylinder_x/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/session.md)
- [examples/cylinder_x/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/solidcraft.stderr.log)
- [examples/cylinder_x/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_x/verification.json)
- [examples/cylinder_y/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/execution.json)
- [examples/cylinder_y/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/ir.json)
- [examples/cylinder_y/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/model.sc)
- [examples/cylinder_y/native-sessions/launch.JB8xAX ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/native-sessions/launch.JB8xAX)
- [examples/cylinder_y/native-sessions/launch.JB8xAX.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/native-sessions/launch.JB8xAX.done)
- [examples/cylinder_y/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/preview.png)
- [examples/cylinder_y/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/session.json)
- [examples/cylinder_y/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/session.md)
- [examples/cylinder_y/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/solidcraft.stderr.log)
- [examples/cylinder_y/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_y/verification.json)
- [examples/cylinder_z/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/execution.json)
- [examples/cylinder_z/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/ir.json)
- [examples/cylinder_z/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/model.sc)
- [examples/cylinder_z/native-sessions/launch.lMJmZS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/native-sessions/launch.lMJmZS)
- [examples/cylinder_z/native-sessions/launch.lMJmZS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/native-sessions/launch.lMJmZS.done)
- [examples/cylinder_z/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/preview.png)
- [examples/cylinder_z/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/session.json)
- [examples/cylinder_z/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/session.md)
- [examples/cylinder_z/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/solidcraft.stderr.log)
- [examples/cylinder_z/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/cylinder_z/verification.json)
- [examples/datum_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/execution.json)
- [examples/datum_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/ir.json)
- [examples/datum_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/model.sc)
- [examples/datum_cut/native-sessions/launch.MQSLp8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/native-sessions/launch.MQSLp8)
- [examples/datum_cut/native-sessions/launch.MQSLp8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/native-sessions/launch.MQSLp8.done)
- [examples/datum_cut/native-sessions/launch.im3OjI ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/native-sessions/launch.im3OjI)
- [examples/datum_cut/native-sessions/launch.im3OjI.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/native-sessions/launch.im3OjI.done)
- [examples/datum_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/preview.png)
- [examples/datum_cut/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/reopen-session.json)
- [examples/datum_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/session.json)
- [examples/datum_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/datum_cut/verification.json)
- [examples/dimensioned_constant_cm/native-sessions/launch.Pwjx5r ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constant_cm/native-sessions/launch.Pwjx5r)
- [examples/dimensioned_constant_cm/native-sessions/launch.Pwjx5r.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constant_cm/native-sessions/launch.Pwjx5r.done)
- [examples/dimensioned_constants/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/edited.sc)
- [examples/dimensioned_constants/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/execution.json)
- [examples/dimensioned_constants/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/ir.json)
- [examples/dimensioned_constants/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/model.sc)
- [examples/dimensioned_constants/native-sessions/launch.HmSKLh ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/native-sessions/launch.HmSKLh)
- [examples/dimensioned_constants/native-sessions/launch.HmSKLh.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/native-sessions/launch.HmSKLh.done)
- [examples/dimensioned_constants/native-sessions/launch.h9FX0x ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/native-sessions/launch.h9FX0x)
- [examples/dimensioned_constants/native-sessions/launch.h9FX0x.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/native-sessions/launch.h9FX0x.done)
- [examples/dimensioned_constants/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/preview.png)
- [examples/dimensioned_constants/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/reopen-session.json)
- [examples/dimensioned_constants/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/session.json)
- [examples/dimensioned_constants/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/dimensioned_constants/verification.json)
- [examples/direct_hole_circular/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_circular/model.sc)
- [examples/direct_hole_circular/native-sessions/launch.NbBXl7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_circular/native-sessions/launch.NbBXl7)
- [examples/direct_hole_circular/native-sessions/launch.NbBXl7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_circular/native-sessions/launch.NbBXl7.done)
- [examples/direct_hole_linear/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_linear/model.sc)
- [examples/direct_hole_linear/native-sessions/launch.YmJoW8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_linear/native-sessions/launch.YmJoW8)
- [examples/direct_hole_linear/native-sessions/launch.YmJoW8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_linear/native-sessions/launch.YmJoW8.done)
- [examples/direct_hole_path/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_path/model.sc)
- [examples/direct_hole_path/native-sessions/launch.DBvcF0 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_path/native-sessions/launch.DBvcF0)
- [examples/direct_hole_path/native-sessions/launch.DBvcF0.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_hole_path/native-sessions/launch.DBvcF0.done)
- [examples/direct_vent_pattern/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/edited.sc)
- [examples/direct_vent_pattern/initial-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/initial-session.json)
- [examples/direct_vent_pattern/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/model.sc)
- [examples/direct_vent_pattern/native-sessions/launch.W65tdX ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/native-sessions/launch.W65tdX)
- [examples/direct_vent_pattern/native-sessions/launch.W65tdX.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/native-sessions/launch.W65tdX.done)
- [examples/direct_vent_pattern/native-sessions/launch.lRnINj ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/native-sessions/launch.lRnINj)
- [examples/direct_vent_pattern/native-sessions/launch.lRnINj.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/native-sessions/launch.lRnINj.done)
- [examples/direct_vent_pattern/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/preview.png)
- [examples/direct_vent_pattern/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/direct_vent_pattern/reopen-session.json)
- [examples/ellipse2d/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/execution.json)
- [examples/ellipse2d/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/ir.json)
- [examples/ellipse2d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/model.sc)
- [examples/ellipse2d/native-sessions/launch.UVmgvv ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/native-sessions/launch.UVmgvv)
- [examples/ellipse2d/native-sessions/launch.UVmgvv.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/native-sessions/launch.UVmgvv.done)
- [examples/ellipse2d/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/preview.png)
- [examples/ellipse2d/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/session.json)
- [examples/ellipse2d/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/ellipse2d/verification.json)
- [examples/embedded_consumer_plate/embedded-reopen.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/embedded-reopen.json)
- [examples/embedded_consumer_plate/embedded-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/embedded-session.json)
- [examples/embedded_consumer_plate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/model.sc)
- [examples/embedded_consumer_plate/native-sessions/launch.BGN9NL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/native-sessions/launch.BGN9NL)
- [examples/embedded_consumer_plate/native-sessions/launch.BGN9NL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/native-sessions/launch.BGN9NL.done)
- [examples/embedded_consumer_plate/native-sessions/launch.cy7CfW ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/native-sessions/launch.cy7CfW)
- [examples/embedded_consumer_plate/native-sessions/launch.cy7CfW.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/embedded_consumer_plate/native-sessions/launch.cy7CfW.done)
- [examples/empty_intersection/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/ir.json)
- [examples/empty_intersection/logs/20261203-103422/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/diagnostics.json)
- [examples/empty_intersection/logs/20261203-103422/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/forge.log)
- [examples/empty_intersection/logs/20261203-103422/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/solidcraft/backend.json)
- [examples/empty_intersection/logs/20261203-103422/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/solidcraft/session.json)
- [examples/empty_intersection/logs/20261203-103422/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/logs/20261203-103422/solidcraft/stderr.log)
- [examples/empty_intersection/native-sessions/launch.EzEMfd ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/native-sessions/launch.EzEMfd)
- [examples/empty_intersection/native-sessions/launch.EzEMfd.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/native-sessions/launch.EzEMfd.done)
- [examples/empty_intersection/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/session.json)
- [examples/empty_intersection/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/empty_intersection/verification.json)
- [examples/extrude_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/execution.json)
- [examples/extrude_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/ir.json)
- [examples/extrude_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/model.sc)
- [examples/extrude_cut/native-sessions/launch.Nfwqax ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/native-sessions/launch.Nfwqax)
- [examples/extrude_cut/native-sessions/launch.Nfwqax.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/native-sessions/launch.Nfwqax.done)
- [examples/extrude_cut/native-sessions/launch.w5jn2y ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/native-sessions/launch.w5jn2y)
- [examples/extrude_cut/native-sessions/launch.w5jn2y.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/native-sessions/launch.w5jn2y.done)
- [examples/extrude_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/preview.png)
- [examples/extrude_cut/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/reopen-session.json)
- [examples/extrude_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/session.json)
- [examples/extrude_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/solidcraft.stderr.log)
- [examples/extrude_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_cut/verification.json)
- [examples/extrude_intersection/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/execution.json)
- [examples/extrude_intersection/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/ir.json)
- [examples/extrude_intersection/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/model.sc)
- [examples/extrude_intersection/native-sessions/launch.4iN03y ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/native-sessions/launch.4iN03y)
- [examples/extrude_intersection/native-sessions/launch.4iN03y.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/native-sessions/launch.4iN03y.done)
- [examples/extrude_intersection/native-sessions/launch.wINBaN ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/native-sessions/launch.wINBaN)
- [examples/extrude_intersection/native-sessions/launch.wINBaN.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/native-sessions/launch.wINBaN.done)
- [examples/extrude_intersection/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/preview.png)
- [examples/extrude_intersection/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/reopen-session.json)
- [examples/extrude_intersection/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/session.json)
- [examples/extrude_intersection/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/solidcraft.stderr.log)
- [examples/extrude_intersection/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_intersection/verification.json)
- [examples/extrude_interval/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/execution.json)
- [examples/extrude_interval/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/ir.json)
- [examples/extrude_interval/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/model.sc)
- [examples/extrude_interval/native-sessions/launch.G5zoDy ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/native-sessions/launch.G5zoDy)
- [examples/extrude_interval/native-sessions/launch.G5zoDy.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/native-sessions/launch.G5zoDy.done)
- [examples/extrude_interval/native-sessions/launch.rWqbaH ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/native-sessions/launch.rWqbaH)
- [examples/extrude_interval/native-sessions/launch.rWqbaH.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/native-sessions/launch.rWqbaH.done)
- [examples/extrude_interval/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/preview.png)
- [examples/extrude_interval/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/reopen-session.json)
- [examples/extrude_interval/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/session.json)
- [examples/extrude_interval/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/solidcraft.stderr.log)
- [examples/extrude_interval/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_interval/verification.json)
- [examples/extrude_negative/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/execution.json)
- [examples/extrude_negative/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/ir.json)
- [examples/extrude_negative/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/model.sc)
- [examples/extrude_negative/native-sessions/launch.AN0s48 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/native-sessions/launch.AN0s48)
- [examples/extrude_negative/native-sessions/launch.AN0s48.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/native-sessions/launch.AN0s48.done)
- [examples/extrude_negative/native-sessions/launch.hl87CZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/native-sessions/launch.hl87CZ)
- [examples/extrude_negative/native-sessions/launch.hl87CZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/native-sessions/launch.hl87CZ.done)
- [examples/extrude_negative/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/preview.png)
- [examples/extrude_negative/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/reopen-session.json)
- [examples/extrude_negative/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/session.json)
- [examples/extrude_negative/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/solidcraft.stderr.log)
- [examples/extrude_negative/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_negative/verification.json)
- [examples/extrude_positive/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/execution.json)
- [examples/extrude_positive/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/ir.json)
- [examples/extrude_positive/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/model.sc)
- [examples/extrude_positive/native-sessions/launch.LfICV4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/native-sessions/launch.LfICV4)
- [examples/extrude_positive/native-sessions/launch.LfICV4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/native-sessions/launch.LfICV4.done)
- [examples/extrude_positive/native-sessions/launch.m4Srj9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/native-sessions/launch.m4Srj9)
- [examples/extrude_positive/native-sessions/launch.m4Srj9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/native-sessions/launch.m4Srj9.done)
- [examples/extrude_positive/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/preview.png)
- [examples/extrude_positive/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/reopen-session.json)
- [examples/extrude_positive/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/session.json)
- [examples/extrude_positive/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/solidcraft.stderr.log)
- [examples/extrude_positive/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_positive/verification.json)
- [examples/extrude_symmetric/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/execution.json)
- [examples/extrude_symmetric/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/ir.json)
- [examples/extrude_symmetric/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/model.sc)
- [examples/extrude_symmetric/native-sessions/launch.BNjRsi ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/native-sessions/launch.BNjRsi)
- [examples/extrude_symmetric/native-sessions/launch.BNjRsi.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/native-sessions/launch.BNjRsi.done)
- [examples/extrude_symmetric/native-sessions/launch.p2NzHm ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/native-sessions/launch.p2NzHm)
- [examples/extrude_symmetric/native-sessions/launch.p2NzHm.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/native-sessions/launch.p2NzHm.done)
- [examples/extrude_symmetric/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/preview.png)
- [examples/extrude_symmetric/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/reopen-session.json)
- [examples/extrude_symmetric/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/session.json)
- [examples/extrude_symmetric/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/solidcraft.stderr.log)
- [examples/extrude_symmetric/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_symmetric/verification.json)
- [examples/extrude_tube/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/execution.json)
- [examples/extrude_tube/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/ir.json)
- [examples/extrude_tube/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/model.sc)
- [examples/extrude_tube/native-sessions/launch.6aswtZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/native-sessions/launch.6aswtZ)
- [examples/extrude_tube/native-sessions/launch.6aswtZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/native-sessions/launch.6aswtZ.done)
- [examples/extrude_tube/native-sessions/launch.iRrkCQ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/native-sessions/launch.iRrkCQ)
- [examples/extrude_tube/native-sessions/launch.iRrkCQ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/native-sessions/launch.iRrkCQ.done)
- [examples/extrude_tube/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/preview.png)
- [examples/extrude_tube/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/reopen-session.json)
- [examples/extrude_tube/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/session.json)
- [examples/extrude_tube/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/solidcraft.stderr.log)
- [examples/extrude_tube/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_tube/verification.json)
- [examples/extrude_union/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/execution.json)
- [examples/extrude_union/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/ir.json)
- [examples/extrude_union/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/model.sc)
- [examples/extrude_union/native-sessions/launch.7MqsQt ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/native-sessions/launch.7MqsQt)
- [examples/extrude_union/native-sessions/launch.7MqsQt.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/native-sessions/launch.7MqsQt.done)
- [examples/extrude_union/native-sessions/launch.ZEEr0Y ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/native-sessions/launch.ZEEr0Y)
- [examples/extrude_union/native-sessions/launch.ZEEr0Y.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/native-sessions/launch.ZEEr0Y.done)
- [examples/extrude_union/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/preview.png)
- [examples/extrude_union/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/reopen-session.json)
- [examples/extrude_union/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/session.json)
- [examples/extrude_union/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/solidcraft.stderr.log)
- [examples/extrude_union/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_union/verification.json)
- [examples/extrude_xz/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/execution.json)
- [examples/extrude_xz/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/ir.json)
- [examples/extrude_xz/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/model.sc)
- [examples/extrude_xz/native-sessions/launch.lf8GD1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/native-sessions/launch.lf8GD1)
- [examples/extrude_xz/native-sessions/launch.lf8GD1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/native-sessions/launch.lf8GD1.done)
- [examples/extrude_xz/native-sessions/launch.xNvt6p ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/native-sessions/launch.xNvt6p)
- [examples/extrude_xz/native-sessions/launch.xNvt6p.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/native-sessions/launch.xNvt6p.done)
- [examples/extrude_xz/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/preview.png)
- [examples/extrude_xz/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/reopen-session.json)
- [examples/extrude_xz/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/session.json)
- [examples/extrude_xz/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/solidcraft.stderr.log)
- [examples/extrude_xz/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/extrude_xz/verification.json)
- [examples/face_finite/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/execution.json)
- [examples/face_finite/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/ir.json)
- [examples/face_finite/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/model.sc)
- [examples/face_finite/native-sessions/launch.8tIxUJ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/native-sessions/launch.8tIxUJ)
- [examples/face_finite/native-sessions/launch.8tIxUJ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/native-sessions/launch.8tIxUJ.done)
- [examples/face_finite/native-sessions/launch.Wcvy2d ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/native-sessions/launch.Wcvy2d)
- [examples/face_finite/native-sessions/launch.Wcvy2d.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/native-sessions/launch.Wcvy2d.done)
- [examples/face_finite/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/preview.png)
- [examples/face_finite/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/reopen-session.json)
- [examples/face_finite/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/session.json)
- [examples/face_finite/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_finite/verification.json)
- [examples/face_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/execution.json)
- [examples/face_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/ir.json)
- [examples/face_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/model.sc)
- [examples/face_join/native-sessions/launch.KcGHj9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/native-sessions/launch.KcGHj9)
- [examples/face_join/native-sessions/launch.KcGHj9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/native-sessions/launch.KcGHj9.done)
- [examples/face_join/native-sessions/launch.TMpRC3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/native-sessions/launch.TMpRC3)
- [examples/face_join/native-sessions/launch.TMpRC3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/native-sessions/launch.TMpRC3.done)
- [examples/face_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/preview.png)
- [examples/face_join/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/reopen-session.json)
- [examples/face_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/session.json)
- [examples/face_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_join/verification.json)
- [examples/face_selection/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/execution.json)
- [examples/face_selection/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/ir.json)
- [examples/face_selection/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/model.sc)
- [examples/face_selection/native-sessions/launch.Wab21q ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/native-sessions/launch.Wab21q)
- [examples/face_selection/native-sessions/launch.Wab21q.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/native-sessions/launch.Wab21q.done)
- [examples/face_selection/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/preview.png)
- [examples/face_selection/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/session.json)
- [examples/face_selection/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_selection/verification.json)
- [examples/face_through/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/execution.json)
- [examples/face_through/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/ir.json)
- [examples/face_through/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/model.sc)
- [examples/face_through/native-sessions/launch.XDKV6U ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/native-sessions/launch.XDKV6U)
- [examples/face_through/native-sessions/launch.XDKV6U.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/native-sessions/launch.XDKV6U.done)
- [examples/face_through/native-sessions/launch.yeVfEt ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/native-sessions/launch.yeVfEt)
- [examples/face_through/native-sessions/launch.yeVfEt.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/native-sessions/launch.yeVfEt.done)
- [examples/face_through/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/preview.png)
- [examples/face_through/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/reopen-session.json)
- [examples/face_through/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/session.json)
- [examples/face_through/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/face_through/verification.json)
- [examples/fillet_group_all/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/model.sc)
- [examples/fillet_group_all/native-sessions/launch.Ovcjs3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/native-sessions/launch.Ovcjs3)
- [examples/fillet_group_all/native-sessions/launch.Ovcjs3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/native-sessions/launch.Ovcjs3.done)
- [examples/fillet_group_all/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/preview.png)
- [examples/fillet_group_all/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_all/session.json)
- [examples/fillet_group_cylinder/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/model.sc)
- [examples/fillet_group_cylinder/native-sessions/launch.YVElao ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/native-sessions/launch.YVElao)
- [examples/fillet_group_cylinder/native-sessions/launch.YVElao.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/native-sessions/launch.YVElao.done)
- [examples/fillet_group_cylinder/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/preview.png)
- [examples/fillet_group_cylinder/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_cylinder/session.json)
- [examples/fillet_group_diagonal/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/model.sc)
- [examples/fillet_group_diagonal/native-sessions/launch.nhIsaw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/native-sessions/launch.nhIsaw)
- [examples/fillet_group_diagonal/native-sessions/launch.nhIsaw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/native-sessions/launch.nhIsaw.done)
- [examples/fillet_group_diagonal/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/preview.png)
- [examples/fillet_group_diagonal/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_diagonal/session.json)
- [examples/fillet_group_drilled/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/model.sc)
- [examples/fillet_group_drilled/native-sessions/launch.ubVhyf ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/native-sessions/launch.ubVhyf)
- [examples/fillet_group_drilled/native-sessions/launch.ubVhyf.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/native-sessions/launch.ubVhyf.done)
- [examples/fillet_group_drilled/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/preview.png)
- [examples/fillet_group_drilled/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_drilled/session.json)
- [examples/fillet_group_horizontal/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/model.sc)
- [examples/fillet_group_horizontal/native-sessions/launch.Em26y8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/native-sessions/launch.Em26y8)
- [examples/fillet_group_horizontal/native-sessions/launch.Em26y8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/native-sessions/launch.Em26y8.done)
- [examples/fillet_group_horizontal/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/preview.png)
- [examples/fillet_group_horizontal/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_horizontal/session.json)
- [examples/fillet_group_parallel_x/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/model.sc)
- [examples/fillet_group_parallel_x/native-sessions/launch.FTTorA ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/native-sessions/launch.FTTorA)
- [examples/fillet_group_parallel_x/native-sessions/launch.FTTorA.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/native-sessions/launch.FTTorA.done)
- [examples/fillet_group_parallel_x/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/preview.png)
- [examples/fillet_group_parallel_x/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_parallel_x/session.json)
- [examples/fillet_group_rotated/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/model.sc)
- [examples/fillet_group_rotated/native-sessions/launch.SkvoPJ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/native-sessions/launch.SkvoPJ)
- [examples/fillet_group_rotated/native-sessions/launch.SkvoPJ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/native-sessions/launch.SkvoPJ.done)
- [examples/fillet_group_rotated/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/preview.png)
- [examples/fillet_group_rotated/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_rotated/session.json)
- [examples/fillet_group_vertical/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/model.sc)
- [examples/fillet_group_vertical/native-sessions/launch.n0h3tQ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/native-sessions/launch.n0h3tQ)
- [examples/fillet_group_vertical/native-sessions/launch.n0h3tQ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/native-sessions/launch.n0h3tQ.done)
- [examples/fillet_group_vertical/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/preview.png)
- [examples/fillet_group_vertical/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_group_vertical/session.json)
- [examples/fillet_hole/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/edited.sc)
- [examples/fillet_hole/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/execution.json)
- [examples/fillet_hole/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/ir.json)
- [examples/fillet_hole/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/model.sc)
- [examples/fillet_hole/native-sessions/launch.8zHL5u ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/native-sessions/launch.8zHL5u)
- [examples/fillet_hole/native-sessions/launch.8zHL5u.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/native-sessions/launch.8zHL5u.done)
- [examples/fillet_hole/native-sessions/launch.Xttbtp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/native-sessions/launch.Xttbtp)
- [examples/fillet_hole/native-sessions/launch.Xttbtp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/native-sessions/launch.Xttbtp.done)
- [examples/fillet_hole/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/preview.png)
- [examples/fillet_hole/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/reopen-session.json)
- [examples/fillet_hole/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/session.json)
- [examples/fillet_hole/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_hole/verification.json)
- [examples/fillet_pair_back_bottom/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_bottom/model.sc)
- [examples/fillet_pair_back_bottom/native-sessions/launch.9zJLu8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_bottom/native-sessions/launch.9zJLu8)
- [examples/fillet_pair_back_bottom/native-sessions/launch.9zJLu8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_bottom/native-sessions/launch.9zJLu8.done)
- [examples/fillet_pair_back_bottom/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_bottom/session.json)
- [examples/fillet_pair_back_left/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_left/model.sc)
- [examples/fillet_pair_back_left/native-sessions/launch.3fi2ZE ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_left/native-sessions/launch.3fi2ZE)
- [examples/fillet_pair_back_left/native-sessions/launch.3fi2ZE.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_left/native-sessions/launch.3fi2ZE.done)
- [examples/fillet_pair_back_left/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_left/session.json)
- [examples/fillet_pair_back_right/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_right/model.sc)
- [examples/fillet_pair_back_right/native-sessions/launch.zdoDKZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_right/native-sessions/launch.zdoDKZ)
- [examples/fillet_pair_back_right/native-sessions/launch.zdoDKZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_right/native-sessions/launch.zdoDKZ.done)
- [examples/fillet_pair_back_right/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_right/session.json)
- [examples/fillet_pair_back_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_top/model.sc)
- [examples/fillet_pair_back_top/native-sessions/launch.qUUKL5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_top/native-sessions/launch.qUUKL5)
- [examples/fillet_pair_back_top/native-sessions/launch.qUUKL5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_top/native-sessions/launch.qUUKL5.done)
- [examples/fillet_pair_back_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_back_top/session.json)
- [examples/fillet_pair_bottom_left/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_left/model.sc)
- [examples/fillet_pair_bottom_left/native-sessions/launch.ikx4GC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_left/native-sessions/launch.ikx4GC)
- [examples/fillet_pair_bottom_left/native-sessions/launch.ikx4GC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_left/native-sessions/launch.ikx4GC.done)
- [examples/fillet_pair_bottom_left/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_left/session.json)
- [examples/fillet_pair_bottom_right/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_right/model.sc)
- [examples/fillet_pair_bottom_right/native-sessions/launch.yUCapO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_right/native-sessions/launch.yUCapO)
- [examples/fillet_pair_bottom_right/native-sessions/launch.yUCapO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_right/native-sessions/launch.yUCapO.done)
- [examples/fillet_pair_bottom_right/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_bottom_right/session.json)
- [examples/fillet_pair_front_bottom/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_bottom/model.sc)
- [examples/fillet_pair_front_bottom/native-sessions/launch.PEQUO6 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_bottom/native-sessions/launch.PEQUO6)
- [examples/fillet_pair_front_bottom/native-sessions/launch.PEQUO6.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_bottom/native-sessions/launch.PEQUO6.done)
- [examples/fillet_pair_front_bottom/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_bottom/session.json)
- [examples/fillet_pair_front_left/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_left/model.sc)
- [examples/fillet_pair_front_left/native-sessions/launch.IvWKuh ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_left/native-sessions/launch.IvWKuh)
- [examples/fillet_pair_front_left/native-sessions/launch.IvWKuh.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_left/native-sessions/launch.IvWKuh.done)
- [examples/fillet_pair_front_left/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_left/session.json)
- [examples/fillet_pair_front_right/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_right/model.sc)
- [examples/fillet_pair_front_right/native-sessions/launch.46O6Pq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_right/native-sessions/launch.46O6Pq)
- [examples/fillet_pair_front_right/native-sessions/launch.46O6Pq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_right/native-sessions/launch.46O6Pq.done)
- [examples/fillet_pair_front_right/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_right/session.json)
- [examples/fillet_pair_front_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_top/model.sc)
- [examples/fillet_pair_front_top/native-sessions/launch.Ot1KbS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_top/native-sessions/launch.Ot1KbS)
- [examples/fillet_pair_front_top/native-sessions/launch.Ot1KbS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_top/native-sessions/launch.Ot1KbS.done)
- [examples/fillet_pair_front_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_front_top/session.json)
- [examples/fillet_pair_source_edit/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/edited.sc)
- [examples/fillet_pair_source_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/model.sc)
- [examples/fillet_pair_source_edit/native-sessions/launch.O3mG6D ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/native-sessions/launch.O3mG6D)
- [examples/fillet_pair_source_edit/native-sessions/launch.O3mG6D.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/native-sessions/launch.O3mG6D.done)
- [examples/fillet_pair_source_edit/native-sessions/launch.PE22uL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/native-sessions/launch.PE22uL)
- [examples/fillet_pair_source_edit/native-sessions/launch.PE22uL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/native-sessions/launch.PE22uL.done)
- [examples/fillet_pair_source_edit/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/reopen-session.json)
- [examples/fillet_pair_source_edit/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_source_edit/session.json)
- [examples/fillet_pair_top_left/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_left/model.sc)
- [examples/fillet_pair_top_left/native-sessions/launch.mSpRAf ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_left/native-sessions/launch.mSpRAf)
- [examples/fillet_pair_top_left/native-sessions/launch.mSpRAf.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_left/native-sessions/launch.mSpRAf.done)
- [examples/fillet_pair_top_left/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_left/session.json)
- [examples/fillet_pair_top_right/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_right/model.sc)
- [examples/fillet_pair_top_right/native-sessions/launch.gIi4tm ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_right/native-sessions/launch.gIi4tm)
- [examples/fillet_pair_top_right/native-sessions/launch.gIi4tm.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_right/native-sessions/launch.gIi4tm.done)
- [examples/fillet_pair_top_right/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_pair_top_right/session.json)
- [examples/fillet_top/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/edited.sc)
- [examples/fillet_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/execution.json)
- [examples/fillet_top/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/ir.json)
- [examples/fillet_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/model.sc)
- [examples/fillet_top/native-sessions/launch.DyKi9j ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/native-sessions/launch.DyKi9j)
- [examples/fillet_top/native-sessions/launch.DyKi9j.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/native-sessions/launch.DyKi9j.done)
- [examples/fillet_top/native-sessions/launch.O4shpb ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/native-sessions/launch.O4shpb)
- [examples/fillet_top/native-sessions/launch.O4shpb.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/native-sessions/launch.O4shpb.done)
- [examples/fillet_top/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/preview.png)
- [examples/fillet_top/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/reopen-session.json)
- [examples/fillet_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/session.json)
- [examples/fillet_top/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_top/verification.json)
- [examples/fillet_vertical/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/edited.sc)
- [examples/fillet_vertical/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/execution.json)
- [examples/fillet_vertical/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/ir.json)
- [examples/fillet_vertical/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/model.sc)
- [examples/fillet_vertical/native-sessions/launch.iIOgR7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/native-sessions/launch.iIOgR7)
- [examples/fillet_vertical/native-sessions/launch.iIOgR7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/native-sessions/launch.iIOgR7.done)
- [examples/fillet_vertical/native-sessions/launch.mhvSKD ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/native-sessions/launch.mhvSKD)
- [examples/fillet_vertical/native-sessions/launch.mhvSKD.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/native-sessions/launch.mhvSKD.done)
- [examples/fillet_vertical/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/preview.png)
- [examples/fillet_vertical/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/reopen-session.json)
- [examples/fillet_vertical/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/session.json)
- [examples/fillet_vertical/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/fillet_vertical/verification.json)
- [examples/hole_counterbore/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/execution.json)
- [examples/hole_counterbore/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/ir.json)
- [examples/hole_counterbore/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/model.sc)
- [examples/hole_counterbore/native-sessions/launch.wGxTrq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/native-sessions/launch.wGxTrq)
- [examples/hole_counterbore/native-sessions/launch.wGxTrq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/native-sessions/launch.wGxTrq.done)
- [examples/hole_counterbore/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/preview.png)
- [examples/hole_counterbore/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/session.json)
- [examples/hole_counterbore/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_counterbore/verification.json)
- [examples/hole_countersink/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/execution.json)
- [examples/hole_countersink/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/ir.json)
- [examples/hole_countersink/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/model.sc)
- [examples/hole_countersink/native-sessions/launch.miXWhB ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/native-sessions/launch.miXWhB)
- [examples/hole_countersink/native-sessions/launch.miXWhB.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/native-sessions/launch.miXWhB.done)
- [examples/hole_countersink/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/preview.png)
- [examples/hole_countersink/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/session.json)
- [examples/hole_countersink/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_countersink/verification.json)
- [examples/hole_face/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/execution.json)
- [examples/hole_face/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/ir.json)
- [examples/hole_face/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/model.sc)
- [examples/hole_face/native-sessions/launch.rNsgsJ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/native-sessions/launch.rNsgsJ)
- [examples/hole_face/native-sessions/launch.rNsgsJ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/native-sessions/launch.rNsgsJ.done)
- [examples/hole_face/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/preview.png)
- [examples/hole_face/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/session.json)
- [examples/hole_face/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face/verification.json)
- [examples/hole_face_parameter/native-sessions/launch.Jhlxt6 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face_parameter/native-sessions/launch.Jhlxt6)
- [examples/hole_face_parameter/native-sessions/launch.Jhlxt6.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_face_parameter/native-sessions/launch.Jhlxt6.done)
- [examples/hole_modeled_thread/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_modeled_thread/model.sc)
- [examples/hole_modeled_thread/native-sessions/launch.5ZGqU8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_modeled_thread/native-sessions/launch.5ZGqU8)
- [examples/hole_modeled_thread/native-sessions/launch.5ZGqU8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_modeled_thread/native-sessions/launch.5ZGqU8.done)
- [examples/hole_simple/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/execution.json)
- [examples/hole_simple/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/ir.json)
- [examples/hole_simple/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/model.sc)
- [examples/hole_simple/native-sessions/launch.hGH6ok ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/native-sessions/launch.hGH6ok)
- [examples/hole_simple/native-sessions/launch.hGH6ok.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/native-sessions/launch.hGH6ok.done)
- [examples/hole_simple/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/preview.png)
- [examples/hole_simple/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/session.json)
- [examples/hole_simple/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_simple/verification.json)
- [examples/hole_threaded/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/execution.json)
- [examples/hole_threaded/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/ir.json)
- [examples/hole_threaded/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/model.sc)
- [examples/hole_threaded/native-sessions/launch.3mLzta ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/native-sessions/launch.3mLzta)
- [examples/hole_threaded/native-sessions/launch.3mLzta.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/native-sessions/launch.3mLzta.done)
- [examples/hole_threaded/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/preview.png)
- [examples/hole_threaded/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/session.json)
- [examples/hole_threaded/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/hole_threaded/verification.json)
- [examples/independent_bodies/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/execution.json)
- [examples/independent_bodies/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/ir.json)
- [examples/independent_bodies/logs/20261203-103422/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/diagnostics.json)
- [examples/independent_bodies/logs/20261203-103422/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/forge.log)
- [examples/independent_bodies/logs/20261203-103422/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/solidcraft/backend.json)
- [examples/independent_bodies/logs/20261203-103422/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/solidcraft/session.json)
- [examples/independent_bodies/logs/20261203-103422/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/logs/20261203-103422/solidcraft/stderr.log)
- [examples/independent_bodies/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/model.sc)
- [examples/independent_bodies/native-sessions/launch.YLraOG ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/native-sessions/launch.YLraOG)
- [examples/independent_bodies/native-sessions/launch.YLraOG.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/native-sessions/launch.YLraOG.done)
- [examples/independent_bodies/native-sessions/launch.lt4w2a ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/native-sessions/launch.lt4w2a)
- [examples/independent_bodies/native-sessions/launch.lt4w2a.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/native-sessions/launch.lt4w2a.done)
- [examples/independent_bodies/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/preview.png)
- [examples/independent_bodies/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/reopen-session.json)
- [examples/independent_bodies/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/session.json)
- [examples/independent_bodies/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/independent_bodies/verification.json)
- [examples/inferred_hole_0_(0, 0, -5)/native-sessions/launch.79THu2 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_0_%280%2C%200%2C%20-5%29/native-sessions/launch.79THu2)
- [examples/inferred_hole_0_(0, 0, -5)/native-sessions/launch.79THu2.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_0_%280%2C%200%2C%20-5%29/native-sessions/launch.79THu2.done)
- [examples/inferred_hole_0_(0, 0, 5)/native-sessions/launch.BnuXqr ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_0_%280%2C%200%2C%205%29/native-sessions/launch.BnuXqr)
- [examples/inferred_hole_0_(0, 0, 5)/native-sessions/launch.BnuXqr.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_0_%280%2C%200%2C%205%29/native-sessions/launch.BnuXqr.done)
- [examples/inferred_hole_90_(-5, 0, 0)/native-sessions/launch.0RxrB5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_90_%28-5%2C%200%2C%200%29/native-sessions/launch.0RxrB5)
- [examples/inferred_hole_90_(-5, 0, 0)/native-sessions/launch.0RxrB5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_90_%28-5%2C%200%2C%200%29/native-sessions/launch.0RxrB5.done)
- [examples/inferred_hole_90_(5, 0, 0)/native-sessions/launch.j5L1g3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_90_%285%2C%200%2C%200%29/native-sessions/launch.j5L1g3)
- [examples/inferred_hole_90_(5, 0, 0)/native-sessions/launch.j5L1g3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_90_%285%2C%200%2C%200%29/native-sessions/launch.j5L1g3.done)
- [examples/inferred_hole_invalid_(0, 0, 20)/native-sessions/launch.CffHGu ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_invalid_%280%2C%200%2C%2020%29/native-sessions/launch.CffHGu)
- [examples/inferred_hole_invalid_(0, 0, 20)/native-sessions/launch.CffHGu.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_invalid_%280%2C%200%2C%2020%29/native-sessions/launch.CffHGu.done)
- [examples/inferred_hole_invalid_(30, 0, 5)/native-sessions/launch.NLD4RT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_invalid_%2830%2C%200%2C%205%29/native-sessions/launch.NLD4RT)
- [examples/inferred_hole_invalid_(30, 0, 5)/native-sessions/launch.NLD4RT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_invalid_%2830%2C%200%2C%205%29/native-sessions/launch.NLD4RT.done)
- [examples/inferred_hole_invalid_(30, 20, 5)/native-sessions/launch.30sG2g ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_invalid_%2830%2C%2020%2C%205%29/native-sessions/launch.30sG2g)
- [examples/inferred_hole_invalid_(30, 20, 5)/native-sessions/launch.30sG2g.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/inferred_hole_invalid_%2830%2C%2020%2C%205%29/native-sessions/launch.30sG2g.done)
- [examples/intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/execution.json)
- [examples/intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/ir.json)
- [examples/intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/model.sc)
- [examples/intersect/native-sessions/launch.YHLCNW ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/native-sessions/launch.YHLCNW)
- [examples/intersect/native-sessions/launch.YHLCNW.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/native-sessions/launch.YHLCNW.done)
- [examples/intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/preview.png)
- [examples/intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/session.json)
- [examples/intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/session.md)
- [examples/intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/solidcraft.stderr.log)
- [examples/intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/intersect/verification.json)
- [examples/invalid_anchor/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/invalid_anchor/diagnostic.json)
- [examples/invalid_anchor/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/invalid_anchor/exit_status.json)
- [examples/join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/execution.json)
- [examples/join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/ir.json)
- [examples/join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/model.sc)
- [examples/join/native-sessions/launch.MEPojz ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/native-sessions/launch.MEPojz)
- [examples/join/native-sessions/launch.MEPojz.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/native-sessions/launch.MEPojz.done)
- [examples/join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/preview.png)
- [examples/join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/session.json)
- [examples/join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/session.md)
- [examples/join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/solidcraft.stderr.log)
- [examples/join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/join/verification.json)
- [examples/linked_copy/components.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/components.json)
- [examples/linked_copy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/execution.json)
- [examples/linked_copy/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/ir.json)
- [examples/linked_copy/logs/20261203-103343/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/diagnostics.json)
- [examples/linked_copy/logs/20261203-103343/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/forge.log)
- [examples/linked_copy/logs/20261203-103343/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/solidcraft/backend.json)
- [examples/linked_copy/logs/20261203-103343/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/solidcraft/session.json)
- [examples/linked_copy/logs/20261203-103343/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/logs/20261203-103343/solidcraft/stderr.log)
- [examples/linked_copy/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/model.sc)
- [examples/linked_copy/native-sessions/launch.MEObzy ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/native-sessions/launch.MEObzy)
- [examples/linked_copy/native-sessions/launch.MEObzy.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/native-sessions/launch.MEObzy.done)
- [examples/linked_copy/native-sessions/launch.wxBgRF ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/native-sessions/launch.wxBgRF)
- [examples/linked_copy/native-sessions/launch.wxBgRF.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/native-sessions/launch.wxBgRF.done)
- [examples/linked_copy/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/preview.png)
- [examples/linked_copy/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/reopen-session.json)
- [examples/linked_copy/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/session.json)
- [examples/linked_copy/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/linked_copy/verification.json)
- [examples/mirror_components/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/execution.json)
- [examples/mirror_components/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/ir.json)
- [examples/mirror_components/logs/20261203-103344/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/diagnostics.json)
- [examples/mirror_components/logs/20261203-103344/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/forge.log)
- [examples/mirror_components/logs/20261203-103344/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/solidcraft/backend.json)
- [examples/mirror_components/logs/20261203-103344/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/solidcraft/session.json)
- [examples/mirror_components/logs/20261203-103344/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/logs/20261203-103344/solidcraft/stderr.log)
- [examples/mirror_components/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/model.sc)
- [examples/mirror_components/native-sessions/launch.7KECm6 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/native-sessions/launch.7KECm6)
- [examples/mirror_components/native-sessions/launch.7KECm6.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/native-sessions/launch.7KECm6.done)
- [examples/mirror_components/native-sessions/launch.yzE53c ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/native-sessions/launch.yzE53c)
- [examples/mirror_components/native-sessions/launch.yzE53c.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/native-sessions/launch.yzE53c.done)
- [examples/mirror_components/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/preview.png)
- [examples/mirror_components/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/reopen-session.json)
- [examples/mirror_components/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/session.json)
- [examples/mirror_components/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_components/verification.json)
- [examples/mirror_hole_probe/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/execution.json)
- [examples/mirror_hole_probe/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/ir.json)
- [examples/mirror_hole_probe/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/model.sc)
- [examples/mirror_hole_probe/native-sessions/launch.VKTR9B ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/native-sessions/launch.VKTR9B)
- [examples/mirror_hole_probe/native-sessions/launch.VKTR9B.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/native-sessions/launch.VKTR9B.done)
- [examples/mirror_hole_probe/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/preview.png)
- [examples/mirror_hole_probe/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/session.json)
- [examples/mirror_hole_probe/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/session.md)
- [examples/mirror_hole_probe/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/solidcraft.stderr.log)
- [examples/mirror_hole_probe/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_hole_probe/verification.json)
- [examples/mirror_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/execution.json)
- [examples/mirror_move/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/ir.json)
- [examples/mirror_move/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/model.sc)
- [examples/mirror_move/native-sessions/launch.FLSj7T ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/native-sessions/launch.FLSj7T)
- [examples/mirror_move/native-sessions/launch.FLSj7T.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/native-sessions/launch.FLSj7T.done)
- [examples/mirror_move/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/preview.png)
- [examples/mirror_move/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/session.json)
- [examples/mirror_move/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/session.md)
- [examples/mirror_move/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/solidcraft.stderr.log)
- [examples/mirror_move/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_move/verification.json)
- [examples/mirror_shape/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/execution.json)
- [examples/mirror_shape/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/ir.json)
- [examples/mirror_shape/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/model.sc)
- [examples/mirror_shape/native-sessions/launch.Fwa1vA ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/native-sessions/launch.Fwa1vA)
- [examples/mirror_shape/native-sessions/launch.Fwa1vA.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/native-sessions/launch.Fwa1vA.done)
- [examples/mirror_shape/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/preview.png)
- [examples/mirror_shape/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/session.json)
- [examples/mirror_shape/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/session.md)
- [examples/mirror_shape/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/solidcraft.stderr.log)
- [examples/mirror_shape/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_shape/verification.json)
- [examples/mirror_xy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/execution.json)
- [examples/mirror_xy/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/ir.json)
- [examples/mirror_xy/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/model.sc)
- [examples/mirror_xy/native-sessions/launch.VnzKSK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/native-sessions/launch.VnzKSK)
- [examples/mirror_xy/native-sessions/launch.VnzKSK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/native-sessions/launch.VnzKSK.done)
- [examples/mirror_xy/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/preview.png)
- [examples/mirror_xy/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/session.json)
- [examples/mirror_xy/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/session.md)
- [examples/mirror_xy/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/solidcraft.stderr.log)
- [examples/mirror_xy/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xy/verification.json)
- [examples/mirror_xz/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/execution.json)
- [examples/mirror_xz/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/ir.json)
- [examples/mirror_xz/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/model.sc)
- [examples/mirror_xz/native-sessions/launch.xt7PKO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/native-sessions/launch.xt7PKO)
- [examples/mirror_xz/native-sessions/launch.xt7PKO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/native-sessions/launch.xt7PKO.done)
- [examples/mirror_xz/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/preview.png)
- [examples/mirror_xz/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/session.json)
- [examples/mirror_xz/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/session.md)
- [examples/mirror_xz/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/solidcraft.stderr.log)
- [examples/mirror_xz/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mirror_xz/verification.json)
- [examples/mitcad_feasibility/edited.mitcad ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/edited.mitcad)
- [examples/mitcad_feasibility/initial-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/initial-session.json)
- [examples/mitcad_feasibility/initial-stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/initial-stderr.log)
- [examples/mitcad_feasibility/native-sessions/launch.C81Jy2 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/native-sessions/launch.C81Jy2)
- [examples/mitcad_feasibility/native-sessions/launch.C81Jy2.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/native-sessions/launch.C81Jy2.done)
- [examples/mitcad_feasibility/native-sessions/launch.QvCX1W ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/native-sessions/launch.QvCX1W)
- [examples/mitcad_feasibility/native-sessions/launch.QvCX1W.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/native-sessions/launch.QvCX1W.done)
- [examples/mitcad_feasibility/plate.mitcad ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/plate.mitcad)
- [examples/mitcad_feasibility/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/reopen-session.json)
- [examples/mitcad_feasibility/reopen-stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mitcad_feasibility/reopen-stderr.log)
- [examples/mixed_pattern_double_mirror/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mixed_pattern_double_mirror/model.sc)
- [examples/mixed_pattern_double_mirror/native-sessions/launch.eGlWMw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mixed_pattern_double_mirror/native-sessions/launch.eGlWMw)
- [examples/mixed_pattern_double_mirror/native-sessions/launch.eGlWMw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mixed_pattern_double_mirror/native-sessions/launch.eGlWMw.done)
- [examples/mixed_pattern_double_mirror/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mixed_pattern_double_mirror/session.json)
- [examples/modeled_thread_migration/migrated_0541.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/modeled_thread_migration/migrated_0541.sc)
- [examples/modeled_thread_migration/native-sessions/launch.9mpik1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/modeled_thread_migration/native-sessions/launch.9mpik1)
- [examples/modeled_thread_migration/native-sessions/launch.9mpik1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/modeled_thread_migration/native-sessions/launch.9mpik1.done)
- [examples/modeled_thread_migration/native-sessions/launch.bMB3dY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/modeled_thread_migration/native-sessions/launch.bMB3dY)
- [examples/modeled_thread_migration/native-sessions/launch.bMB3dY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/modeled_thread_migration/native-sessions/launch.bMB3dY.done)
- [examples/modeled_thread_migration/original_053.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/modeled_thread_migration/original_053.sc)
- [examples/mounting_rail_m8/edit-evidence.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/edit-evidence.json)
- [examples/mounting_rail_m8/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/execution.json)
- [examples/mounting_rail_m8/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/ir.json)
- [examples/mounting_rail_m8/length-1000.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/length-1000.png)
- [examples/mounting_rail_m8/length-1000.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/length-1000.sc)
- [examples/mounting_rail_m8/length-150.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/length-150.png)
- [examples/mounting_rail_m8/length-150.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/length-150.sc)
- [examples/mounting_rail_m8/length-350.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/length-350.png)
- [examples/mounting_rail_m8/length-350.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/length-350.sc)
- [examples/mounting_rail_m8/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/model.sc)
- [examples/mounting_rail_m8/native-sessions/launch.ciIpDL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/native-sessions/launch.ciIpDL)
- [examples/mounting_rail_m8/native-sessions/launch.ciIpDL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/native-sessions/launch.ciIpDL.done)
- [examples/mounting_rail_m8/native-sessions/launch.hu0Tru ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/native-sessions/launch.hu0Tru)
- [examples/mounting_rail_m8/native-sessions/launch.hu0Tru.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/native-sessions/launch.hu0Tru.done)
- [examples/mounting_rail_m8/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/preview.png)
- [examples/mounting_rail_m8/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/reopen-session.json)
- [examples/mounting_rail_m8/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/session.json)
- [examples/mounting_rail_m8/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/mounting_rail_m8/verification.json)
- [examples/move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/execution.json)
- [examples/move/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/ir.json)
- [examples/move/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/model.sc)
- [examples/move/native-sessions/launch.XCTBXs ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/native-sessions/launch.XCTBXs)
- [examples/move/native-sessions/launch.XCTBXs.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/native-sessions/launch.XCTBXs.done)
- [examples/move/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/preview.png)
- [examples/move/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/session.json)
- [examples/move/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/session.md)
- [examples/move/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/solidcraft.stderr.log)
- [examples/move/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move/verification.json)
- [examples/move_cut_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/execution.json)
- [examples/move_cut_move/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/ir.json)
- [examples/move_cut_move/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/model.sc)
- [examples/move_cut_move/native-sessions/launch.1Cz6bD ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/native-sessions/launch.1Cz6bD)
- [examples/move_cut_move/native-sessions/launch.1Cz6bD.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/native-sessions/launch.1Cz6bD.done)
- [examples/move_cut_move/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/preview.png)
- [examples/move_cut_move/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/session.json)
- [examples/move_cut_move/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/session.md)
- [examples/move_cut_move/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/solidcraft.stderr.log)
- [examples/move_cut_move/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/move_cut_move/verification.json)
- [examples/moved_component/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/execution.json)
- [examples/moved_component/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/ir.json)
- [examples/moved_component/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/model.sc)
- [examples/moved_component/native-sessions/launch.5Pgj3D ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/native-sessions/launch.5Pgj3D)
- [examples/moved_component/native-sessions/launch.5Pgj3D.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/native-sessions/launch.5Pgj3D.done)
- [examples/moved_component/native-sessions/launch.ffM1Fq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/native-sessions/launch.ffM1Fq)
- [examples/moved_component/native-sessions/launch.ffM1Fq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/native-sessions/launch.ffM1Fq.done)
- [examples/moved_component/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/preview.png)
- [examples/moved_component/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/reopen-session.json)
- [examples/moved_component/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/session.json)
- [examples/moved_component/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_component/verification.json)
- [examples/moved_composite_tool/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/execution.json)
- [examples/moved_composite_tool/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/ir.json)
- [examples/moved_composite_tool/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/model.sc)
- [examples/moved_composite_tool/native-sessions/launch.f9Z5Ru ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/native-sessions/launch.f9Z5Ru)
- [examples/moved_composite_tool/native-sessions/launch.f9Z5Ru.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/native-sessions/launch.f9Z5Ru.done)
- [examples/moved_composite_tool/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/preview.png)
- [examples/moved_composite_tool/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/session.json)
- [examples/moved_composite_tool/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/session.md)
- [examples/moved_composite_tool/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/solidcraft.stderr.log)
- [examples/moved_composite_tool/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_composite_tool/verification.json)
- [examples/moved_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/execution.json)
- [examples/moved_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/ir.json)
- [examples/moved_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/model.sc)
- [examples/moved_cut/native-sessions/launch.vEqZXy ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/native-sessions/launch.vEqZXy)
- [examples/moved_cut/native-sessions/launch.vEqZXy.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/native-sessions/launch.vEqZXy.done)
- [examples/moved_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/preview.png)
- [examples/moved_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/session.json)
- [examples/moved_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/session.md)
- [examples/moved_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/solidcraft.stderr.log)
- [examples/moved_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_cut/verification.json)
- [examples/moved_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/execution.json)
- [examples/moved_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/ir.json)
- [examples/moved_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/model.sc)
- [examples/moved_join/native-sessions/launch.aYGHaq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/native-sessions/launch.aYGHaq)
- [examples/moved_join/native-sessions/launch.aYGHaq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/native-sessions/launch.aYGHaq.done)
- [examples/moved_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/preview.png)
- [examples/moved_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/session.json)
- [examples/moved_join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/session.md)
- [examples/moved_join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/solidcraft.stderr.log)
- [examples/moved_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_join/verification.json)
- [examples/moved_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/execution.json)
- [examples/moved_sphere/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/ir.json)
- [examples/moved_sphere/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/model.sc)
- [examples/moved_sphere/native-sessions/launch.frOptP ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/native-sessions/launch.frOptP)
- [examples/moved_sphere/native-sessions/launch.frOptP.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/native-sessions/launch.frOptP.done)
- [examples/moved_sphere/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/preview.png)
- [examples/moved_sphere/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/session.json)
- [examples/moved_sphere/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/session.md)
- [examples/moved_sphere/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/solidcraft.stderr.log)
- [examples/moved_sphere/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/moved_sphere/verification.json)
- [examples/named_XY_profile/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_profile/model.sc)
- [examples/named_XY_profile/native-sessions/launch.IQ3eRg ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_profile/native-sessions/launch.IQ3eRg)
- [examples/named_XY_profile/native-sessions/launch.IQ3eRg.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_profile/native-sessions/launch.IQ3eRg.done)
- [examples/named_XY_vertex/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_vertex/model.sc)
- [examples/named_XY_vertex/native-sessions/launch.xqeMTF ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_vertex/native-sessions/launch.xqeMTF)
- [examples/named_XY_vertex/native-sessions/launch.xqeMTF.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XY_vertex/native-sessions/launch.xqeMTF.done)
- [examples/named_XZ_profile/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_profile/model.sc)
- [examples/named_XZ_profile/native-sessions/launch.v52Ef1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_profile/native-sessions/launch.v52Ef1)
- [examples/named_XZ_profile/native-sessions/launch.v52Ef1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_profile/native-sessions/launch.v52Ef1.done)
- [examples/named_XZ_vertex/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_vertex/model.sc)
- [examples/named_XZ_vertex/native-sessions/launch.iml3Ac ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_vertex/native-sessions/launch.iml3Ac)
- [examples/named_XZ_vertex/native-sessions/launch.iml3Ac.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_XZ_vertex/native-sessions/launch.iml3Ac.done)
- [examples/named_contour_probe_XY/edited-history.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/edited-history.json)
- [examples/named_contour_probe_XY/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/edited.sc)
- [examples/named_contour_probe_XY/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/model.sc)
- [examples/named_contour_probe_XY/native-sessions/launch.mNcpbK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/native-sessions/launch.mNcpbK)
- [examples/named_contour_probe_XY/native-sessions/launch.mNcpbK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/native-sessions/launch.mNcpbK.done)
- [examples/named_contour_probe_XY/native-sessions/launch.pdJhGq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/native-sessions/launch.pdJhGq)
- [examples/named_contour_probe_XY/native-sessions/launch.pdJhGq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/native-sessions/launch.pdJhGq.done)
- [examples/named_contour_probe_XY/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/reopen-session.json)
- [examples/named_contour_probe_XY/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/session.json)
- [examples/named_contour_probe_XY/topology.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XY/topology.json)
- [examples/named_contour_probe_XZ/edited-history.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/edited-history.json)
- [examples/named_contour_probe_XZ/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/edited.sc)
- [examples/named_contour_probe_XZ/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/model.sc)
- [examples/named_contour_probe_XZ/native-sessions/launch.1S84BS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/native-sessions/launch.1S84BS)
- [examples/named_contour_probe_XZ/native-sessions/launch.1S84BS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/native-sessions/launch.1S84BS.done)
- [examples/named_contour_probe_XZ/native-sessions/launch.gx1nEm ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/native-sessions/launch.gx1nEm)
- [examples/named_contour_probe_XZ/native-sessions/launch.gx1nEm.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/native-sessions/launch.gx1nEm.done)
- [examples/named_contour_probe_XZ/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/reopen-session.json)
- [examples/named_contour_probe_XZ/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/session.json)
- [examples/named_contour_probe_XZ/topology.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_contour_probe_XZ/topology.json)
- [examples/named_corner_bracket/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_corner_bracket/model.sc)
- [examples/named_corner_bracket/native-sessions/launch.hNT9WL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_corner_bracket/native-sessions/launch.hNT9WL)
- [examples/named_corner_bracket/native-sessions/launch.hNT9WL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_corner_bracket/native-sessions/launch.hNT9WL.done)
- [examples/named_history_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_cut/model.sc)
- [examples/named_history_cut/native-sessions/launch.9VdFaK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_cut/native-sessions/launch.9VdFaK)
- [examples/named_history_cut/native-sessions/launch.9VdFaK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_cut/native-sessions/launch.9VdFaK.done)
- [examples/named_history_move/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_move/model.sc)
- [examples/named_history_move/native-sessions/launch.K8zXsY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_move/native-sessions/launch.K8zXsY)
- [examples/named_history_move/native-sessions/launch.K8zXsY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_move/native-sessions/launch.K8zXsY.done)
- [examples/named_history_rename/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rename/model.sc)
- [examples/named_history_rename/native-sessions/launch.xLVitl ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rename/native-sessions/launch.xLVitl)
- [examples/named_history_rename/native-sessions/launch.xLVitl.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rename/native-sessions/launch.xLVitl.done)
- [examples/named_history_rotate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rotate/model.sc)
- [examples/named_history_rotate/native-sessions/launch.gbF3tD ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rotate/native-sessions/launch.gbF3tD)
- [examples/named_history_rotate/native-sessions/launch.gbF3tD.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_history_rotate/native-sessions/launch.gbF3tD.done)
- [examples/named_profile_arc/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_arc/model.sc)
- [examples/named_profile_arc/native-sessions/launch.pOpNF0 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_arc/native-sessions/launch.pOpNF0)
- [examples/named_profile_arc/native-sessions/launch.pOpNF0.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_arc/native-sessions/launch.pOpNF0.done)
- [examples/named_profile_rounded/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_rounded/model.sc)
- [examples/named_profile_rounded/native-sessions/launch.SZMwUc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_rounded/native-sessions/launch.SZMwUc)
- [examples/named_profile_rounded/native-sessions/launch.SZMwUc.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_rounded/native-sessions/launch.SZMwUc.done)
- [examples/named_profile_trimmed/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_trimmed/model.sc)
- [examples/named_profile_trimmed/native-sessions/launch.bg4JYc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_trimmed/native-sessions/launch.bg4JYc)
- [examples/named_profile_trimmed/native-sessions/launch.bg4JYc.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_profile_trimmed/native-sessions/launch.bg4JYc.done)
- [examples/named_public_edit/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/edited.sc)
- [examples/named_public_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/model.sc)
- [examples/named_public_edit/native-sessions/launch.dfJZwC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/native-sessions/launch.dfJZwC)
- [examples/named_public_edit/native-sessions/launch.dfJZwC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/native-sessions/launch.dfJZwC.done)
- [examples/named_public_edit/native-sessions/launch.v6dnuC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/native-sessions/launch.v6dnuC)
- [examples/named_public_edit/native-sessions/launch.v6dnuC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_public_edit/native-sessions/launch.v6dnuC.done)
- [examples/named_removed_vertex/native-sessions/launch.cp71YU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_removed_vertex/native-sessions/launch.cp71YU)
- [examples/named_removed_vertex/native-sessions/launch.cp71YU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_removed_vertex/native-sessions/launch.cp71YU.done)
- [examples/named_wall_hook_named/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_named/model.sc)
- [examples/named_wall_hook_named/native-sessions/launch.G6UY1F ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_named/native-sessions/launch.G6UY1F)
- [examples/named_wall_hook_named/native-sessions/launch.G6UY1F.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_named/native-sessions/launch.G6UY1F.done)
- [examples/named_wall_hook_named/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_named/session.json)
- [examples/named_wall_hook_points/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_points/model.sc)
- [examples/named_wall_hook_points/native-sessions/launch.Cj1pYO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_points/native-sessions/launch.Cj1pYO)
- [examples/named_wall_hook_points/native-sessions/launch.Cj1pYO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_points/native-sessions/launch.Cj1pYO.done)
- [examples/named_wall_hook_points/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/named_wall_hook_points/session.json)
- [examples/native_associative_frame_probe/alignment-history.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/alignment-history.json)
- [examples/native_associative_frame_probe/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/edited.sc)
- [examples/native_associative_frame_probe/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/model.sc)
- [examples/native_associative_frame_probe/native-sessions/launch.C6IPy1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/native-sessions/launch.C6IPy1)
- [examples/native_associative_frame_probe/native-sessions/launch.C6IPy1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/native-sessions/launch.C6IPy1.done)
- [examples/native_associative_frame_probe/native-sessions/launch.tlsS8b ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/native-sessions/launch.tlsS8b)
- [examples/native_associative_frame_probe/native-sessions/launch.tlsS8b.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/native-sessions/launch.tlsS8b.done)
- [examples/native_associative_frame_probe/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/reopen-session.json)
- [examples/native_associative_frame_probe/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_associative_frame_probe/session.json)
- [examples/native_basic_probe_polygon/native-sessions/launch.wh2Dun ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_polygon/native-sessions/launch.wh2Dun)
- [examples/native_basic_probe_polygon/native-sessions/launch.wh2Dun.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_polygon/native-sessions/launch.wh2Dun.done)
- [examples/native_basic_probe_polygon/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_polygon/probe.json)
- [examples/native_basic_probe_polygon/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_polygon/session.json)
- [examples/native_basic_probe_rounded/native-sessions/launch.yFBrbT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded/native-sessions/launch.yFBrbT)
- [examples/native_basic_probe_rounded/native-sessions/launch.yFBrbT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded/native-sessions/launch.yFBrbT.done)
- [examples/native_basic_probe_rounded/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded/probe.json)
- [examples/native_basic_probe_rounded/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded/session.json)
- [examples/native_basic_probe_rounded_expression/native-sessions/launch.1Jy3pz ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded_expression/native-sessions/launch.1Jy3pz)
- [examples/native_basic_probe_rounded_expression/native-sessions/launch.1Jy3pz.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded_expression/native-sessions/launch.1Jy3pz.done)
- [examples/native_basic_probe_rounded_expression/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded_expression/probe.json)
- [examples/native_basic_probe_rounded_expression/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_basic_probe_rounded_expression/session.json)
- [examples/native_cut_faces/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/execution.json)
- [examples/native_cut_faces/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/ir.json)
- [examples/native_cut_faces/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/model.sc)
- [examples/native_cut_faces/native-sessions/launch.brSmQj ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/native-sessions/launch.brSmQj)
- [examples/native_cut_faces/native-sessions/launch.brSmQj.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/native-sessions/launch.brSmQj.done)
- [examples/native_cut_faces/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/preview.png)
- [examples/native_cut_faces/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/session.json)
- [examples/native_cut_faces/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_cut_faces/verification.json)
- [examples/native_hole_4/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_4/model.sc)
- [examples/native_hole_4/native-sessions/launch.VwqMA7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_4/native-sessions/launch.VwqMA7)
- [examples/native_hole_4/native-sessions/launch.VwqMA7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_4/native-sessions/launch.VwqMA7.done)
- [examples/native_hole_4/native-sessions/launch.nG43Ha ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_4/native-sessions/launch.nG43Ha)
- [examples/native_hole_4/native-sessions/launch.nG43Ha.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_4/native-sessions/launch.nG43Ha.done)
- [examples/native_hole_None/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_None/model.sc)
- [examples/native_hole_None/native-sessions/launch.cYHVgX ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_None/native-sessions/launch.cYHVgX)
- [examples/native_hole_None/native-sessions/launch.cYHVgX.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_None/native-sessions/launch.cYHVgX.done)
- [examples/native_hole_None/native-sessions/launch.j2hpEl ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_None/native-sessions/launch.j2hpEl)
- [examples/native_hole_None/native-sessions/launch.j2hpEl.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_None/native-sessions/launch.j2hpEl.done)
- [examples/native_hole_pattern_absolute/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_absolute/model.sc)
- [examples/native_hole_pattern_absolute/native-sessions/launch.ZZcsWx ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_absolute/native-sessions/launch.ZZcsWx)
- [examples/native_hole_pattern_absolute/native-sessions/launch.ZZcsWx.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_absolute/native-sessions/launch.ZZcsWx.done)
- [examples/native_hole_pattern_face/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_face/model.sc)
- [examples/native_hole_pattern_face/native-sessions/launch.N3omBZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_face/native-sessions/launch.N3omBZ)
- [examples/native_hole_pattern_face/native-sessions/launch.N3omBZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_pattern_face/native-sessions/launch.N3omBZ.done)
- [examples/native_hole_rotated/native-sessions/launch.ilIDiw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_rotated/native-sessions/launch.ilIDiw)
- [examples/native_hole_rotated/native-sessions/launch.ilIDiw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_hole_rotated/native-sessions/launch.ilIDiw.done)
- [examples/native_inferred_symbolic_entry/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_inferred_symbolic_entry/model.sc)
- [examples/native_inferred_symbolic_entry/native-sessions/launch.l5gAG3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_inferred_symbolic_entry/native-sessions/launch.l5gAG3)
- [examples/native_inferred_symbolic_entry/native-sessions/launch.l5gAG3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_inferred_symbolic_entry/native-sessions/launch.l5gAG3.done)
- [examples/native_inferred_symbolic_entry/native-sessions/launch.rjUx6S ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_inferred_symbolic_entry/native-sessions/launch.rjUx6S)
- [examples/native_inferred_symbolic_entry/native-sessions/launch.rjUx6S.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_inferred_symbolic_entry/native-sessions/launch.rjUx6S.done)
- [examples/native_public_attachment/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/edited.sc)
- [examples/native_public_attachment/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/model.sc)
- [examples/native_public_attachment/native-sessions/launch.JVwf7d ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/native-sessions/launch.JVwf7d)
- [examples/native_public_attachment/native-sessions/launch.JVwf7d.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/native-sessions/launch.JVwf7d.done)
- [examples/native_public_attachment/native-sessions/launch.Nv7IDG ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/native-sessions/launch.Nv7IDG)
- [examples/native_public_attachment/native-sessions/launch.Nv7IDG.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/native-sessions/launch.Nv7IDG.done)
- [examples/native_public_attachment/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/reopen-session.json)
- [examples/native_public_attachment/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_public_attachment/session.json)
- [examples/native_rotated_faces/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/execution.json)
- [examples/native_rotated_faces/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/ir.json)
- [examples/native_rotated_faces/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/model.sc)
- [examples/native_rotated_faces/native-sessions/launch.CaaNLL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/native-sessions/launch.CaaNLL)
- [examples/native_rotated_faces/native-sessions/launch.CaaNLL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/native-sessions/launch.CaaNLL.done)
- [examples/native_rotated_faces/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/preview.png)
- [examples/native_rotated_faces/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/session.json)
- [examples/native_rotated_faces/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_rotated_faces/verification.json)
- [examples/native_session_notifications/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_session_notifications/model.sc)
- [examples/native_session_notifications/native-sessions/launch.c3Ay8R ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_session_notifications/native-sessions/launch.c3Ay8R)
- [examples/native_session_notifications/native-sessions/launch.c3Ay8R.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_session_notifications/native-sessions/launch.c3Ay8R.done)
- [examples/native_session_notifications/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_session_notifications/session.json)
- [examples/native_slot_probe_center_point/native-sessions/launch.omSuEe ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_center_point/native-sessions/launch.omSuEe)
- [examples/native_slot_probe_center_point/native-sessions/launch.omSuEe.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_center_point/native-sessions/launch.omSuEe.done)
- [examples/native_slot_probe_center_point/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_center_point/probe.json)
- [examples/native_slot_probe_center_to_center/native-sessions/launch.AkJ2tN ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_center_to_center/native-sessions/launch.AkJ2tN)
- [examples/native_slot_probe_center_to_center/native-sessions/launch.AkJ2tN.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_center_to_center/native-sessions/launch.AkJ2tN.done)
- [examples/native_slot_probe_center_to_center/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_center_to_center/probe.json)
- [examples/native_slot_probe_overall/native-sessions/launch.NxvJMN ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_overall/native-sessions/launch.NxvJMN)
- [examples/native_slot_probe_overall/native-sessions/launch.NxvJMN.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_overall/native-sessions/launch.NxvJMN.done)
- [examples/native_slot_probe_overall/probe.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_slot_probe_overall/probe.json)
- [examples/native_sphere_faces/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/execution.json)
- [examples/native_sphere_faces/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/ir.json)
- [examples/native_sphere_faces/native-sessions/launch.XhuXmx ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/native-sessions/launch.XhuXmx)
- [examples/native_sphere_faces/native-sessions/launch.XhuXmx.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/native-sessions/launch.XhuXmx.done)
- [examples/native_sphere_faces/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/session.json)
- [examples/native_sphere_faces/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_sphere_faces/verification.json)
- [examples/native_step_faces/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/execution.json)
- [examples/native_step_faces/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/ir.json)
- [examples/native_step_faces/native-sessions/launch.OF1ho5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/native-sessions/launch.OF1ho5)
- [examples/native_step_faces/native-sessions/launch.OF1ho5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/native-sessions/launch.OF1ho5.done)
- [examples/native_step_faces/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/session.json)
- [examples/native_step_faces/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_step_faces/verification.json)
- [examples/native_two_backend_plate/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/edited.sc)
- [examples/native_two_backend_plate/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/ir.json)
- [examples/native_two_backend_plate/mitcad-reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad-reopen-session.json)
- [examples/native_two_backend_plate/mitcad-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad-session.json)
- [examples/native_two_backend_plate/mitcad/edited.mitcad ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad/edited.mitcad)
- [examples/native_two_backend_plate/mitcad/native-sessions/launch.n89i1a ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad/native-sessions/launch.n89i1a)
- [examples/native_two_backend_plate/mitcad/native-sessions/launch.n89i1a.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad/native-sessions/launch.n89i1a.done)
- [examples/native_two_backend_plate/mitcad/native-sessions/launch.rTDIZp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad/native-sessions/launch.rTDIZp)
- [examples/native_two_backend_plate/mitcad/native-sessions/launch.rTDIZp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad/native-sessions/launch.rTDIZp.done)
- [examples/native_two_backend_plate/mitcad/plate.mitcad ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/mitcad/plate.mitcad)
- [examples/native_two_backend_plate/native-sessions/launch.48YbR7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/native-sessions/launch.48YbR7)
- [examples/native_two_backend_plate/native-sessions/launch.48YbR7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/native-sessions/launch.48YbR7.done)
- [examples/native_two_backend_plate/native-sessions/launch.5M2ddn ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/native-sessions/launch.5M2ddn)
- [examples/native_two_backend_plate/native-sessions/launch.5M2ddn.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/native-sessions/launch.5M2ddn.done)
- [examples/native_two_backend_plate/plate.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/plate.sc)
- [examples/native_two_backend_plate/solidcraft-reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/solidcraft-reopen-session.json)
- [examples/native_two_backend_plate/solidcraft-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/native_two_backend_plate/solidcraft-session.json)
- [examples/nested_components/components.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/components.json)
- [examples/nested_components/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/execution.json)
- [examples/nested_components/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/ir.json)
- [examples/nested_components/logs/20261203-103344/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/diagnostics.json)
- [examples/nested_components/logs/20261203-103344/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/forge.log)
- [examples/nested_components/logs/20261203-103344/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/solidcraft/backend.json)
- [examples/nested_components/logs/20261203-103344/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/solidcraft/session.json)
- [examples/nested_components/logs/20261203-103344/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/logs/20261203-103344/solidcraft/stderr.log)
- [examples/nested_components/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/model.sc)
- [examples/nested_components/native-sessions/launch.GNIWaw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/native-sessions/launch.GNIWaw)
- [examples/nested_components/native-sessions/launch.GNIWaw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/native-sessions/launch.GNIWaw.done)
- [examples/nested_components/native-sessions/launch.qEvBIH ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/native-sessions/launch.qEvBIH)
- [examples/nested_components/native-sessions/launch.qEvBIH.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/native-sessions/launch.qEvBIH.done)
- [examples/nested_components/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/preview.png)
- [examples/nested_components/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/reopen-session.json)
- [examples/nested_components/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/session.json)
- [examples/nested_components/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_components/verification.json)
- [examples/nested_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/execution.json)
- [examples/nested_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/ir.json)
- [examples/nested_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/model.sc)
- [examples/nested_cut/native-sessions/launch.DOWWK3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/native-sessions/launch.DOWWK3)
- [examples/nested_cut/native-sessions/launch.DOWWK3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/native-sessions/launch.DOWWK3.done)
- [examples/nested_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/preview.png)
- [examples/nested_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/session.json)
- [examples/nested_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/session.md)
- [examples/nested_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/solidcraft.stderr.log)
- [examples/nested_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/nested_cut/verification.json)
- [examples/occurrence_placement/components.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/components.json)
- [examples/occurrence_placement/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/execution.json)
- [examples/occurrence_placement/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/ir.json)
- [examples/occurrence_placement/logs/20261203-103343/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/diagnostics.json)
- [examples/occurrence_placement/logs/20261203-103343/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/forge.log)
- [examples/occurrence_placement/logs/20261203-103343/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/solidcraft/backend.json)
- [examples/occurrence_placement/logs/20261203-103343/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/solidcraft/session.json)
- [examples/occurrence_placement/logs/20261203-103343/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/logs/20261203-103343/solidcraft/stderr.log)
- [examples/occurrence_placement/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/model.sc)
- [examples/occurrence_placement/native-sessions/launch.ttIkaI ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/native-sessions/launch.ttIkaI)
- [examples/occurrence_placement/native-sessions/launch.ttIkaI.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/native-sessions/launch.ttIkaI.done)
- [examples/occurrence_placement/native-sessions/launch.vhMfO3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/native-sessions/launch.vhMfO3)
- [examples/occurrence_placement/native-sessions/launch.vhMfO3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/native-sessions/launch.vhMfO3.done)
- [examples/occurrence_placement/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/preview.png)
- [examples/occurrence_placement/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/reopen-session.json)
- [examples/occurrence_placement/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/session.json)
- [examples/occurrence_placement/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/occurrence_placement/verification.json)
- [examples/on_center/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/execution.json)
- [examples/on_center/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/ir.json)
- [examples/on_center/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/model.sc)
- [examples/on_center/native-sessions/launch.KI25hV ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/native-sessions/launch.KI25hV)
- [examples/on_center/native-sessions/launch.KI25hV.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/native-sessions/launch.KI25hV.done)
- [examples/on_center/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/preview.png)
- [examples/on_center/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/session.json)
- [examples/on_center/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/session.md)
- [examples/on_center/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/solidcraft.stderr.log)
- [examples/on_center/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_center/verification.json)
- [examples/on_side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/execution.json)
- [examples/on_side/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/ir.json)
- [examples/on_side/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/model.sc)
- [examples/on_side/native-sessions/launch.RDtgCj ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/native-sessions/launch.RDtgCj)
- [examples/on_side/native-sessions/launch.RDtgCj.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/native-sessions/launch.RDtgCj.done)
- [examples/on_side/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/preview.png)
- [examples/on_side/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/session.json)
- [examples/on_side/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/session.md)
- [examples/on_side/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/solidcraft.stderr.log)
- [examples/on_side/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_side/verification.json)
- [examples/on_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/execution.json)
- [examples/on_top/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/ir.json)
- [examples/on_top/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/model.sc)
- [examples/on_top/native-sessions/launch.e2Iwql ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/native-sessions/launch.e2Iwql)
- [examples/on_top/native-sessions/launch.e2Iwql.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/native-sessions/launch.e2Iwql.done)
- [examples/on_top/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/preview.png)
- [examples/on_top/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/session.json)
- [examples/on_top/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/session.md)
- [examples/on_top/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/solidcraft.stderr.log)
- [examples/on_top/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/on_top/verification.json)
- [examples/overall_False_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_False_edit/model.sc)
- [examples/overall_False_edit/native-sessions/launch.8Fxc6C ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_False_edit/native-sessions/launch.8Fxc6C)
- [examples/overall_False_edit/native-sessions/launch.8Fxc6C.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_False_edit/native-sessions/launch.8Fxc6C.done)
- [examples/overall_False_edit/native-sessions/launch.onaWwB ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_False_edit/native-sessions/launch.onaWwB)
- [examples/overall_False_edit/native-sessions/launch.onaWwB.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_False_edit/native-sessions/launch.onaWwB.done)
- [examples/overall_True_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_True_edit/model.sc)
- [examples/overall_True_edit/native-sessions/launch.YSNUh3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_True_edit/native-sessions/launch.YSNUh3)
- [examples/overall_True_edit/native-sessions/launch.YSNUh3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_True_edit/native-sessions/launch.YSNUh3.done)
- [examples/overall_True_edit/native-sessions/launch.mkAfet ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_True_edit/native-sessions/launch.mkAfet)
- [examples/overall_True_edit/native-sessions/launch.mkAfet.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_True_edit/native-sessions/launch.mkAfet.done)
- [examples/overall_slot/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/execution.json)
- [examples/overall_slot/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/ir.json)
- [examples/overall_slot/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/model.sc)
- [examples/overall_slot/native-sessions/launch.cgVIDL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/native-sessions/launch.cgVIDL)
- [examples/overall_slot/native-sessions/launch.cgVIDL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/native-sessions/launch.cgVIDL.done)
- [examples/overall_slot/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/preview.png)
- [examples/overall_slot/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/session.json)
- [examples/overall_slot/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overall_slot/verification.json)
- [examples/overlapping_bodies/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/execution.json)
- [examples/overlapping_bodies/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/ir.json)
- [examples/overlapping_bodies/logs/20261203-103422/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/diagnostics.json)
- [examples/overlapping_bodies/logs/20261203-103422/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/forge.log)
- [examples/overlapping_bodies/logs/20261203-103422/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/solidcraft/backend.json)
- [examples/overlapping_bodies/logs/20261203-103422/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/solidcraft/session.json)
- [examples/overlapping_bodies/logs/20261203-103422/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/logs/20261203-103422/solidcraft/stderr.log)
- [examples/overlapping_bodies/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/model.sc)
- [examples/overlapping_bodies/native-sessions/launch.2DzrPY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/native-sessions/launch.2DzrPY)
- [examples/overlapping_bodies/native-sessions/launch.2DzrPY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/native-sessions/launch.2DzrPY.done)
- [examples/overlapping_bodies/native-sessions/launch.G3u2A4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/native-sessions/launch.G3u2A4)
- [examples/overlapping_bodies/native-sessions/launch.G3u2A4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/native-sessions/launch.G3u2A4.done)
- [examples/overlapping_bodies/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/preview.png)
- [examples/overlapping_bodies/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/reopen-session.json)
- [examples/overlapping_bodies/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/session.json)
- [examples/overlapping_bodies/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_bodies/verification.json)
- [examples/overlapping_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/execution.json)
- [examples/overlapping_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/ir.json)
- [examples/overlapping_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/model.sc)
- [examples/overlapping_join/native-sessions/launch.w7tqzf ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/native-sessions/launch.w7tqzf)
- [examples/overlapping_join/native-sessions/launch.w7tqzf.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/native-sessions/launch.w7tqzf.done)
- [examples/overlapping_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/preview.png)
- [examples/overlapping_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/session.json)
- [examples/overlapping_join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/session.md)
- [examples/overlapping_join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/solidcraft.stderr.log)
- [examples/overlapping_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/overlapping_join/verification.json)
- [examples/parameter_arc_native/edited-sketch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_arc_native/edited-sketch.json)
- [examples/parameter_arc_native/native-sessions/launch.KiVW55 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_arc_native/native-sessions/launch.KiVW55)
- [examples/parameter_arc_native/native-sessions/launch.KiVW55.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_arc_native/native-sessions/launch.KiVW55.done)
- [examples/parameter_arc_native/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_arc_native/session.json)
- [examples/parameter_at/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_at/model.sc)
- [examples/parameter_at/native-sessions/launch.wedaEr ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_at/native-sessions/launch.wedaEr)
- [examples/parameter_at/native-sessions/launch.wedaEr.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_at/native-sessions/launch.wedaEr.done)
- [examples/parameter_at/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_at/session.json)
- [examples/parameter_box/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/edited.sc)
- [examples/parameter_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/execution.json)
- [examples/parameter_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/ir.json)
- [examples/parameter_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/model.sc)
- [examples/parameter_box/native-sessions/launch.Ua0V9Z ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/native-sessions/launch.Ua0V9Z)
- [examples/parameter_box/native-sessions/launch.Ua0V9Z.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/native-sessions/launch.Ua0V9Z.done)
- [examples/parameter_box/native-sessions/launch.XYWX4X ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/native-sessions/launch.XYWX4X)
- [examples/parameter_box/native-sessions/launch.XYWX4X.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/native-sessions/launch.XYWX4X.done)
- [examples/parameter_box/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/preview.png)
- [examples/parameter_box/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/reopen-session.json)
- [examples/parameter_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/session.json)
- [examples/parameter_box/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box/verification.json)
- [examples/parameter_box_migration/edited_0541.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/edited_0541.sc)
- [examples/parameter_box_migration/migrated_0541.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/migrated_0541.sc)
- [examples/parameter_box_migration/native-sessions/launch.4Kn1Sb ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/native-sessions/launch.4Kn1Sb)
- [examples/parameter_box_migration/native-sessions/launch.4Kn1Sb.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/native-sessions/launch.4Kn1Sb.done)
- [examples/parameter_box_migration/native-sessions/launch.doPNQ0 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/native-sessions/launch.doPNQ0)
- [examples/parameter_box_migration/native-sessions/launch.doPNQ0.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/native-sessions/launch.doPNQ0.done)
- [examples/parameter_box_migration/original_050.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/original_050.sc)
- [examples/parameter_box_migration/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/reopen-session.json)
- [examples/parameter_box_migration/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_box_migration/session.json)
- [examples/parameter_compound_rotate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_compound_rotate/model.sc)
- [examples/parameter_compound_rotate/native-sessions/launch.ZIc9sd ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_compound_rotate/native-sessions/launch.ZIc9sd)
- [examples/parameter_compound_rotate/native-sessions/launch.ZIc9sd.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_compound_rotate/native-sessions/launch.ZIc9sd.done)
- [examples/parameter_compound_rotate/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_compound_rotate/session.json)
- [examples/parameter_cylinder/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_cylinder/model.sc)
- [examples/parameter_cylinder/native-sessions/launch.crFyLU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_cylinder/native-sessions/launch.crFyLU)
- [examples/parameter_cylinder/native-sessions/launch.crFyLU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_cylinder/native-sessions/launch.crFyLU.done)
- [examples/parameter_cylinder/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_cylinder/session.json)
- [examples/parameter_ellipse_2d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_ellipse_2d/model.sc)
- [examples/parameter_ellipse_2d/native-sessions/launch.FTNkAK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_ellipse_2d/native-sessions/launch.FTNkAK)
- [examples/parameter_ellipse_2d/native-sessions/launch.FTNkAK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_ellipse_2d/native-sessions/launch.FTNkAK.done)
- [examples/parameter_ellipse_2d/native-sessions/launch.VDrl0t ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_ellipse_2d/native-sessions/launch.VDrl0t)
- [examples/parameter_ellipse_2d/native-sessions/launch.VDrl0t.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_ellipse_2d/native-sessions/launch.VDrl0t.done)
- [examples/parameter_math/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/execution.json)
- [examples/parameter_math/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/ir.json)
- [examples/parameter_math/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/model.sc)
- [examples/parameter_math/native-sessions/launch.wHYbE9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/native-sessions/launch.wHYbE9)
- [examples/parameter_math/native-sessions/launch.wHYbE9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/native-sessions/launch.wHYbE9.done)
- [examples/parameter_math/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/preview.png)
- [examples/parameter_math/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/session.json)
- [examples/parameter_math/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math/verification.json)
- [examples/parameter_math_round_ties/native-sessions/launch.aoYaQd ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math_round_ties/native-sessions/launch.aoYaQd)
- [examples/parameter_math_round_ties/native-sessions/launch.aoYaQd.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_math_round_ties/native-sessions/launch.aoYaQd.done)
- [examples/parameter_move/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_move/model.sc)
- [examples/parameter_move/native-sessions/launch.4YB0BZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_move/native-sessions/launch.4YB0BZ)
- [examples/parameter_move/native-sessions/launch.4YB0BZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_move/native-sessions/launch.4YB0BZ.done)
- [examples/parameter_move/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_move/session.json)
- [examples/parameter_moved_hole/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_moved_hole/model.sc)
- [examples/parameter_moved_hole/native-sessions/launch.psEXQH ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_moved_hole/native-sessions/launch.psEXQH)
- [examples/parameter_moved_hole/native-sessions/launch.psEXQH.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_moved_hole/native-sessions/launch.psEXQH.done)
- [examples/parameter_moved_hole/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_moved_hole/session.json)
- [examples/parameter_path_radius/edited-sketch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/edited-sketch.json)
- [examples/parameter_path_radius/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/edited.sc)
- [examples/parameter_path_radius/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/execution.json)
- [examples/parameter_path_radius/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/ir.json)
- [examples/parameter_path_radius/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/model.sc)
- [examples/parameter_path_radius/native-sessions/launch.bKLe01 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/native-sessions/launch.bKLe01)
- [examples/parameter_path_radius/native-sessions/launch.bKLe01.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/native-sessions/launch.bKLe01.done)
- [examples/parameter_path_radius/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/preview.png)
- [examples/parameter_path_radius/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/session.json)
- [examples/parameter_path_radius/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius/verification.json)
- [examples/parameter_path_radius_literal/edited-sketch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/edited-sketch.json)
- [examples/parameter_path_radius_literal/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/edited.sc)
- [examples/parameter_path_radius_literal/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/execution.json)
- [examples/parameter_path_radius_literal/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/ir.json)
- [examples/parameter_path_radius_literal/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/model.sc)
- [examples/parameter_path_radius_literal/native-sessions/launch.yiSj51 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/native-sessions/launch.yiSj51)
- [examples/parameter_path_radius_literal/native-sessions/launch.yiSj51.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/native-sessions/launch.yiSj51.done)
- [examples/parameter_path_radius_literal/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/preview.png)
- [examples/parameter_path_radius_literal/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/session.json)
- [examples/parameter_path_radius_literal/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_path_radius_literal/verification.json)
- [examples/parameter_plate/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/execution.json)
- [examples/parameter_plate/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/ir.json)
- [examples/parameter_plate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/model.sc)
- [examples/parameter_plate/native-sessions/launch.YekKcR ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/native-sessions/launch.YekKcR)
- [examples/parameter_plate/native-sessions/launch.YekKcR.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/native-sessions/launch.YekKcR.done)
- [examples/parameter_plate/native-sessions/launch.yog12q ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/native-sessions/launch.yog12q)
- [examples/parameter_plate/native-sessions/launch.yog12q.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/native-sessions/launch.yog12q.done)
- [examples/parameter_plate/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/preview.png)
- [examples/parameter_plate/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/reopen-session.json)
- [examples/parameter_plate/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/session.json)
- [examples/parameter_plate/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate/verification.json)
- [examples/parameter_plate_function/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/execution.json)
- [examples/parameter_plate_function/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/ir.json)
- [examples/parameter_plate_function/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/model.sc)
- [examples/parameter_plate_function/native-sessions/launch.0UPApX ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/native-sessions/launch.0UPApX)
- [examples/parameter_plate_function/native-sessions/launch.0UPApX.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/native-sessions/launch.0UPApX.done)
- [examples/parameter_plate_function/native-sessions/launch.bZxC94 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/native-sessions/launch.bZxC94)
- [examples/parameter_plate_function/native-sessions/launch.bZxC94.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/native-sessions/launch.bZxC94.done)
- [examples/parameter_plate_function/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/preview.png)
- [examples/parameter_plate_function/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/reopen-session.json)
- [examples/parameter_plate_function/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/session.json)
- [examples/parameter_plate_function/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_plate_function/verification.json)
- [examples/parameter_polygon_2d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_2d/model.sc)
- [examples/parameter_polygon_2d/native-sessions/launch.9x0Xw7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_2d/native-sessions/launch.9x0Xw7)
- [examples/parameter_polygon_2d/native-sessions/launch.9x0Xw7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_2d/native-sessions/launch.9x0Xw7.done)
- [examples/parameter_polygon_2d/native-sessions/launch.ETUyZE ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_2d/native-sessions/launch.ETUyZE)
- [examples/parameter_polygon_2d/native-sessions/launch.ETUyZE.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_2d/native-sessions/launch.ETUyZE.done)
- [examples/parameter_polygon_radius/edited-sketch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/edited-sketch.json)
- [examples/parameter_polygon_radius/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/edited.sc)
- [examples/parameter_polygon_radius/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/execution.json)
- [examples/parameter_polygon_radius/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/ir.json)
- [examples/parameter_polygon_radius/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/model.sc)
- [examples/parameter_polygon_radius/native-sessions/launch.Cvxgb1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/native-sessions/launch.Cvxgb1)
- [examples/parameter_polygon_radius/native-sessions/launch.Cvxgb1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/native-sessions/launch.Cvxgb1.done)
- [examples/parameter_polygon_radius/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/preview.png)
- [examples/parameter_polygon_radius/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/session.json)
- [examples/parameter_polygon_radius/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius/verification.json)
- [examples/parameter_polygon_radius_literal/edited-sketch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/edited-sketch.json)
- [examples/parameter_polygon_radius_literal/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/edited.sc)
- [examples/parameter_polygon_radius_literal/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/execution.json)
- [examples/parameter_polygon_radius_literal/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/ir.json)
- [examples/parameter_polygon_radius_literal/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/model.sc)
- [examples/parameter_polygon_radius_literal/native-sessions/launch.2wZmwp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/native-sessions/launch.2wZmwp)
- [examples/parameter_polygon_radius_literal/native-sessions/launch.2wZmwp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/native-sessions/launch.2wZmwp.done)
- [examples/parameter_polygon_radius_literal/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/preview.png)
- [examples/parameter_polygon_radius_literal/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/session.json)
- [examples/parameter_polygon_radius_literal/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_polygon_radius_literal/verification.json)
- [examples/parameter_publication_csg/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/edited.sc)
- [examples/parameter_publication_csg/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/execution.json)
- [examples/parameter_publication_csg/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/ir.json)
- [examples/parameter_publication_csg/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/model.sc)
- [examples/parameter_publication_csg/native-sessions/launch.eys9on ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/native-sessions/launch.eys9on)
- [examples/parameter_publication_csg/native-sessions/launch.eys9on.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/native-sessions/launch.eys9on.done)
- [examples/parameter_publication_csg/native-sessions/launch.kzztDR ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/native-sessions/launch.kzztDR)
- [examples/parameter_publication_csg/native-sessions/launch.kzztDR.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/native-sessions/launch.kzztDR.done)
- [examples/parameter_publication_csg/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/preview.png)
- [examples/parameter_publication_csg/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/reopen-session.json)
- [examples/parameter_publication_csg/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/session.json)
- [examples/parameter_publication_csg/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_publication_csg/verification.json)
- [examples/parameter_radius_fixed_vertex_probe/edited-sketch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_radius_fixed_vertex_probe/edited-sketch.json)
- [examples/parameter_radius_fixed_vertex_probe/native-sessions/launch.e7IJQC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_radius_fixed_vertex_probe/native-sessions/launch.e7IJQC)
- [examples/parameter_radius_fixed_vertex_probe/native-sessions/launch.e7IJQC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_radius_fixed_vertex_probe/native-sessions/launch.e7IJQC.done)
- [examples/parameter_radius_fixed_vertex_probe/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_radius_fixed_vertex_probe/session.json)
- [examples/parameter_rotate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rotate/model.sc)
- [examples/parameter_rotate/native-sessions/launch.E81acY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rotate/native-sessions/launch.E81acY)
- [examples/parameter_rotate/native-sessions/launch.E81acY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rotate/native-sessions/launch.E81acY.done)
- [examples/parameter_rotate/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rotate/session.json)
- [examples/parameter_rounded_2d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rounded_2d/model.sc)
- [examples/parameter_rounded_2d/native-sessions/launch.hrNRz8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rounded_2d/native-sessions/launch.hrNRz8)
- [examples/parameter_rounded_2d/native-sessions/launch.hrNRz8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rounded_2d/native-sessions/launch.hrNRz8.done)
- [examples/parameter_rounded_2d/native-sessions/launch.uwjNOO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rounded_2d/native-sessions/launch.uwjNOO)
- [examples/parameter_rounded_2d/native-sessions/launch.uwjNOO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_rounded_2d/native-sessions/launch.uwjNOO.done)
- [examples/parameter_sphere/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_sphere/model.sc)
- [examples/parameter_sphere/native-sessions/launch.CIeQxA ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_sphere/native-sessions/launch.CIeQxA)
- [examples/parameter_sphere/native-sessions/launch.CIeQxA.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_sphere/native-sessions/launch.CIeQxA.done)
- [examples/parameter_sphere/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_sphere/session.json)
- [examples/parameter_unit_cm/native-sessions/launch.hdKATZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_cm/native-sessions/launch.hdKATZ)
- [examples/parameter_unit_cm/native-sessions/launch.hdKATZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_cm/native-sessions/launch.hdKATZ.done)
- [examples/parameter_unit_cm/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_cm/session.json)
- [examples/parameter_unit_ft/native-sessions/launch.jJIb1i ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_ft/native-sessions/launch.jJIb1i)
- [examples/parameter_unit_ft/native-sessions/launch.jJIb1i.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_ft/native-sessions/launch.jJIb1i.done)
- [examples/parameter_unit_ft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_ft/session.json)
- [examples/parameter_unit_in/native-sessions/launch.LPmMwj ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_in/native-sessions/launch.LPmMwj)
- [examples/parameter_unit_in/native-sessions/launch.LPmMwj.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_in/native-sessions/launch.LPmMwj.done)
- [examples/parameter_unit_in/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_in/session.json)
- [examples/parameter_unit_m/native-sessions/launch.zvy1AS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_m/native-sessions/launch.zvy1AS)
- [examples/parameter_unit_m/native-sessions/launch.zvy1AS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_m/native-sessions/launch.zvy1AS.done)
- [examples/parameter_unit_m/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_m/session.json)
- [examples/parameter_unit_rad/native-sessions/launch.PF0nRI ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_rad/native-sessions/launch.PF0nRI)
- [examples/parameter_unit_rad/native-sessions/launch.PF0nRI.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_rad/native-sessions/launch.PF0nRI.done)
- [examples/parameter_unit_rad/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parameter_unit_rad/session.json)
- [examples/parametric_bottom_box/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/edited.sc)
- [examples/parametric_bottom_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/execution.json)
- [examples/parametric_bottom_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/ir.json)
- [examples/parametric_bottom_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/model.sc)
- [examples/parametric_bottom_box/native-sessions/launch.Aw8HPA ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/native-sessions/launch.Aw8HPA)
- [examples/parametric_bottom_box/native-sessions/launch.Aw8HPA.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/native-sessions/launch.Aw8HPA.done)
- [examples/parametric_bottom_box/native-sessions/launch.BbO8p6 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/native-sessions/launch.BbO8p6)
- [examples/parametric_bottom_box/native-sessions/launch.BbO8p6.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/native-sessions/launch.BbO8p6.done)
- [examples/parametric_bottom_box/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/preview.png)
- [examples/parametric_bottom_box/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/reopen-session.json)
- [examples/parametric_bottom_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/session.json)
- [examples/parametric_bottom_box/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/parametric_bottom_box/verification.json)
- [examples/path_absolute/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/execution.json)
- [examples/path_absolute/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/ir.json)
- [examples/path_absolute/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/model.sc)
- [examples/path_absolute/native-sessions/launch.PbTj1m ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/native-sessions/launch.PbTj1m)
- [examples/path_absolute/native-sessions/launch.PbTj1m.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/native-sessions/launch.PbTj1m.done)
- [examples/path_absolute/native-sessions/launch.sGZpY3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/native-sessions/launch.sGZpY3)
- [examples/path_absolute/native-sessions/launch.sGZpY3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/native-sessions/launch.sGZpY3.done)
- [examples/path_absolute/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/preview.png)
- [examples/path_absolute/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/session.json)
- [examples/path_absolute/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_absolute/verification.json)
- [examples/path_face/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/execution.json)
- [examples/path_face/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/ir.json)
- [examples/path_face/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/model.sc)
- [examples/path_face/native-sessions/launch.3TTLsC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/native-sessions/launch.3TTLsC)
- [examples/path_face/native-sessions/launch.3TTLsC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/native-sessions/launch.3TTLsC.done)
- [examples/path_face/native-sessions/launch.P7nLce ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/native-sessions/launch.P7nLce)
- [examples/path_face/native-sessions/launch.P7nLce.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/native-sessions/launch.P7nLce.done)
- [examples/path_face/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/preview.png)
- [examples/path_face/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/session.json)
- [examples/path_face/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_face/verification.json)
- [examples/path_mixed/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/execution.json)
- [examples/path_mixed/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/ir.json)
- [examples/path_mixed/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/model.sc)
- [examples/path_mixed/native-sessions/launch.UZQUVw ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/native-sessions/launch.UZQUVw)
- [examples/path_mixed/native-sessions/launch.UZQUVw.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/native-sessions/launch.UZQUVw.done)
- [examples/path_mixed/native-sessions/launch.cNA259 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/native-sessions/launch.cNA259)
- [examples/path_mixed/native-sessions/launch.cNA259.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/native-sessions/launch.cNA259.done)
- [examples/path_mixed/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/preview.png)
- [examples/path_mixed/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/session.json)
- [examples/path_mixed/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/path_mixed/verification.json)
- [examples/placement_alternate_anchor/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_alternate_anchor/model.sc)
- [examples/placement_alternate_anchor/native-sessions/launch.7JzpeS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_alternate_anchor/native-sessions/launch.7JzpeS)
- [examples/placement_alternate_anchor/native-sessions/launch.7JzpeS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_alternate_anchor/native-sessions/launch.7JzpeS.done)
- [examples/placement_chained_at/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_chained_at/model.sc)
- [examples/placement_chained_at/native-sessions/launch.nQIv5U ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_chained_at/native-sessions/launch.nQIv5U)
- [examples/placement_chained_at/native-sessions/launch.nQIv5U.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_chained_at/native-sessions/launch.nQIv5U.done)
- [examples/placement_moved_rotate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_moved_rotate/model.sc)
- [examples/placement_moved_rotate/native-sessions/launch.GsGIrn ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_moved_rotate/native-sessions/launch.GsGIrn)
- [examples/placement_moved_rotate/native-sessions/launch.GsGIrn.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/placement_moved_rotate/native-sessions/launch.GsGIrn.done)
- [examples/polygon/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/execution.json)
- [examples/polygon/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/ir.json)
- [examples/polygon/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/model.sc)
- [examples/polygon/native-sessions/launch.3OjgPK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/native-sessions/launch.3OjgPK)
- [examples/polygon/native-sessions/launch.3OjgPK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/native-sessions/launch.3OjgPK.done)
- [examples/polygon/native-sessions/launch.JrdQGY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/native-sessions/launch.JrdQGY)
- [examples/polygon/native-sessions/launch.JrdQGY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/native-sessions/launch.JrdQGY.done)
- [examples/polygon/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/preview.png)
- [examples/polygon/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/reopen-session.json)
- [examples/polygon/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/session.json)
- [examples/polygon/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon/verification.json)
- [examples/polygon_100/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/execution.json)
- [examples/polygon_100/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/ir.json)
- [examples/polygon_100/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/model.sc)
- [examples/polygon_100/native-sessions/launch.1fn5uf ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/native-sessions/launch.1fn5uf)
- [examples/polygon_100/native-sessions/launch.1fn5uf.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/native-sessions/launch.1fn5uf.done)
- [examples/polygon_100/native-sessions/launch.BQj5m9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/native-sessions/launch.BQj5m9)
- [examples/polygon_100/native-sessions/launch.BQj5m9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/native-sessions/launch.BQj5m9.done)
- [examples/polygon_100/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/preview.png)
- [examples/polygon_100/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/reopen-session.json)
- [examples/polygon_100/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/session.json)
- [examples/polygon_100/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_100/verification.json)
- [examples/polygon_20/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/execution.json)
- [examples/polygon_20/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/ir.json)
- [examples/polygon_20/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/model.sc)
- [examples/polygon_20/native-sessions/launch.2mrx2G ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/native-sessions/launch.2mrx2G)
- [examples/polygon_20/native-sessions/launch.2mrx2G.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/native-sessions/launch.2mrx2G.done)
- [examples/polygon_20/native-sessions/launch.g3eSTy ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/native-sessions/launch.g3eSTy)
- [examples/polygon_20/native-sessions/launch.g3eSTy.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/native-sessions/launch.g3eSTy.done)
- [examples/polygon_20/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/preview.png)
- [examples/polygon_20/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/reopen-session.json)
- [examples/polygon_20/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/session.json)
- [examples/polygon_20/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_20/verification.json)
- [examples/polygon_4/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/execution.json)
- [examples/polygon_4/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/ir.json)
- [examples/polygon_4/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/model.sc)
- [examples/polygon_4/native-sessions/launch.r2UI23 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/native-sessions/launch.r2UI23)
- [examples/polygon_4/native-sessions/launch.r2UI23.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/native-sessions/launch.r2UI23.done)
- [examples/polygon_4/native-sessions/launch.zIcNRr ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/native-sessions/launch.zIcNRr)
- [examples/polygon_4/native-sessions/launch.zIcNRr.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/native-sessions/launch.zIcNRr.done)
- [examples/polygon_4/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/preview.png)
- [examples/polygon_4/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/reopen-session.json)
- [examples/polygon_4/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/session.json)
- [examples/polygon_4/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_4/verification.json)
- [examples/polygon_face/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/execution.json)
- [examples/polygon_face/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/ir.json)
- [examples/polygon_face/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/model.sc)
- [examples/polygon_face/native-sessions/launch.ZbAdem ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/native-sessions/launch.ZbAdem)
- [examples/polygon_face/native-sessions/launch.ZbAdem.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/native-sessions/launch.ZbAdem.done)
- [examples/polygon_face/native-sessions/launch.ofsOzT ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/native-sessions/launch.ofsOzT)
- [examples/polygon_face/native-sessions/launch.ofsOzT.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/native-sessions/launch.ofsOzT.done)
- [examples/polygon_face/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/preview.png)
- [examples/polygon_face/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/reopen-session.json)
- [examples/polygon_face/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/session.json)
- [examples/polygon_face/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_face/verification.json)
- [examples/polygon_moved/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/execution.json)
- [examples/polygon_moved/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/ir.json)
- [examples/polygon_moved/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/model.sc)
- [examples/polygon_moved/native-sessions/launch.7Ism9o ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/native-sessions/launch.7Ism9o)
- [examples/polygon_moved/native-sessions/launch.7Ism9o.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/native-sessions/launch.7Ism9o.done)
- [examples/polygon_moved/native-sessions/launch.LNRKo8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/native-sessions/launch.LNRKo8)
- [examples/polygon_moved/native-sessions/launch.LNRKo8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/native-sessions/launch.LNRKo8.done)
- [examples/polygon_moved/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/preview.png)
- [examples/polygon_moved/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/reopen-session.json)
- [examples/polygon_moved/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/session.json)
- [examples/polygon_moved/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/polygon_moved/verification.json)
- [examples/profile_grid_exclude/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/edited.sc)
- [examples/profile_grid_exclude/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/execution.json)
- [examples/profile_grid_exclude/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/ir.json)
- [examples/profile_grid_exclude/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/model.sc)
- [examples/profile_grid_exclude/native-sessions/launch.3LLMTV ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/native-sessions/launch.3LLMTV)
- [examples/profile_grid_exclude/native-sessions/launch.3LLMTV.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/native-sessions/launch.3LLMTV.done)
- [examples/profile_grid_exclude/native-sessions/launch.jEzu4L ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/native-sessions/launch.jEzu4L)
- [examples/profile_grid_exclude/native-sessions/launch.jEzu4L.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/native-sessions/launch.jEzu4L.done)
- [examples/profile_grid_exclude/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/preview.png)
- [examples/profile_grid_exclude/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/reopen-session.json)
- [examples/profile_grid_exclude/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/session.json)
- [examples/profile_grid_exclude/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_exclude/verification.json)
- [examples/profile_grid_select/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/edited.sc)
- [examples/profile_grid_select/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/execution.json)
- [examples/profile_grid_select/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/ir.json)
- [examples/profile_grid_select/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/model.sc)
- [examples/profile_grid_select/native-sessions/launch.M6L4kI ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/native-sessions/launch.M6L4kI)
- [examples/profile_grid_select/native-sessions/launch.M6L4kI.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/native-sessions/launch.M6L4kI.done)
- [examples/profile_grid_select/native-sessions/launch.UxYO9k ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/native-sessions/launch.UxYO9k)
- [examples/profile_grid_select/native-sessions/launch.UxYO9k.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/native-sessions/launch.UxYO9k.done)
- [examples/profile_grid_select/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/preview.png)
- [examples/profile_grid_select/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/reopen-session.json)
- [examples/profile_grid_select/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/session.json)
- [examples/profile_grid_select/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_grid_select/verification.json)
- [examples/profile_points_both/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/edited.sc)
- [examples/profile_points_both/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/execution.json)
- [examples/profile_points_both/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/ir.json)
- [examples/profile_points_both/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/model.sc)
- [examples/profile_points_both/native-sessions/launch.SuJ8R2 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/native-sessions/launch.SuJ8R2)
- [examples/profile_points_both/native-sessions/launch.SuJ8R2.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/native-sessions/launch.SuJ8R2.done)
- [examples/profile_points_both/native-sessions/launch.e8wcw4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/native-sessions/launch.e8wcw4)
- [examples/profile_points_both/native-sessions/launch.e8wcw4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/native-sessions/launch.e8wcw4.done)
- [examples/profile_points_both/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/preview.png)
- [examples/profile_points_both/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/reopen-session.json)
- [examples/profile_points_both/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/session.json)
- [examples/profile_points_both/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_both/verification.json)
- [examples/profile_points_inside/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/edited.sc)
- [examples/profile_points_inside/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/execution.json)
- [examples/profile_points_inside/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/ir.json)
- [examples/profile_points_inside/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/model.sc)
- [examples/profile_points_inside/native-sessions/launch.So9sNt ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/native-sessions/launch.So9sNt)
- [examples/profile_points_inside/native-sessions/launch.So9sNt.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/native-sessions/launch.So9sNt.done)
- [examples/profile_points_inside/native-sessions/launch.vCqKjl ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/native-sessions/launch.vCqKjl)
- [examples/profile_points_inside/native-sessions/launch.vCqKjl.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/native-sessions/launch.vCqKjl.done)
- [examples/profile_points_inside/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/preview.png)
- [examples/profile_points_inside/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/reopen-session.json)
- [examples/profile_points_inside/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/session.json)
- [examples/profile_points_inside/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_inside/verification.json)
- [examples/profile_points_outside/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/edited.sc)
- [examples/profile_points_outside/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/execution.json)
- [examples/profile_points_outside/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/ir.json)
- [examples/profile_points_outside/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/model.sc)
- [examples/profile_points_outside/native-sessions/launch.RQzAmx ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/native-sessions/launch.RQzAmx)
- [examples/profile_points_outside/native-sessions/launch.RQzAmx.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/native-sessions/launch.RQzAmx.done)
- [examples/profile_points_outside/native-sessions/launch.pVrXXW ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/native-sessions/launch.pVrXXW)
- [examples/profile_points_outside/native-sessions/launch.pVrXXW.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/native-sessions/launch.pVrXXW.done)
- [examples/profile_points_outside/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/preview.png)
- [examples/profile_points_outside/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/reopen-session.json)
- [examples/profile_points_outside/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/session.json)
- [examples/profile_points_outside/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/profile_points_outside/verification.json)
- [examples/regular_polygon2d/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/execution.json)
- [examples/regular_polygon2d/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/ir.json)
- [examples/regular_polygon2d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/model.sc)
- [examples/regular_polygon2d/native-sessions/launch.A39FP8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/native-sessions/launch.A39FP8)
- [examples/regular_polygon2d/native-sessions/launch.A39FP8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/native-sessions/launch.A39FP8.done)
- [examples/regular_polygon2d/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/preview.png)
- [examples/regular_polygon2d/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/session.json)
- [examples/regular_polygon2d/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/regular_polygon2d/verification.json)
- [examples/rotate_45/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/execution.json)
- [examples/rotate_45/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/ir.json)
- [examples/rotate_45/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/model.sc)
- [examples/rotate_45/native-sessions/launch.UJ5dk1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/native-sessions/launch.UJ5dk1)
- [examples/rotate_45/native-sessions/launch.UJ5dk1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/native-sessions/launch.UJ5dk1.done)
- [examples/rotate_45/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/preview.png)
- [examples/rotate_45/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/session.json)
- [examples/rotate_45/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/session.md)
- [examples/rotate_45/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/solidcraft.stderr.log)
- [examples/rotate_45/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_45/verification.json)
- [examples/rotate_anchor/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/execution.json)
- [examples/rotate_anchor/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/ir.json)
- [examples/rotate_anchor/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/model.sc)
- [examples/rotate_anchor/native-sessions/launch.KryNd5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/native-sessions/launch.KryNd5)
- [examples/rotate_anchor/native-sessions/launch.KryNd5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/native-sessions/launch.KryNd5.done)
- [examples/rotate_anchor/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/preview.png)
- [examples/rotate_anchor/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/session.json)
- [examples/rotate_anchor/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/session.md)
- [examples/rotate_anchor/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/solidcraft.stderr.log)
- [examples/rotate_anchor/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_anchor/verification.json)
- [examples/rotate_chain/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/execution.json)
- [examples/rotate_chain/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/ir.json)
- [examples/rotate_chain/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/model.sc)
- [examples/rotate_chain/native-sessions/launch.ZGs1BY ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/native-sessions/launch.ZGs1BY)
- [examples/rotate_chain/native-sessions/launch.ZGs1BY.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/native-sessions/launch.ZGs1BY.done)
- [examples/rotate_chain/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/preview.png)
- [examples/rotate_chain/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/session.json)
- [examples/rotate_chain/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/session.md)
- [examples/rotate_chain/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/solidcraft.stderr.log)
- [examples/rotate_chain/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_chain/verification.json)
- [examples/rotate_components/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/execution.json)
- [examples/rotate_components/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/ir.json)
- [examples/rotate_components/logs/20261203-103344/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/diagnostics.json)
- [examples/rotate_components/logs/20261203-103344/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/forge.log)
- [examples/rotate_components/logs/20261203-103344/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/solidcraft/backend.json)
- [examples/rotate_components/logs/20261203-103344/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/solidcraft/session.json)
- [examples/rotate_components/logs/20261203-103344/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/logs/20261203-103344/solidcraft/stderr.log)
- [examples/rotate_components/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/model.sc)
- [examples/rotate_components/native-sessions/launch.6BTYq3 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/native-sessions/launch.6BTYq3)
- [examples/rotate_components/native-sessions/launch.6BTYq3.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/native-sessions/launch.6BTYq3.done)
- [examples/rotate_components/native-sessions/launch.EoHyVL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/native-sessions/launch.EoHyVL)
- [examples/rotate_components/native-sessions/launch.EoHyVL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/native-sessions/launch.EoHyVL.done)
- [examples/rotate_components/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/preview.png)
- [examples/rotate_components/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/reopen-session.json)
- [examples/rotate_components/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/session.json)
- [examples/rotate_components/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_components/verification.json)
- [examples/rotate_hole_probe/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/execution.json)
- [examples/rotate_hole_probe/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/ir.json)
- [examples/rotate_hole_probe/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/model.sc)
- [examples/rotate_hole_probe/native-sessions/launch.gAz2I7 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/native-sessions/launch.gAz2I7)
- [examples/rotate_hole_probe/native-sessions/launch.gAz2I7.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/native-sessions/launch.gAz2I7.done)
- [examples/rotate_hole_probe/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/preview.png)
- [examples/rotate_hole_probe/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/session.json)
- [examples/rotate_hole_probe/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/session.md)
- [examples/rotate_hole_probe/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/solidcraft.stderr.log)
- [examples/rotate_hole_probe/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_hole_probe/verification.json)
- [examples/rotate_shape/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/execution.json)
- [examples/rotate_shape/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/ir.json)
- [examples/rotate_shape/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/model.sc)
- [examples/rotate_shape/native-sessions/launch.xEisyx ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/native-sessions/launch.xEisyx)
- [examples/rotate_shape/native-sessions/launch.xEisyx.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/native-sessions/launch.xEisyx.done)
- [examples/rotate_shape/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/preview.png)
- [examples/rotate_shape/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/session.json)
- [examples/rotate_shape/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/session.md)
- [examples/rotate_shape/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/solidcraft.stderr.log)
- [examples/rotate_shape/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rotate_shape/verification.json)
- [examples/round_boss/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/execution.json)
- [examples/round_boss/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/ir.json)
- [examples/round_boss/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/model.sc)
- [examples/round_boss/native-sessions/launch.bPXjvZ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/native-sessions/launch.bPXjvZ)
- [examples/round_boss/native-sessions/launch.bPXjvZ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/native-sessions/launch.bPXjvZ.done)
- [examples/round_boss/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/preview.png)
- [examples/round_boss/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/session.json)
- [examples/round_boss/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/session.md)
- [examples/round_boss/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/solidcraft.stderr.log)
- [examples/round_boss/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_boss/verification.json)
- [examples/round_size_circle_r/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/edited.sc)
- [examples/round_size_circle_r/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/model.sc)
- [examples/round_size_circle_r/native-sessions/launch.FYl1mH ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/native-sessions/launch.FYl1mH)
- [examples/round_size_circle_r/native-sessions/launch.FYl1mH.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/native-sessions/launch.FYl1mH.done)
- [examples/round_size_circle_r/native-sessions/launch.THGqqR ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/native-sessions/launch.THGqqR)
- [examples/round_size_circle_r/native-sessions/launch.THGqqR.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_circle_r/native-sessions/launch.THGqqR.done)
- [examples/round_size_cone_r/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/edited.sc)
- [examples/round_size_cone_r/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/model.sc)
- [examples/round_size_cone_r/native-sessions/launch.cbtwJ5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/native-sessions/launch.cbtwJ5)
- [examples/round_size_cone_r/native-sessions/launch.cbtwJ5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/native-sessions/launch.cbtwJ5.done)
- [examples/round_size_cone_r/native-sessions/launch.oY0L3s ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/native-sessions/launch.oY0L3s)
- [examples/round_size_cone_r/native-sessions/launch.oY0L3s.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_r/native-sessions/launch.oY0L3s.done)
- [examples/round_size_cone_top_r/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/edited.sc)
- [examples/round_size_cone_top_r/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/model.sc)
- [examples/round_size_cone_top_r/native-sessions/launch.DcyL2o ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/native-sessions/launch.DcyL2o)
- [examples/round_size_cone_top_r/native-sessions/launch.DcyL2o.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/native-sessions/launch.DcyL2o.done)
- [examples/round_size_cone_top_r/native-sessions/launch.ilnPlo ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/native-sessions/launch.ilnPlo)
- [examples/round_size_cone_top_r/native-sessions/launch.ilnPlo.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cone_top_r/native-sessions/launch.ilnPlo.done)
- [examples/round_size_cylinder_r/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/edited.sc)
- [examples/round_size_cylinder_r/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/model.sc)
- [examples/round_size_cylinder_r/native-sessions/launch.gm9zjB ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/native-sessions/launch.gm9zjB)
- [examples/round_size_cylinder_r/native-sessions/launch.gm9zjB.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/native-sessions/launch.gm9zjB.done)
- [examples/round_size_cylinder_r/native-sessions/launch.zNtyYg ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/native-sessions/launch.zNtyYg)
- [examples/round_size_cylinder_r/native-sessions/launch.zNtyYg.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_cylinder_r/native-sessions/launch.zNtyYg.done)
- [examples/round_size_sphere_d/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/edited.sc)
- [examples/round_size_sphere_d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/model.sc)
- [examples/round_size_sphere_d/native-sessions/launch.bLOmYH ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/native-sessions/launch.bLOmYH)
- [examples/round_size_sphere_d/native-sessions/launch.bLOmYH.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/native-sessions/launch.bLOmYH.done)
- [examples/round_size_sphere_d/native-sessions/launch.ljDKYp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/native-sessions/launch.ljDKYp)
- [examples/round_size_sphere_d/native-sessions/launch.ljDKYp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_size_sphere_d/native-sessions/launch.ljDKYp.done)
- [examples/round_through_hole/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/execution.json)
- [examples/round_through_hole/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/ir.json)
- [examples/round_through_hole/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/model.sc)
- [examples/round_through_hole/native-sessions/launch.ZftbtU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/native-sessions/launch.ZftbtU)
- [examples/round_through_hole/native-sessions/launch.ZftbtU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/native-sessions/launch.ZftbtU.done)
- [examples/round_through_hole/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/preview.png)
- [examples/round_through_hole/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/session.json)
- [examples/round_through_hole/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/session.md)
- [examples/round_through_hole/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/solidcraft.stderr.log)
- [examples/round_through_hole/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/round_through_hole/verification.json)
- [examples/rounded_concave/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/execution.json)
- [examples/rounded_concave/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/ir.json)
- [examples/rounded_concave/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/model.sc)
- [examples/rounded_concave/native-sessions/launch.gVGDXP ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/native-sessions/launch.gVGDXP)
- [examples/rounded_concave/native-sessions/launch.gVGDXP.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/native-sessions/launch.gVGDXP.done)
- [examples/rounded_concave/native-sessions/launch.xpS0C9 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/native-sessions/launch.xpS0C9)
- [examples/rounded_concave/native-sessions/launch.xpS0C9.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/native-sessions/launch.xpS0C9.done)
- [examples/rounded_concave/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/preview.png)
- [examples/rounded_concave/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/session.json)
- [examples/rounded_concave/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_concave/verification.json)
- [examples/rounded_face/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/execution.json)
- [examples/rounded_face/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/ir.json)
- [examples/rounded_face/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/model.sc)
- [examples/rounded_face/native-sessions/launch.oP8OBg ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/native-sessions/launch.oP8OBg)
- [examples/rounded_face/native-sessions/launch.oP8OBg.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/native-sessions/launch.oP8OBg.done)
- [examples/rounded_face/native-sessions/launch.y4LRFG ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/native-sessions/launch.y4LRFG)
- [examples/rounded_face/native-sessions/launch.y4LRFG.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/native-sessions/launch.y4LRFG.done)
- [examples/rounded_face/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/preview.png)
- [examples/rounded_face/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/session.json)
- [examples/rounded_face/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_face/verification.json)
- [examples/rounded_rectangle/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/execution.json)
- [examples/rounded_rectangle/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/ir.json)
- [examples/rounded_rectangle/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/model.sc)
- [examples/rounded_rectangle/native-sessions/launch.LyITSN ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/native-sessions/launch.LyITSN)
- [examples/rounded_rectangle/native-sessions/launch.LyITSN.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/native-sessions/launch.LyITSN.done)
- [examples/rounded_rectangle/native-sessions/launch.Wh2yPC ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/native-sessions/launch.Wh2yPC)
- [examples/rounded_rectangle/native-sessions/launch.Wh2yPC.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/native-sessions/launch.Wh2yPC.done)
- [examples/rounded_rectangle/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/preview.png)
- [examples/rounded_rectangle/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/session.json)
- [examples/rounded_rectangle/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle/verification.json)
- [examples/rounded_rectangle2d/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/execution.json)
- [examples/rounded_rectangle2d/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/ir.json)
- [examples/rounded_rectangle2d/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/model.sc)
- [examples/rounded_rectangle2d/native-sessions/launch.wX1anq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/native-sessions/launch.wX1anq)
- [examples/rounded_rectangle2d/native-sessions/launch.wX1anq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/native-sessions/launch.wX1anq.done)
- [examples/rounded_rectangle2d/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/preview.png)
- [examples/rounded_rectangle2d/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/session.json)
- [examples/rounded_rectangle2d/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle2d/verification.json)
- [examples/rounded_rectangle_all_dimensions/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_all_dimensions/model.sc)
- [examples/rounded_rectangle_all_dimensions/native-sessions/launch.2ZI6B8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_all_dimensions/native-sessions/launch.2ZI6B8)
- [examples/rounded_rectangle_all_dimensions/native-sessions/launch.2ZI6B8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_all_dimensions/native-sessions/launch.2ZI6B8.done)
- [examples/rounded_rectangle_all_dimensions/native-sessions/launch.9mSOrK ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_all_dimensions/native-sessions/launch.9mSOrK)
- [examples/rounded_rectangle_all_dimensions/native-sessions/launch.9mSOrK.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_all_dimensions/native-sessions/launch.9mSOrK.done)
- [examples/rounded_rectangle_with_circle/native-sessions/launch.mzaYf5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_with_circle/native-sessions/launch.mzaYf5)
- [examples/rounded_rectangle_with_circle/native-sessions/launch.mzaYf5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/rounded_rectangle_with_circle/native-sessions/launch.mzaYf5.done)
- [examples/shape_pattern_circular/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/edited.sc)
- [examples/shape_pattern_circular/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/execution.json)
- [examples/shape_pattern_circular/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/ir.json)
- [examples/shape_pattern_circular/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/model.sc)
- [examples/shape_pattern_circular/native-sessions/launch.00w3ZS ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/native-sessions/launch.00w3ZS)
- [examples/shape_pattern_circular/native-sessions/launch.00w3ZS.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/native-sessions/launch.00w3ZS.done)
- [examples/shape_pattern_circular/native-sessions/launch.CEZP1b ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/native-sessions/launch.CEZP1b)
- [examples/shape_pattern_circular/native-sessions/launch.CEZP1b.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/native-sessions/launch.CEZP1b.done)
- [examples/shape_pattern_circular/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/preview.png)
- [examples/shape_pattern_circular/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/reopen-session.json)
- [examples/shape_pattern_circular/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/session.json)
- [examples/shape_pattern_circular/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_circular/verification.json)
- [examples/shape_pattern_feature/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/edited.sc)
- [examples/shape_pattern_feature/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/execution.json)
- [examples/shape_pattern_feature/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/ir.json)
- [examples/shape_pattern_feature/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/model.sc)
- [examples/shape_pattern_feature/native-sessions/launch.4Y2V8W ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/native-sessions/launch.4Y2V8W)
- [examples/shape_pattern_feature/native-sessions/launch.4Y2V8W.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/native-sessions/launch.4Y2V8W.done)
- [examples/shape_pattern_feature/native-sessions/launch.UNXuxo ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/native-sessions/launch.UNXuxo)
- [examples/shape_pattern_feature/native-sessions/launch.UNXuxo.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/native-sessions/launch.UNXuxo.done)
- [examples/shape_pattern_feature/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/preview.png)
- [examples/shape_pattern_feature/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/reopen-session.json)
- [examples/shape_pattern_feature/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/session.json)
- [examples/shape_pattern_feature/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_feature/verification.json)
- [examples/shape_pattern_linear/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/edited.sc)
- [examples/shape_pattern_linear/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/execution.json)
- [examples/shape_pattern_linear/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/ir.json)
- [examples/shape_pattern_linear/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/model.sc)
- [examples/shape_pattern_linear/native-sessions/launch.bLJ8Ic ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/native-sessions/launch.bLJ8Ic)
- [examples/shape_pattern_linear/native-sessions/launch.bLJ8Ic.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/native-sessions/launch.bLJ8Ic.done)
- [examples/shape_pattern_linear/native-sessions/launch.lCbcvB ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/native-sessions/launch.lCbcvB)
- [examples/shape_pattern_linear/native-sessions/launch.lCbcvB.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/native-sessions/launch.lCbcvB.done)
- [examples/shape_pattern_linear/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/preview.png)
- [examples/shape_pattern_linear/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/reopen-session.json)
- [examples/shape_pattern_linear/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/session.json)
- [examples/shape_pattern_linear/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_linear/verification.json)
- [examples/shape_pattern_path/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/edited.sc)
- [examples/shape_pattern_path/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/execution.json)
- [examples/shape_pattern_path/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/ir.json)
- [examples/shape_pattern_path/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/model.sc)
- [examples/shape_pattern_path/native-sessions/launch.HgZ6kX ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/native-sessions/launch.HgZ6kX)
- [examples/shape_pattern_path/native-sessions/launch.HgZ6kX.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/native-sessions/launch.HgZ6kX.done)
- [examples/shape_pattern_path/native-sessions/launch.MXSWZ4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/native-sessions/launch.MXSWZ4)
- [examples/shape_pattern_path/native-sessions/launch.MXSWZ4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/native-sessions/launch.MXSWZ4.done)
- [examples/shape_pattern_path/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/preview.png)
- [examples/shape_pattern_path/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/reopen-session.json)
- [examples/shape_pattern_path/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/session.json)
- [examples/shape_pattern_path/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_path/verification.json)
- [examples/shape_pattern_rectangular/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/edited.sc)
- [examples/shape_pattern_rectangular/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/execution.json)
- [examples/shape_pattern_rectangular/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/ir.json)
- [examples/shape_pattern_rectangular/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/model.sc)
- [examples/shape_pattern_rectangular/native-sessions/launch.7lPASk ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/native-sessions/launch.7lPASk)
- [examples/shape_pattern_rectangular/native-sessions/launch.7lPASk.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/native-sessions/launch.7lPASk.done)
- [examples/shape_pattern_rectangular/native-sessions/launch.KsCyDk ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/native-sessions/launch.KsCyDk)
- [examples/shape_pattern_rectangular/native-sessions/launch.KsCyDk.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/native-sessions/launch.KsCyDk.done)
- [examples/shape_pattern_rectangular/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/preview.png)
- [examples/shape_pattern_rectangular/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/reopen-session.json)
- [examples/shape_pattern_rectangular/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/session.json)
- [examples/shape_pattern_rectangular/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/shape_pattern_rectangular/verification.json)
- [examples/side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/execution.json)
- [examples/side/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/ir.json)
- [examples/side/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/model.sc)
- [examples/side/native-sessions/launch.7ildVQ ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/native-sessions/launch.7ildVQ)
- [examples/side/native-sessions/launch.7ildVQ.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/native-sessions/launch.7ildVQ.done)
- [examples/side/native-sessions/launch.N7cQkU ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/native-sessions/launch.N7cQkU)
- [examples/side/native-sessions/launch.N7cQkU.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/native-sessions/launch.N7cQkU.done)
- [examples/side/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/preview.png)
- [examples/side/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/reopen-session.json)
- [examples/side/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/session.json)
- [examples/side/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/side/verification.json)
- [examples/single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/execution.json)
- [examples/single_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/ir.json)
- [examples/single_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/model.sc)
- [examples/single_box/native-sessions/launch.V8JAyp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/native-sessions/launch.V8JAyp)
- [examples/single_box/native-sessions/launch.V8JAyp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/native-sessions/launch.V8JAyp.done)
- [examples/single_box/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/preview.png)
- [examples/single_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/session.json)
- [examples/single_box/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/session.md)
- [examples/single_box/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/solidcraft.stderr.log)
- [examples/single_box/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/single_box/verification.json)
- [examples/sketch_alignment_matrix/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_alignment_matrix/model.sc)
- [examples/sketch_alignment_matrix/native-sessions/launch.qn2cmE ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_alignment_matrix/native-sessions/launch.qn2cmE)
- [examples/sketch_alignment_matrix/native-sessions/launch.qn2cmE.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_alignment_matrix/native-sessions/launch.qn2cmE.done)
- [examples/sketch_alignment_matrix/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_alignment_matrix/session.json)
- [examples/sketch_circular_grid_alignment/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_circular_grid_alignment/model.sc)
- [examples/sketch_circular_grid_alignment/native-sessions/launch.MLbrJ4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_circular_grid_alignment/native-sessions/launch.MLbrJ4)
- [examples/sketch_circular_grid_alignment/native-sessions/launch.MLbrJ4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_circular_grid_alignment/native-sessions/launch.MLbrJ4.done)
- [examples/sketch_circular_grid_alignment/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_circular_grid_alignment/session.json)
- [examples/sketch_pattern_circular/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/edited.sc)
- [examples/sketch_pattern_circular/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/execution.json)
- [examples/sketch_pattern_circular/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/ir.json)
- [examples/sketch_pattern_circular/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/model.sc)
- [examples/sketch_pattern_circular/native-sessions/launch.4Joyk5 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/native-sessions/launch.4Joyk5)
- [examples/sketch_pattern_circular/native-sessions/launch.4Joyk5.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/native-sessions/launch.4Joyk5.done)
- [examples/sketch_pattern_circular/native-sessions/launch.K2GftO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/native-sessions/launch.K2GftO)
- [examples/sketch_pattern_circular/native-sessions/launch.K2GftO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/native-sessions/launch.K2GftO.done)
- [examples/sketch_pattern_circular/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/preview.png)
- [examples/sketch_pattern_circular/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/reopen-session.json)
- [examples/sketch_pattern_circular/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/session.json)
- [examples/sketch_pattern_circular/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_circular/verification.json)
- [examples/sketch_pattern_linear/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/edited.sc)
- [examples/sketch_pattern_linear/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/execution.json)
- [examples/sketch_pattern_linear/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/ir.json)
- [examples/sketch_pattern_linear/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/model.sc)
- [examples/sketch_pattern_linear/native-sessions/launch.Yd70OA ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/native-sessions/launch.Yd70OA)
- [examples/sketch_pattern_linear/native-sessions/launch.Yd70OA.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/native-sessions/launch.Yd70OA.done)
- [examples/sketch_pattern_linear/native-sessions/launch.k3IB09 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/native-sessions/launch.k3IB09)
- [examples/sketch_pattern_linear/native-sessions/launch.k3IB09.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/native-sessions/launch.k3IB09.done)
- [examples/sketch_pattern_linear/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/preview.png)
- [examples/sketch_pattern_linear/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/reopen-session.json)
- [examples/sketch_pattern_linear/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/session.json)
- [examples/sketch_pattern_linear/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_linear/verification.json)
- [examples/sketch_pattern_mirror/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/edited.sc)
- [examples/sketch_pattern_mirror/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/execution.json)
- [examples/sketch_pattern_mirror/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/ir.json)
- [examples/sketch_pattern_mirror/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/model.sc)
- [examples/sketch_pattern_mirror/native-sessions/launch.sy3J7V ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/native-sessions/launch.sy3J7V)
- [examples/sketch_pattern_mirror/native-sessions/launch.sy3J7V.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/native-sessions/launch.sy3J7V.done)
- [examples/sketch_pattern_mirror/native-sessions/launch.tRpQCp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/native-sessions/launch.tRpQCp)
- [examples/sketch_pattern_mirror/native-sessions/launch.tRpQCp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/native-sessions/launch.tRpQCp.done)
- [examples/sketch_pattern_mirror/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/preview.png)
- [examples/sketch_pattern_mirror/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/reopen-session.json)
- [examples/sketch_pattern_mirror/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/session.json)
- [examples/sketch_pattern_mirror/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_mirror/verification.json)
- [examples/sketch_pattern_rectangular/edited.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/edited.sc)
- [examples/sketch_pattern_rectangular/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/execution.json)
- [examples/sketch_pattern_rectangular/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/ir.json)
- [examples/sketch_pattern_rectangular/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/model.sc)
- [examples/sketch_pattern_rectangular/native-sessions/launch.99WDrq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/native-sessions/launch.99WDrq)
- [examples/sketch_pattern_rectangular/native-sessions/launch.99WDrq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/native-sessions/launch.99WDrq.done)
- [examples/sketch_pattern_rectangular/native-sessions/launch.qhVbDj ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/native-sessions/launch.qhVbDj)
- [examples/sketch_pattern_rectangular/native-sessions/launch.qhVbDj.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/native-sessions/launch.qhVbDj.done)
- [examples/sketch_pattern_rectangular/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/preview.png)
- [examples/sketch_pattern_rectangular/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/reopen-session.json)
- [examples/sketch_pattern_rectangular/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/session.json)
- [examples/sketch_pattern_rectangular/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_rectangular/verification.json)
- [examples/sketch_pattern_suppression/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/ir.json)
- [examples/sketch_pattern_suppression/model.py ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/model.py)
- [examples/sketch_pattern_suppression/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/model.sc)
- [examples/sketch_pattern_suppression/native-sessions/launch.IpUZ9O ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/native-sessions/launch.IpUZ9O)
- [examples/sketch_pattern_suppression/native-sessions/launch.IpUZ9O.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/native-sessions/launch.IpUZ9O.done)
- [examples/sketch_pattern_suppression/native-sessions/launch.jVNIVl ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/native-sessions/launch.jVNIVl)
- [examples/sketch_pattern_suppression/native-sessions/launch.jVNIVl.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/native-sessions/launch.jVNIVl.done)
- [examples/sketch_pattern_suppression/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/preview.png)
- [examples/sketch_pattern_suppression/reenabled.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/reenabled.sc)
- [examples/sketch_pattern_suppression/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/reopen-session.json)
- [examples/sketch_pattern_suppression/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_suppression/session.json)
- [examples/sketch_pattern_unequal_pitches/model.py ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/model.py)
- [examples/sketch_pattern_unequal_pitches/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/model.sc)
- [examples/sketch_pattern_unequal_pitches/native-sessions/launch.QAohzW ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/native-sessions/launch.QAohzW)
- [examples/sketch_pattern_unequal_pitches/native-sessions/launch.QAohzW.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/native-sessions/launch.QAohzW.done)
- [examples/sketch_pattern_unequal_pitches/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_pattern_unequal_pitches/session.json)
- [examples/sketch_plate/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/execution.json)
- [examples/sketch_plate/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/ir.json)
- [examples/sketch_plate/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/model.sc)
- [examples/sketch_plate/native-sessions/launch.aDorqq ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/native-sessions/launch.aDorqq)
- [examples/sketch_plate/native-sessions/launch.aDorqq.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/native-sessions/launch.aDorqq.done)
- [examples/sketch_plate/native-sessions/launch.yuB3te ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/native-sessions/launch.yuB3te)
- [examples/sketch_plate/native-sessions/launch.yuB3te.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/native-sessions/launch.yuB3te.done)
- [examples/sketch_plate/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/preview.png)
- [examples/sketch_plate/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/reopen-session.json)
- [examples/sketch_plate/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/session.json)
- [examples/sketch_plate/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/solidcraft.stderr.log)
- [examples/sketch_plate/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sketch_plate/verification.json)
- [examples/slot_family/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/execution.json)
- [examples/slot_family/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/ir.json)
- [examples/slot_family/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/model.sc)
- [examples/slot_family/native-sessions/launch.RoFXF1 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/native-sessions/launch.RoFXF1)
- [examples/slot_family/native-sessions/launch.RoFXF1.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/native-sessions/launch.RoFXF1.done)
- [examples/slot_family/native-sessions/launch.hcD6wV ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/native-sessions/launch.hcD6wV)
- [examples/slot_family/native-sessions/launch.hcD6wV.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/native-sessions/launch.hcD6wV.done)
- [examples/slot_family/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/preview.png)
- [examples/slot_family/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/session.json)
- [examples/slot_family/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/slot_family/verification.json)
- [examples/solid_alignment_matrix/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/solid_alignment_matrix/model.sc)
- [examples/solid_alignment_matrix/native-sessions/launch.QgrZbs ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/solid_alignment_matrix/native-sessions/launch.QgrZbs)
- [examples/solid_alignment_matrix/native-sessions/launch.QgrZbs.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/solid_alignment_matrix/native-sessions/launch.QgrZbs.done)
- [examples/solid_alignment_matrix/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/solid_alignment_matrix/session.json)
- [examples/sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/execution.json)
- [examples/sphere/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/ir.json)
- [examples/sphere/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/model.sc)
- [examples/sphere/native-sessions/launch.wRvDCL ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/native-sessions/launch.wRvDCL)
- [examples/sphere/native-sessions/launch.wRvDCL.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/native-sessions/launch.wRvDCL.done)
- [examples/sphere/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/preview.png)
- [examples/sphere/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/session.json)
- [examples/sphere/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/session.md)
- [examples/sphere/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/solidcraft.stderr.log)
- [examples/sphere/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/sphere/verification.json)
- [examples/split_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/execution.json)
- [examples/split_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/ir.json)
- [examples/split_cut/logs/20261203-103422/diagnostics.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/diagnostics.json)
- [examples/split_cut/logs/20261203-103422/forge.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/forge.log)
- [examples/split_cut/logs/20261203-103422/solidcraft/backend.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/solidcraft/backend.json)
- [examples/split_cut/logs/20261203-103422/solidcraft/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/solidcraft/session.json)
- [examples/split_cut/logs/20261203-103422/solidcraft/stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/logs/20261203-103422/solidcraft/stderr.log)
- [examples/split_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/model.sc)
- [examples/split_cut/native-sessions/launch.5iK2Yu ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/native-sessions/launch.5iK2Yu)
- [examples/split_cut/native-sessions/launch.5iK2Yu.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/native-sessions/launch.5iK2Yu.done)
- [examples/split_cut/native-sessions/launch.jNNE91 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/native-sessions/launch.jNNE91)
- [examples/split_cut/native-sessions/launch.jNNE91.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/native-sessions/launch.jNNE91.done)
- [examples/split_cut/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/reopen-session.json)
- [examples/split_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/session.json)
- [examples/split_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/split_cut/verification.json)
- [examples/stub_absolute_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_absolute_box/execution.json)
- [examples/stub_absolute_composite/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_absolute_composite/execution.json)
- [examples/stub_absolute_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_absolute_sphere/execution.json)
- [examples/stub_align_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_align_top/execution.json)
- [examples/stub_anchor_corner/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_anchor_corner/execution.json)
- [examples/stub_anchored_cylinder/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_anchored_cylinder/execution.json)
- [examples/stub_attach_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_attach_cut/execution.json)
- [examples/stub_attach_side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_attach_side/execution.json)
- [examples/stub_attach_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_attach_top/execution.json)
- [examples/stub_body_copy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_body_copy/execution.json)
- [examples/stub_component_context/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_component_context/execution.json)
- [examples/stub_component_decorator/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_component_decorator/execution.json)
- [examples/stub_composite_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_composite_intersect/execution.json)
- [examples/stub_containing_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_containing_intersect/execution.json)
- [examples/stub_curved_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_curved_intersect/execution.json)
- [examples/stub_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cut/execution.json)
- [examples/stub_cylinder_arbitrary/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_arbitrary/execution.json)
- [examples/stub_cylinder_diagonal/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_diagonal/execution.json)
- [examples/stub_cylinder_negative/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_negative/execution.json)
- [examples/stub_cylinder_scaled/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_scaled/execution.json)
- [examples/stub_cylinder_x/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_x/execution.json)
- [examples/stub_cylinder_y/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_y/execution.json)
- [examples/stub_cylinder_z/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_cylinder_z/execution.json)
- [examples/stub_extrude_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_cut/execution.json)
- [examples/stub_extrude_intersection/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_intersection/execution.json)
- [examples/stub_extrude_interval/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_interval/execution.json)
- [examples/stub_extrude_negative/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_negative/execution.json)
- [examples/stub_extrude_positive/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_positive/execution.json)
- [examples/stub_extrude_symmetric/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_symmetric/execution.json)
- [examples/stub_extrude_tube/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_tube/execution.json)
- [examples/stub_extrude_union/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_union/execution.json)
- [examples/stub_extrude_xz/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_extrude_xz/execution.json)
- [examples/stub_face_through/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_face_through/execution.json)
- [examples/stub_face_through/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_face_through/session.json)
- [examples/stub_independent_bodies/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_independent_bodies/execution.json)
- [examples/stub_independent_bodies/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_independent_bodies/session.json)
- [examples/stub_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_intersect/execution.json)
- [examples/stub_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_join/execution.json)
- [examples/stub_linked_copy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_linked_copy/execution.json)
- [examples/stub_mirror_shape/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_mirror_shape/execution.json)
- [examples/stub_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_move/execution.json)
- [examples/stub_move_cut_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_move_cut_move/execution.json)
- [examples/stub_moved_composite_tool/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_composite_tool/execution.json)
- [examples/stub_moved_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_cut/execution.json)
- [examples/stub_moved_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_join/execution.json)
- [examples/stub_moved_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_moved_sphere/execution.json)
- [examples/stub_nested_components/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_nested_components/execution.json)
- [examples/stub_nested_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_nested_cut/execution.json)
- [examples/stub_occurrence_placement/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_occurrence_placement/execution.json)
- [examples/stub_on_center/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_on_center/execution.json)
- [examples/stub_on_side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_on_side/execution.json)
- [examples/stub_on_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_on_top/execution.json)
- [examples/stub_overlapping_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_overlapping_join/execution.json)
- [examples/stub_parameter_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_parameter_box/execution.json)
- [examples/stub_parameter_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_parameter_box/ir.json)
- [examples/stub_parameter_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_parameter_box/session.json)
- [examples/stub_path_mixed/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_path_mixed/execution.json)
- [examples/stub_polygon/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_polygon/execution.json)
- [examples/stub_rotate_shape/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_rotate_shape/execution.json)
- [examples/stub_round_boss/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_round_boss/execution.json)
- [examples/stub_round_through_hole/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_round_through_hole/execution.json)
- [examples/stub_single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_single_box/execution.json)
- [examples/stub_sketch_plate/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_sketch_plate/execution.json)
- [examples/stub_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_sphere/execution.json)
- [examples/stub_triple_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_triple_join/execution.json)
- [examples/stub_unchanged_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/stub_unchanged_cut/execution.json)
- [examples/torus/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/execution.json)
- [examples/torus/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/ir.json)
- [examples/torus/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/model.sc)
- [examples/torus/native-sessions/launch.cTHTvg ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/native-sessions/launch.cTHTvg)
- [examples/torus/native-sessions/launch.cTHTvg.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/native-sessions/launch.cTHTvg.done)
- [examples/torus/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/preview.png)
- [examples/torus/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/session.json)
- [examples/torus/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus/verification.json)
- [examples/torus_component_copy/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_component_copy/model.sc)
- [examples/torus_component_copy/native-sessions/launch.Twn1s8 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_component_copy/native-sessions/launch.Twn1s8)
- [examples/torus_component_copy/native-sessions/launch.Twn1s8.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_component_copy/native-sessions/launch.Twn1s8.done)
- [examples/torus_cut/native-sessions/launch.ulBw4I ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_cut/native-sessions/launch.ulBw4I)
- [examples/torus_cut/native-sessions/launch.ulBw4I.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_cut/native-sessions/launch.ulBw4I.done)
- [examples/torus_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_edit/model.sc)
- [examples/torus_edit/native-sessions/launch.C7Um30 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_edit/native-sessions/launch.C7Um30)
- [examples/torus_edit/native-sessions/launch.C7Um30.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_edit/native-sessions/launch.C7Um30.done)
- [examples/torus_edit/native-sessions/launch.DXxeQp ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_edit/native-sessions/launch.DXxeQp)
- [examples/torus_edit/native-sessions/launch.DXxeQp.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_edit/native-sessions/launch.DXxeQp.done)
- [examples/torus_intersect/native-sessions/launch.4T6J0t ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_intersect/native-sessions/launch.4T6J0t)
- [examples/torus_intersect/native-sessions/launch.4T6J0t.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_intersect/native-sessions/launch.4T6J0t.done)
- [examples/torus_join/native-sessions/launch.liRUyD ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_join/native-sessions/launch.liRUyD)
- [examples/torus_join/native-sessions/launch.liRUyD.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_join/native-sessions/launch.liRUyD.done)
- [examples/torus_mirror/native-sessions/launch.mYmPLP ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_mirror/native-sessions/launch.mYmPLP)
- [examples/torus_mirror/native-sessions/launch.mYmPLP.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_mirror/native-sessions/launch.mYmPLP.done)
- [examples/torus_pattern/native-sessions/launch.59OpGu ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_pattern/native-sessions/launch.59OpGu)
- [examples/torus_pattern/native-sessions/launch.59OpGu.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_pattern/native-sessions/launch.59OpGu.done)
- [examples/torus_rotate/native-sessions/launch.avHquO ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_rotate/native-sessions/launch.avHquO)
- [examples/torus_rotate/native-sessions/launch.avHquO.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/torus_rotate/native-sessions/launch.avHquO.done)
- [examples/triple_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/execution.json)
- [examples/triple_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/ir.json)
- [examples/triple_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/model.sc)
- [examples/triple_join/native-sessions/launch.qntFLx ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/native-sessions/launch.qntFLx)
- [examples/triple_join/native-sessions/launch.qntFLx.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/native-sessions/launch.qntFLx.done)
- [examples/triple_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/preview.png)
- [examples/triple_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/session.json)
- [examples/triple_join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/session.md)
- [examples/triple_join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/solidcraft.stderr.log)
- [examples/triple_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/triple_join/verification.json)
- [examples/unchanged_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/execution.json)
- [examples/unchanged_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/ir.json)
- [examples/unchanged_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/model.sc)
- [examples/unchanged_cut/native-sessions/launch.y0Spv4 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/native-sessions/launch.y0Spv4)
- [examples/unchanged_cut/native-sessions/launch.y0Spv4.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/native-sessions/launch.y0Spv4.done)
- [examples/unchanged_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/preview.png)
- [examples/unchanged_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/session.json)
- [examples/unchanged_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/session.md)
- [examples/unchanged_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/solidcraft.stderr.log)
- [examples/unchanged_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unchanged_cut/verification.json)
- [examples/unnamed_derived_pattern_count/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unnamed_derived_pattern_count/model.sc)
- [examples/unnamed_derived_pattern_count/native-sessions/launch.0h1972 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unnamed_derived_pattern_count/native-sessions/launch.0h1972)
- [examples/unnamed_derived_pattern_count/native-sessions/launch.0h1972.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unnamed_derived_pattern_count/native-sessions/launch.0h1972.done)
- [examples/unnamed_derived_pattern_count/native-sessions/launch.REMcT2 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unnamed_derived_pattern_count/native-sessions/launch.REMcT2)
- [examples/unnamed_derived_pattern_count/native-sessions/launch.REMcT2.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unnamed_derived_pattern_count/native-sessions/launch.REMcT2.done)
- [examples/unsupported_shell/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unsupported_shell/diagnostic.json)
- [examples/unsupported_shell/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/unsupported_shell/exit_status.json)
- [examples/upstream_edit/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/execution.json)
- [examples/upstream_edit/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/ir.json)
- [examples/upstream_edit/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/model.sc)
- [examples/upstream_edit/native-sessions/launch.Gy0IHh ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/native-sessions/launch.Gy0IHh)
- [examples/upstream_edit/native-sessions/launch.Gy0IHh.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/native-sessions/launch.Gy0IHh.done)
- [examples/upstream_edit/native-sessions/launch.okp5s0 ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/native-sessions/launch.okp5s0)
- [examples/upstream_edit/native-sessions/launch.okp5s0.done ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/native-sessions/launch.okp5s0.done)
- [examples/upstream_edit/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/preview.png)
- [examples/upstream_edit/reopen-session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/reopen-session.json)
- [examples/upstream_edit/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/session.json)
- [examples/upstream_edit/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/examples/upstream_edit/verification.json)
- [logs/api_examples.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/api_examples.log)
- [logs/api_generate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/api_generate.log)
- [logs/api_validate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/api_validate.log)
- [logs/architecture.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/architecture.log)
- [logs/backend.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/backend.log)
- [logs/clean_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/clean_env.log)
- [logs/clean_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/clean_install.log)
- [logs/composition_contract.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/composition_contract.log)
- [logs/composition_evidence.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/composition_evidence.log)
- [logs/dev_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/dev_env.log)
- [logs/dev_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/dev_install.log)
- [logs/format.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/format.log)
- [logs/integration.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/integration.log)
- [logs/lint.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/lint.log)
- [logs/runtime_health.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/runtime_health.log)
- [logs/types.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/types.log)
- [logs/unit.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/unit.log)
- [logs/versions.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/logs/versions.log)
- [manifest.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/manifest.json)
- [mitcad-runtime.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/mitcad-runtime.json)
- [runtime-batch.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/runtime-batch.json)
- [runtime.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/runtime.json)
- [tests/backend.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/backend.xml)
- [tests/coverage.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/coverage.xml)
- [tests/docs.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/docs.xml)
- [tests/integration.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/integration.xml)
- [tests/model-selection.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/model-selection.json)
- [tests/static.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/static.xml)
- [tests/unit.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a407141e04ab200fd7ee5ce1dba27f178a04d04e/step0062/tests/unit.xml)
