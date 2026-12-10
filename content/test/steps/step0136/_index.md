---
title: "step0136"
---

Qualification: **failed**

Qualified source: `befc83777e481a24f903b184719e8a91ca69ffdd`

[Tested source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/)

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/design-log.md)

## Model results

### Single box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/single_box/ir.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_single_box/execution.json)

```python
from cbpf import Box

model = Box(60, 40, 10)
```

### Absolute box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/absolute_box/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_absolute_box/execution.json)

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

### Absolute composite

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/absolute_composite/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_absolute_composite/execution.json)

```python
from cbpf import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

### Absolute sphere

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/absolute_sphere/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_absolute_sphere/execution.json)

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

### Align top

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/align_top/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_align_top/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

### Anchor corner

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/anchor_corner/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_anchor_corner/execution.json)

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

### Anchored cylinder

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/anchored_cylinder/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_anchored_cylinder/execution.json)

```python
from cbpf import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

### Arc center slot

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/arc_center_slot/model.py)

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

### Arc three point slot

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/arc_three_point_slot/model.py)

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

### Assembly alignment

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/assembly_alignment/model.py)

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

### Assembly context

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/assembly_context/model.py)

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    other = board.copy(name="Second")
    other.at(x=80)
```

### Assembly decorator

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/assembly_decorator/model.py)

```python
from cbpf import Box, assembly, component


@component
class Plate:
    def build(self):
        return Box(60, 40, 10)


@assembly
class Frame:
    def build(self):
        first = Plate()
        second = first.copy(name="Right").at(x=80)
        return first + second


model = Frame()
```

### Attach cut

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/attach_cut/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_attach_cut/execution.json)

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

### Attach side

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/attach_side/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_attach_side/execution.json)

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

### Attach top

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/attach_top/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_attach_top/execution.json)

```python
from cbpf import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

### Body copy

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/body_copy/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_body_copy/execution.json)

```python
from cbpf import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

### Center point slot

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/center_point_slot/model.py)

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Center to center slot

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/center_to_center_slot/model.py)

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Chamfer asymmetric

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/chamfer_asymmetric/model.py)

```python
from cbpf import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, distance2=distance2_mm, edges=FRONT + LEFT)
```

### Chamfer vertical

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/chamfer_vertical/model.py)

```python
from cbpf import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

### Compensated dovetail

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/compensated_dovetail/model.py)

```python
"""Straight-flank dovetail with an explicit normal clearance."""

from cbpf import Anchor, Box, Polygon2D, cadmath, grow, half

clearance_mm = 0.2
SLOPE = 0.5
NORMAL_FACTOR = cadmath.sqrt(1 + SLOPE * SLOPE)
# Convert required perpendicular gap to horizontal correction on each flank.
shift = clearance_mm * NORMAL_FACTOR

Polygon2D([(-4, 0), (4, 0), (8, 8), (-8, 8)]).extrude(12, name="Rail")

socket = Box(30, 10, 12, anchor=Anchor.BOTTOM, name="Socket").move(x=40, y=5)
# Extend the cutter past the entry and both axial ends.
mouth = half(grow(7, shift))
inner = half(grow(16, shift))
tool = (
    Polygon2D([(40 - mouth, -1), (40 + mouth, -1), (40 + inner, 8), (40 - inner, 8)])
    .extrude(14)
    .move(z=-1)
)
socket - tool
```

### Compensated pin socket

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/compensated_pin_socket/model.py)

```python
"""Explicit functional clearance and manufacturing correction."""

from cbpf import Box, Compensation, Cylinder, Hole, Vector, grow, shrink

diameter_mm = 10
CLEARANCE = 0.15
EXTERNAL = Compensation(fixed=0.05)
INTERNAL = Compensation(fixed=0.10)

Cylinder(d=shrink(diameter_mm, EXTERNAL), h=8, name="Pin")
socket = Box(20, 20, 8, name="Socket").move(x=30)
socket + Hole(
    d=grow(grow(diameter_mm, CLEARANCE), INTERNAL),
    through_all=True,
    direction=Vector(0, 0, -1),
).at(30, 0, 4)
```

### Component constructor model

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_constructor_model/model.py)

```python
from cbpf import Box, component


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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_context/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/component_context/ir.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_component_context/execution.json)

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

### Component decorator

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_decorator/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/component_decorator/ir.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_component_decorator/execution.json)

```python
from cbpf import Box, Cylinder, component


@component
class Bracket:
    def build(self):
        Box(60, 40, 10)
        Cylinder(d=10, h=20).move(x=45)


Bracket()
Box(10, 10, 10).move(x=-50)
```

### Component parameter model

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_parameter_model/model.py)

```python
from cbpf import Box, component


@component
class Plate:
    width_mm = 60
    depth_mm = 40
    height_mm = 10

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
```

### Component presentation

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_presentation/model.py)

```python
from cbpf import Box, Component, Material, Parameter

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
WOOD = Material("Wood prototype", density_g_cm3=0.7, color="#B08040")
ALUMINUM = Material("Aluminum prototype", density_g_cm3=2.7, color="#AABBCC")
height_mm = Parameter("height_mm", 5)

with Component("Assembly") as model:
    with Component("Bracket") as bracket:
        Box(10, 10, height_mm, name="Default")
        Box(10, 10, 6, name="Metal").move(x=20).with_material(
            "Aluminum prototype", density_g_cm3=2.7, color="#AABBCC"
        )
        with Component("Child", material=WOOD):
            Box(10, 10, 8, name="Wood").move(x=30)
        Box(10, 10, 7, name="Colored").move(x=40).with_appearance("#FF8000")

    bracket.with_material(PETG).with_appearance("#202020")
    bracket.copy(name="Linked").at(x=100)

    with Component("Independent", material=ALUMINUM):
        Box(10, 10, 9, name="IndependentBody").move(x=200)

model.with_material(Material("Unused", density_g_cm3=1.0))
```

### Component properties

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_properties/model.py)

```python
from cbpf import Box, Compensation, ComponentProperties, Material, component, shrink


@component
class Pin:
    diameter_mm = 10
    properties = ComponentProperties()

    def build(self):
        return Box(shrink(self.diameter_mm, self.properties.compensation), 6, 4)


PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
PrintedPin = Pin.with_properties(PRINT)
model = PrintedPin()
```

### Component siblings

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/component_siblings/model.py)

```python
from cbpf import Box, Component, Cylinder, Rectangle2D

with Component("Plate"):
    Box(40, 20, 10) - Cylinder(d=10, h=20)

with Component("Pad"):
    Rectangle2D(10, 10).extrude(6)
```

### Composite intersect

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/composite_intersect/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_composite_intersect/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

### Cone

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cone/model.py)

```python
from cbpf import Cone

Cone(d=40, h=30, top_d=20)
```

### Cone mixed radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cone_mixed_radius/model.py)

```python
from cbpf import Cone

Cone(d=40, top_r=10, h=30)
```

### Configuration optional components

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/configuration_optional_components/model.py)

```python
from cbpf import Assembly, Box, Component, Material, feature

steel = Material("DisplaySteel", density_g_cm3=7.85)


def plate_geometry():
    with feature("PlateBox"):
        return Box(80, 2, 50)


with Assembly("Display") as model:
    with Component("Screen") as screen:
        Box(80, 10, 50)
    screen.with_material(steel)

    with Component("FrontPlate") as front:
        plate_geometry()
    front.with_material(steel)

    with Component("RearPlate") as rear:
        plate_geometry()
    rear.with_material(steel)

    front.at(y=8)
    rear.at(y=-8)

model.configure(
    active="Front",
    columns=(front.feature("PlateBox"), rear.feature("PlateBox")),
    rows={
        "Front": (False, True),
        "Rear": (True, False),
        "Both": (False, False),
        "None": (True, True),
    },
)
```

### Configuration position

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/configuration_position/model.py)

```python
from cbpf import Assembly, Box, Component, Parameter

plate_y_mm = Parameter("plate_y_mm", 8)
plate_z_mm = Parameter("plate_z_mm", 0)

with Assembly("Display") as model:
    with Component("Screen"):
        Box(80, 10, 50)
    with Component("Plate") as plate:
        Box(80, 2, 50)
    plate.at(y=plate_y_mm, z=plate_z_mm)

model.configure(
    active="Front",
    columns=(plate_y_mm, plate_z_mm),
    rows={
        "Front": (8, 0),
        "Rear": (-8, 0),
        "Below": (0, -55),
        "Service": (25, 0),
    },
)
```

### Configured body

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/configured_body/model.py)

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(
    active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)}
)
```

### Configured component

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/configured_component/model.py)

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

### Construction plane

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/construction_plane/model.py)

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Tilted", plane=Plane.XY, origin=(2, 3, 8), rotation=(0, 45, 0)) as sketch:
    Rectangle2D(12, 6)

model = sketch.extrude(4, name="Prism")
```

### Consumer bracket

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/consumer_bracket/model.py)

```python
from cbpf import Close, Down, Edges, Hole, Left, Path2D, Plane, Right, Sketch, Start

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
            Down(thickness_mm, name="outer"),
            Left(length_mm - thickness_mm, name="shoulder"),
            Down(height_mm - thickness_mm, name="inner"),
            Left(thickness_mm, name="top"),
            Close(name="back"),
        ]
    )

body = sketch.extrude(width_mm)
body = body.fillet(fillet_mm, edges=Edges.between("outer", "shoulder"))
body = body + Hole(d=hole_diameter_mm, through_all=True).at(25, -15, 0)
model = body + Hole(d=hole_diameter_mm, through_all=True).at(25, -45, 0)
```

### Consumer plate

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/consumer_plate/model.py)

```python
from cbpf import Anchor, Box, Edges, Hole, half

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/containing_intersect/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_containing_intersect/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

### Contour copy mirror

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/contour_copy_mirror/model.py)

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

### Curved intersect

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/curved_intersect/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_curved_intersect/execution.json)

```python
from cbpf import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

### Cut

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cut/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cut/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

### Cut2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cut2d/model.py)

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

### Cylinder arbitrary

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_arbitrary/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_arbitrary/execution.json)

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

### Cylinder diagonal

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_diagonal/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_diagonal/execution.json)

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

### Cylinder negative

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_negative/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_negative/execution.json)

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

### Cylinder radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_radius/model.py)

```python
from cbpf import Cylinder

Cylinder(r=5, h=20)
```

### Cylinder scaled

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_scaled/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_scaled/execution.json)

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

### Cylinder x

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_x/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_x/execution.json)

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

### Cylinder y

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_y/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_y/execution.json)

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

### Cylinder z

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/cylinder_z/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_z/execution.json)

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

### Dimensional compensation

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/dimensional_compensation/model.py)

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

### Dimensioned constants

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/dimensioned_constants/model.py)

```python
from cbpf import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

### Ellipse2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/ellipse2d/model.py)

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

### Exploded views

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/exploded_views/model.py)

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

### Extrude cut

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_cut/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_cut/execution.json)

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

### Extrude intersection

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_intersection/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_intersection/execution.json)

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

### Extrude interval

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_interval/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_interval/execution.json)

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

### Extrude negative

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_negative/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_negative/execution.json)

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

### Extrude positive

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_positive/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_positive/execution.json)

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

### Extrude symmetric

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_symmetric/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_symmetric/execution.json)

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

### Extrude tube

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_tube/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_tube/execution.json)

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

### Extrude union

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_union/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_union/execution.json)

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

### Extrude xz

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrude_xz/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_xz/execution.json)

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
```

### Extrusion hole bottom

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/extrusion_hole_bottom/model.py)

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5, name="Plate")
model = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

### Face selection

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/face_selection/model.py)

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

### Face through

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/face_through/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_face_through/execution.json)

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

### Fillet hole

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/fillet_hole/model.py)

```python
from cbpf import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
```

### Fillet top

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/fillet_top/model.py)

```python
from cbpf import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

### Fillet vertical

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/fillet_vertical/model.py)

```python
from cbpf import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

### Hinge

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hinge/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_hinge/execution.json)

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf(name="LeafA")
leaf_b = HingeLeaf(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

### Hinge linked

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hinge_linked/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_hinge_linked/execution.json)

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf.instance(name="LeafA")
leaf_b = HingeLeaf.instance(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

### Hole composition

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hole_composition/model.py)

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

### Hole counterbore

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hole_counterbore/model.py)

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Hole countersink

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hole_countersink/model.py)

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Hole face

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hole_face/model.py)

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

### Hole simple

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hole_simple/model.py)

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

### Hole threaded

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/hole_threaded/model.py)

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Independent bodies

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/independent_bodies/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_independent_bodies/execution.json)

```python
from cbpf import Box

base = Box(60, 40, 10)
pin = Box(10, 10, 30).move(x=40)
```

### Intersect

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/intersect/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_intersect/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

### Intersect2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/intersect2d/model.py)

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

### Invalid anchor

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/invalid_anchor/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/invalid_anchor/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/invalid_anchor/exit_status.json)

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.TOP + Anchor.BOTTOM)
```

### Join

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/join/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_join/execution.json)

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Linked copy

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/linked_copy/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/linked_copy/ir.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_linked_copy/execution.json)

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

### Loft frustum

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/loft_frustum/model.py)

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

### Mirror components

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mirror_components/model.py)

```python
from cbpf import Box, Component, Plane

with Component("Frame") as frame:
    with Component("Left"):
        Box(10, 20, 30).move(x=12, y=18, z=20)
    with Component("Right") as right:
        Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ)
    right.move(y=50)

frame.move(x=100)
```

### Mirror hole probe

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mirror_hole_probe/model.py)

```python
from cbpf import Box, Cylinder, Plane

source = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = source.mirror(Plane.YZ) - Cylinder(d=4, h=20).move(x=-15, y=8)
```

### Mirror move

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mirror_move/model.py)

```python
from cbpf import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ).move(x=5)
```

### Mirror shape

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mirror_shape/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_mirror_shape/execution.json)

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

### Mirror xy

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mirror_xy/model.py)

```python
from cbpf import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.XY)
```

### Mirror xz

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mirror_xz/model.py)

```python
from cbpf import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.XZ)
```

### Model set component

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/model_set_component/model.py)

```python
from cbpf import Box, Component

length_mm = 250
width_mm = 27
with Component("Rail") as model:
    Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

### Model set literal

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/model_set_literal/model.py)

```python
from cbpf import Box

length_mm = 250
width_mm = 27
model = Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

### Mounting rail m8

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mounting_rail_m8/model.py)

```python
from cbpf import (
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

### Mounting rail m8 auto suppress set

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mounting_rail_m8_auto_suppress_set/model.py)

```python
from cbpf import (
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
TRANSVERSE_END_MM = 91.7

round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.max(
    0, cadmath.floor((length_mm - TRANSVERSE_END_MM) / REPEAT_PITCH_MM) + 1
)

rail = Box(27, length_mm, 1.25, anchor=Anchor.FRONT_BOTTOM)
with Sketch("Rail openings", plane=rail.face(Faces.TOP)) as openings:
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = SlotOverall2D((0, 32.5), (0, 42.5), 6.4)
    openings.linear_pattern(
        round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y
    )
    openings.linear_pattern(
        longitudinal_slot,
        count=longitudinal_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )
rail = rail - openings.extrude(through_all=True)

# Only the transverse row belongs to this optional cut.
with Sketch("Transverse openings", plane=rail.face(Faces.TOP)) as transverse:
    slot = SlotOverall2D((-7.5, 87.5), (7.5, 87.5), 8.4)
    transverse.linear_pattern(
        slot,
        count=transverse_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
        auto_suppress=True,
    )
model = rail - transverse.extrude(through_all=True)
model.set(length_mm=50)
```

### Mounting rail m8 optional set

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mounting_rail_m8_optional_set/model.py)

```python
from cbpf import (
    Anchor,
    Axis,
    Box,
    Circle2D,
    Faces,
    Sketch,
    SlotOverall2D,
    cadmath,
    num,
)

length_mm = 250

ROUND_PITCH_MM = 50
REPEAT_PITCH_MM = 100
TRANSVERSE_END_MM = 91.7

round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.max(
    1, cadmath.floor((length_mm - TRANSVERSE_END_MM) / REPEAT_PITCH_MM) + 1
)

rail = Box(27, length_mm, 1.25, anchor=Anchor.FRONT_BOTTOM)
with Sketch("Rail openings", plane=rail.face(Faces.TOP)) as openings:
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = SlotOverall2D((0, 32.5), (0, 42.5), 6.4)
    openings.linear_pattern(
        round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y
    )
    openings.linear_pattern(
        longitudinal_slot,
        count=longitudinal_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )
rail = rail - openings.extrude(through_all=True)

# The sketch has at least one source; the physical cut is optional.
with Sketch("Transverse openings", plane=rail.face(Faces.TOP)) as transverse:
    slot = SlotOverall2D((-7.5, 87.5), (7.5, 87.5), 8.4)
    transverse.linear_pattern(
        slot, count=transverse_count, spacing=REPEAT_PITCH_MM, direction=Axis.Y
    )
tool = transverse.extrude(through_all=True)
model = rail - tool

model.feature_suppress_when(tool, length_mm, below=num(TRANSVERSE_END_MM))
model.set(length_mm=50)
```

### Mounting rail m8 set

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/mounting_rail_m8_set/model.py)

```python
from cbpf import (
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

# Construct the complete native history at the nominal length first.
model.set(length_mm=150)
```

### Move

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/move/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_move/execution.json)

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Move cut move

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/move_cut_move/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_move_cut_move/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

### Moved composite tool

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/moved_composite_tool/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_composite_tool/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

### Moved cut

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/moved_cut/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_cut/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

### Moved join

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/moved_join/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_join/execution.json)

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Moved sphere

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/moved_sphere/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_sphere/execution.json)

```python
from cbpf import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

### Nested components

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/nested_components/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/nested_components/ir.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_nested_components/execution.json)

```python
from cbpf import Box, Component, component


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

### Nested cut

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/nested_cut/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_nested_cut/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

### Occurrence placement

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/occurrence_placement/model.py) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/occurrence_placement/ir.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_occurrence_placement/execution.json)

```python
from cbpf import Axis, Box, Component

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

### On center

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/on_center/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_on_center/execution.json)

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

### On side

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/on_side/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_on_side/execution.json)

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

### On top

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/on_top/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_on_top/execution.json)

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

### Optional cut set

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/optional_cut_set/model.py)

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

### Overall slot

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/overall_slot/model.py)

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Overlapping bodies

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/overlapping_bodies/model.py)

```python
from cbpf import Box

base = Box(60, 40, 10)
pin = Box(10, 10, 30)
```

### Overlapping join

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/overlapping_join/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_overlapping_join/execution.json)

```python
from cbpf import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Parameter box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parameter_box/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_parameter_box/execution.json)

```python
from cbpf import Box, Parameter, half, midpoint, num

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parameter_math/model.py)

```python
from cbpf import Box, Parameter, cadmath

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parameter_path_radius/model.py)

```python
from cbpf import Close, Left, Path2D, Right, Start, Up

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

### Parameter plate

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parameter_plate/model.py)

```python
from cbpf import Circle2D, Rectangle2D, Sketch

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parameter_plate_function/model.py)

```python
from cbpf import Circle2D, Rectangle2D, Sketch


def plate(width_mm=60, depth_mm=40, height_mm=10, hole_mm=8, offset_mm=-10):
    with Sketch("Plate") as sketch:
        Rectangle2D(width_mm, depth_mm)
        Circle2D(d=hole_mm).move(x=offset_mm)
    return sketch.extrude(height_mm)


model = plate()
```

### Parameter polygon radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parameter_polygon_radius/model.py)

```python
from cbpf import Polygon2D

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

### Parametric bottom box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/parametric_bottom_box/model.py)

```python
from cbpf import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

### Path absolute

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/path_absolute/model.py)

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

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

### Path mixed

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/path_mixed/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_path_mixed/execution.json)

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/polygon/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_polygon/execution.json)

```python
from cbpf import Polygon2D, Sketch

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

### Presentation

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/presentation/model.py)

```python
from cbpf import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

### Profile grid exclude

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/profile_grid_exclude/model.py)

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/profile_grid_select/model.py)

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/profile_points_both/model.py)

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

### Profile points inside

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/profile_points_inside/model.py)

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

### Profile points outside

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/profile_points_outside/model.py)

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

### Regular polygon2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/regular_polygon2d/model.py)

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

### Reusable construction plane

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/reusable_construction_plane/model.py)

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

### Revolve cylinder

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/revolve_cylinder/model.py)

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

### Rotate 45

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_45/model.py)

```python
from cbpf import Box

model = Box(10, 20, 30).rotate(z=45)
```

### Rotate anchor

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_anchor/model.py)

```python
from cbpf import Anchor, Box

model = Box(10, 20, 30, anchor=Anchor.BOTTOM_LEFT).move(x=100).rotate(y=90)
```

### Rotate axis angle

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_axis_angle/model.py)

```python
from cbpf import Axis, Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(Axis.Z, 90)
```

### Rotate chain

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_chain/model.py)

```python
from cbpf import Box

model = Box(10, 20, 30).rotate(x=90).rotate(z=90).move(x=50)
```

### Rotate components

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_components/model.py)

```python
from cbpf import Box, Component

with Component("Frame") as frame:
    with Component("Left"):
        Box(10, 20, 30).move(x=12, y=18, z=20)
    with Component("Right") as right:
        Box(10, 20, 30).move(x=12, y=18, z=20).rotate(z=90)
    right.move(y=50)

frame.move(x=100)
```

### Rotate hole probe

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_hole_probe/model.py)

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90) - Cylinder(d=4, h=20).move(x=-8, y=15)
```

### Rotate shape

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rotate_shape/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_rotate_shape/execution.json)

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

### Round boss

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/round_boss/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_round_boss/execution.json)

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

### Round through hole

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/round_through_hole/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_round_through_hole/execution.json)

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

### Rounded rectangle

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rounded_rectangle/model.py)

```python
from cbpf import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

### Rounded rectangle2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/rounded_rectangle2d/model.py)

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

### Shape pattern circular

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/shape_pattern_circular/model.py)

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

### Shape pattern feature

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/shape_pattern_feature/model.py)

```python
from cbpf import Axis, Box, Cylinder, feature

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/shape_pattern_linear/model.py)

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

### Shape pattern path

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/shape_pattern_path/model.py)

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

### Shape pattern rectangular

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/shape_pattern_rectangular/model.py)

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

### Sheet blank

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_blank/model.py)

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

### Sheet contour

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_contour/model.py)

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

### Sheet edge flange

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_edge_flange/model.py)

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

### Sheet fold

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_fold/model.py)

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

### Sheet hem

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_hem/model.py)

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

### Sheet path flange

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_path_flange/model.py)

```python
from cbpf import Plane, Rectangle2D, Sketch

radius_mm = 3

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Path", plane=Plane.XZ) as sketch:
    path = sketch.chain(start=(40, 2)).line_to((40, 14)).finish()
model = sheet.path_flange(edge=(40, 0, 2), path=path, radius=radius_mm)
```

### Sheet perforate

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sheet_perforate/model.py)

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

### Shell box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/shell_box/model.py)

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

### Sketch pattern circular

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sketch_pattern_circular/model.py)

```python
from cbpf import Box, Circle2D, Faces, Sketch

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sketch_pattern_linear/model.py)

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sketch_pattern_mirror/model.py)

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

### Sketch pattern rectangular

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sketch_pattern_rectangular/model.py)

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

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

### Sketch plate

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sketch_plate/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_sketch_plate/execution.json)

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

### Sketch plate radius

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sketch_plate_radius/model.py)

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(r=4).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

### Slot family

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/slot_family/model.py)

```python
from cbpf import (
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

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sphere/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_sphere/execution.json)

```python
from cbpf import Sphere

model = Sphere(10)
```

### Sphere diameter

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/sphere_diameter/model.py)

```python
from cbpf import Sphere

Sphere(d=20)
```

### Tapered box

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/tapered_box/model.py)

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

### Technical drawing

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/technical_drawing/model.py)

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

### Text2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/text2d/model.py)

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

### Torus

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/torus/model.py)

```python
from cbpf import Torus

Torus(major=30, minor=5)
```

### Triple join

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/triple_join/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_triple_join/execution.json)

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Tube oval

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/tube_oval/model.py)

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

### Tube rect

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/tube_rect/model.py)

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

### Tube round

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/tube_round/model.py)

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

### Unchanged cut

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/unchanged_cut/model.py) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_unchanged_cut/execution.json)

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

### Union2d

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/union2d/model.py)

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

### Unsupported shell

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/befc83777e481a24f903b184719e8a91ca69ffdd/examples/unsupported_shell/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/unsupported_shell/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/unsupported_shell/exit_status.json)

```python
from cbpf import Shell

model = Shell()
```

## Qualification checks

| Gate | Status |
| --- | --- |
| static | failed |
| unit | passed |
| integration | passed |
| docs | failed |
| backend | blocked |
| lint | passed  |
| format | failed Exit status 1 |
| dev_env | passed  |
| clean_env | passed  |
| dev_install | passed  |
| versions | passed  |
| clean_install | passed  |
| types | failed Exit status 1 |
| architecture | passed  |
| tooling_tests | passed  |
| active_api_contract | passed  |
| composition_contract | passed  |
| test_contracts | passed  |
| unit | passed  |
| api_preflight | passed  |
| api_contract | passed  |
| integration | passed  |
| api_examples | passed  |
| runtime_health | blocked Prerequisites: format, types |
| backend | blocked Prerequisites: runtime_health |
| composition_evidence | blocked Prerequisites: runtime_health |
| api_generate | passed  |
| api_validate | failed Exit status 1 |
## API documentation

- [Modeling Guide](modeling-guide/)
- [API Reference](api/)
- [Cheatsheet](cheatsheet/)
- [Specifications](specifications/)
- [Developer Reference](reference/)
- [Developer Concepts](concepts/)

## Test results

| Suite | Passed | Failed | Errors | Skipped | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| [api-active](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/api-active.xml) | 1 | 0 | 0 | 0 | 0.940 |
| [docs-contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/docs-contract.xml) | 1 | 0 | 0 | 0 | 0.093 |
| [docs](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/docs.xml) | 0 | 1 | 0 | 0 | 0.061 |
| [integration](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/integration.xml) | 474 | 0 | 0 | 0 | 3.728 |
| [static](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/static.xml) | 7 | 0 | 0 | 0 | 1.136 |
| [tooling](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/tooling.xml) | 512 | 0 | 0 | 0 | 34.328 |
| [unit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/unit.xml) | 1394 | 0 | 0 | 0 | 8.857 |

### api-active cases

| Test | Status | Seconds |
| --- | --- | ---: |
| modules.documentation.tests.test_api_contracts.test_real_contracts_and_bindings&#91;step0136&#93; | passed | 0.835 |

### docs-contract cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs_contract.test_public_api_source_contract | passed | 0.045 |

### docs cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs.test_public_api_and_qualified_evidence | failed | 0.014 |

**tests.integration.test_docs.test_public_api_and_qualified_evidence**

```text
def test_public_api_and_qualified_evidence() -> None:
        docs = Path(os.environ["FORGE_EVIDENCE"]) / "docs"
        data = json.loads((docs / "modeling.json").read_text(encoding="utf-8"))
        for item in data["operations"]:
            assert item["support"]["Stub"] in {"simulated", "not verified"}
            assert item["support"]["SolidCraft"] in {"observed", "not verified"}
            for path in item["evidence"].values():
                assert (docs / path).is_file()
        for item in data["operations"]:
            if item["id"].startswith("cadmath."):
>               assert item["support"]["SolidCraft"] == "observed"
E               AssertionError: assert 'not verified' == 'observed'
E                 
E                 - observed
E                 + not verified

tests/integration/test_docs.py:16: AssertionError
```

### integration cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.source.test_attachment_translation.test_attachment_axis_and_native_binding | passed | 0.002 |
| tests.integration.source.test_attachment_translation.test_native_attachment_keeps_nonconsuming_support_and_symbolic_offset | passed | 0.001 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = Box(1, 2, 3)-2&#93; | passed | 0.003 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = a.move(x=4)-1&#93; | passed | 0.002 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = Box(2, 3, 4); c = a + b-1&#93; | passed | 0.002 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = a; c = a.move(x=4)-1&#93; | passed | 0.002 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;a = Box(1, 2, 3); b = Box(2, 3, 4).on(a.top)-2&#93; | passed | 0.002 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;Rectangle2D(4, 4).extrude(2)-1&#93; | passed | 0.001 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;(Rectangle2D(4, 4) - Circle2D(d=2)).extrude(2)-1&#93; | passed | 0.002 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;with Sketch() as sketch:\n    Rectangle2D(4, 4)-1&#93; | passed | 0.001 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;with Sketch() as sketch:\n    Rectangle2D(4, 4)\nsketch.extrude(2)-1&#93; | passed | 0.002 |
| tests.integration.source.test_authoring.test_implicit_roots&#91;Box(1, 2, 3); model = Box(2, 3, 4)-1&#93; | passed | 0.001 |
| tests.integration.source.test_authoring.test_collection_resets_on_error | passed | 0.002 |
| tests.integration.source.test_backend_core_contracts.test_backend_contract_identity | passed | 0.000 |
| tests.integration.source.test_backend_core_contracts.test_backend_service_import_identity | passed | 0.000 |
| tests.integration.source.test_backend_execution.test_composite_binds_observed_target | passed | 0.002 |
| tests.integration.source.test_backend_execution.test_invalid_join_result | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_lifecycle_and_reopen | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_unsupported_geometry_does_not_send_commands | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_missing_runtime | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_real_session_validates_scripted_responses&#91;not JSON-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_real_session_validates_scripted_responses&#91;response1-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_real_session_validates_scripted_responses&#91;response2-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_original_error_survives_unused_fixture | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_split_boolean_body_changes | passed | 0.001 |
| tests.integration.source.test_backend_execution.test_composite_tool_consumes_only_observed_tool | passed | 0.003 |
| tests.integration.source.test_body_copy.test_native_copy_wire_contract | passed | 0.005 |
| tests.integration.source.test_body_copy.test_copy_is_native_not_a_second_source_realization | passed | 0.001 |
| tests.integration.source.test_body_copy.test_copy_precedes_later_source_cut | passed | 0.001 |
| tests.integration.source.test_body_copy.test_equal_shapes_are_distinct_copy_sources | passed | 0.001 |
| tests.integration.source.test_body_copy.test_explicit_copy_selection_removes_only_source | passed | 0.001 |
| tests.integration.source.test_body_copy.test_duplicate_explicit_final_names_are_rejected | passed | 0.001 |
| tests.integration.source.test_body_copy.test_invalid_native_copy_or_rename_response&#91;4-changes0&#93; | passed | 0.004 |
| tests.integration.source.test_body_copy.test_invalid_native_copy_or_rename_response&#91;4-changes1&#93; | passed | 0.004 |
| tests.integration.source.test_body_copy.test_invalid_native_copy_or_rename_response&#91;4-changes2&#93; | passed | 0.004 |
| tests.integration.source.test_body_copy.test_invalid_native_copy_or_rename_response&#91;5-changes3&#93; | passed | 0.004 |
| tests.integration.source.test_body_copy.test_cross_group_copy_is_not_rebuilt | passed | 0.003 |
| tests.integration.source.test_body_copy.test_copy_within_component_is_one_native_source | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_invalid_mirror_results&#91;4-changes0&#93; | passed | 0.003 |
| tests.integration.source.test_body_transformations.test_invalid_mirror_results&#91;4-changes1&#93; | passed | 0.002 |
| tests.integration.source.test_body_transformations.test_invalid_mirror_results&#91;5-changes2&#93; | passed | 0.003 |
| tests.integration.source.test_body_transformations.test_invalid_mirror_results&#91;5-changes3&#93; | passed | 0.002 |
| tests.integration.source.test_body_transformations.test_rotate_copy_keeps_source_realization_single | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_invalid_native_rotation_response&#91;changes0&#93; | passed | 0.003 |
| tests.integration.source.test_body_transformations.test_invalid_native_rotation_response&#91;changes1&#93; | passed | 0.003 |
| tests.integration.source.test_body_transformations.test_invalid_native_rotation_response&#91;changes2&#93; | passed | 0.002 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;0-X-x&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;0-Y-y&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;0-Z-z&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;45-X-x&#93; | passed | 0.002 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;45-Y-y&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;45-Z-z&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;-90-X-x&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;-90-Y-y&#93; | passed | 0.001 |
| tests.integration.source.test_body_transformations.test_axis_angle_and_xyz_forms_are_identical&#91;-90-Z-z&#93; | passed | 0.001 |
| tests.integration.source.test_cli_native_host.test_cli_captures_host_paths_before_model_execution | passed | 0.003 |
| tests.integration.source.test_compensation_source.test_compensation_example_preserves_exact_ir | passed | 0.002 |
| tests.integration.source.test_component_properties_source.test_component_property_profile | passed | 0.002 |
| tests.integration.source.test_component_properties_source.test_variant_identity_and_full_replacement | passed | 0.003 |
| tests.integration.source.test_component_properties_source.test_direct_variant_root&#91;model = Pin.with_compensation(Compensation(fixed=0.1))()&#93; | passed | 0.002 |
| tests.integration.source.test_component_properties_source.test_direct_variant_root&#91;model = Pin.with_compensation(Compensation(fixed=0.1)).instance()&#93; | passed | 0.001 |
| tests.integration.source.test_component_properties_source.test_direct_variant_root&#91;PRINTED = Pin.with_compensation(Compensation(fixed=0.1))\nmodel = PRINTED()&#93; | passed | 0.001 |
| tests.integration.source.test_component_properties_source.test_legacy_properties_and_non_opted_in_rejection | passed | 0.002 |
| tests.integration.source.test_component_properties_source.test_child_does_not_inherit | passed | 0.002 |
| tests.integration.source.test_component_properties_source.test_constructor_profile_defaults_and_selection | passed | 0.002 |
| tests.integration.source.test_component_properties_source.test_constructor_cannot_shadow_typed_profile | passed | 0.001 |
| tests.integration.source.test_composed_cut_pattern.test_composed_cut_binds_ordered_observed_features | passed | 0.002 |
| tests.integration.source.test_composed_cut_pattern.test_symbolic_placed_composed_cut_retains_offsets | passed | 0.003 |
| tests.integration.source.test_composed_cut_pattern.test_composed_cut_scope_does_not_change_other_booleans | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_preserves_exact_model_intent | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_rejects_invalid_intent&#91;active="Medium"-active="Missing"&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_rejects_invalid_intent&#91;(60, 0, True)-(60, 0, 1)&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_rejects_invalid_intent&#91;(60, 0, True)-(60, 0)&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_rejects_invalid_intent&#91;(60, 0, True)-60&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_rejects_invalid_intent&#91;(size_mm, installed, pin)-(size_mm, size_mm, pin)&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_configuration_rejects_invalid_intent&#91;(installed, 1)-(Parameter('installed', 0, unit=''), 1)&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_component_configuration_references_definition_not_occurrence | passed | 0.005 |
| tests.integration.source.test_configuration_source.test_configuration_cannot_be_silently_discarded_by_later_geometry | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_sheet_switch_propagates_through_linked_component&#91;120&#93; | passed | 0.004 |
| tests.integration.source.test_configuration_source.test_sheet_switch_propagates_through_linked_component&#91;50&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_independent_sheet_switches_from_reusable_arguments&#91;50&#93; | passed | 0.007 |
| tests.integration.source.test_configuration_source.test_independent_sheet_switches_from_reusable_arguments&#91;100&#93; | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_independent_sheet_switches_from_reusable_arguments&#91;120&#93; | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_fixed_sheet_switches_have_no_editable_configuration_columns | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_invalid_fixed_sheet_switch_driver&#91;True&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_fixed_sheet_switch_driver&#91;float('inf')&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_fixed_sheet_switch_driver&#91;float('nan')&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_independent_sheet_definitions_can_share_one_editable_driver | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_duplicate_automatic_sheet_target_is_rejected | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_MM = 50-FIXED_MM-50&#93; | passed | 0.008 |
| tests.integration.source.test_configuration_source.test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_MM = 100-FIXED_MM-100&#93; | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_MM = 120-FIXED_MM-120&#93; | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_fixed_expression_arguments_preserve_switch_intent&#91;FIXED_CM = 10-FIXED_CM-100&#93; | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_fixed_expression_arguments_preserve_switch_intent&#91;DEPTH_MM = 555\nPROFILE_MM = 18-DEPTH_MM - 2 * PROFILE_MM-519&#93; | passed | 0.007 |
| tests.integration.source.test_configuration_source.test_fixed_expression_arguments_preserve_switch_intent&#91;DEPTH_CM = 12\nPROFILE_MM = 10-DEPTH_CM - 2 * PROFILE_MM-100&#93; | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_invalid_expression_sheet_switch_driver&#91;FIXED_DEG = 50-FIXED_DEG&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_expression_sheet_switch_driver&#91;LENGTH_MM = 100\nWIDTH_MM = 2-LENGTH_MM / WIDTH_MM&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_expression_sheet_switch_driver&#91;LENGTH_MM = 100-LENGTH_MM / 0&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_expression_sheet_switch_driver&#91;LENGTH_MM = 100-LENGTH_MM * 1e308&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_expression_sheet_switch_driver&#91;-self.depth_mm + 1&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_invalid_expression_sheet_switch_driver&#91;-Parameter("derived_mm", self.depth_mm + 1)&#93; | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_editable_sheet_switch_threshold_retains_display_unit | passed | 0.006 |
| tests.integration.source.test_configuration_source.test_independent_box_creation_columns | passed | 0.003 |
| tests.integration.source.test_configuration_source.test_creation_feature_rejects_unqualified_targets&#91;with feature("Body") as box:\n    model = Box(80, 2, 50)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | passed | 0.001 |
| tests.integration.source.test_configuration_source.test_creation_feature_rejects_unqualified_targets&#91;with Component("Part") as model:\n    with feature("Body") as box:\n        body = Box(80, 2, 50)\n    body - Box(4, 4, 4)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | passed | 0.002 |
| tests.integration.source.test_configuration_source.test_creation_feature_rejects_unqualified_targets&#91;with feature("Body", suppressed=True):\n    model = Box(80, 2, 50)-INVALID_FEATURE&#93; | passed | 0.001 |
| tests.integration.source.test_dimensioned_constants.test_dimensioned_constant_pattern_count | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_MM-100-100&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_CM-10-100&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_M-0.1-100&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_IN-2-50.8&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;PITCH_FT-1-304.8&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;ANGLE_DEG-90-90&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_module_constant_canonical_number&#91;ANGLE_RAD-1.5707963267948966-90&#93; | passed | 0.002 |
| tests.integration.source.test_dimensioned_constants.test_constant_parameter_display_units_are_not_double_scaled | passed | 0.001 |
| tests.integration.source.test_dimensioned_constants.test_incompatible_dimensioned_constant_rejected | passed | 0.001 |
| tests.integration.source.test_dimensioned_constants.test_global_constant_usable_in_function_root | passed | 0.001 |
| tests.integration.source.test_drawing_source.test_final_drawing_declaration | passed | 0.004 |
| tests.integration.source.test_drawing_source.test_assembly_drawing_targets_exact_occurrence | passed | 0.002 |
| tests.integration.source.test_drawing_source.test_drawing_in_component_build_rejected | passed | 0.001 |
| tests.integration.source.test_example_replay.test_scripted_connector_evidence | passed | 0.105 |
| tests.integration.source.test_example_replay.test_sketch_ir_and_scripted_connector | passed | 0.003 |
| tests.integration.source.test_example_replay.test_polygon_script_and_observed_identities | passed | 0.003 |
| tests.integration.source.test_example_replay.test_mixed_path_independent_connector_fixture | passed | 0.004 |
| tests.integration.source.test_example_replay.test_parameter_script_and_observed_commands | passed | 0.004 |
| tests.integration.source.test_exploded_view_source.test_exploded_document_and_native_binding | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_invalid_exploded_views&#91;model = assembly.with_exploded_view("V", scale=0)&#93; | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_invalid_exploded_views&#91;model = assembly.with_exploded_view("V", scale=1, moves=&#91;(second, (1, 0, 0))&#93;)&#93; | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_invalid_exploded_views&#91;model = assembly.with_exploded_view("V", moves=&#91;(second, (0, 0, 0))&#93;)&#93; | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_invalid_exploded_views&#91;model = assembly.with_exploded_view("V", moves=&#91;(second, (1, 0, 0)), (second, (2, 0, 0))&#93;)&#93; | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_invalid_exploded_views&#91;model = assembly.show_exploded("missing")&#93; | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_invalid_exploded_views&#91;assembly.with_exploded_view("V"); model = first&#93; | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_named_assembly_child_path | passed | 0.002 |
| tests.integration.source.test_exploded_view_source.test_repeated_parent_child_is_not_an_independent_target | passed | 0.002 |
| tests.integration.source.test_fixed_rail_source.test_actual_fixed_rail_argument_binding | passed | 0.011 |
| tests.integration.source.test_fixed_sheet_stub.test_fixed_expression_source_to_stub | passed | 0.032 |
| tests.integration.source.test_forge_session_fixture.test_forge_session_closes_and_reopens_fresh | passed | 0.001 |
| tests.integration.source.test_forge_session_fixture.test_forge_session_preserves_trace_on_test_failure | passed | 0.001 |
| tests.integration.source.test_function_root.test_function_plate_matches_flat_model | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_source&#91;False&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_source&#91;True&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;value=60-value=181&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;z=(-1, 0, 0)-z=(0, 0, 0)&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;parent="hinge_axis"-parent="missing"&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;kind="revolute"-kind="rigid"&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;model = leaf_a + leaf_b-model = leaf_b&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;model = leaf_a + leaf_b-leaf_b.move(x=5)\nmodel = leaf_a + leaf_b&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_invalid_source&#91;HingeLeaf(name="LeafB").attach(-HingeLeaf(name="LeafB").move(x=2).attach(&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_explicit_frames&#91;False&#93; | passed | 0.004 |
| tests.integration.source.test_hinge_source.test_hinge_explicit_frames&#91;True&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;value=60-value=True&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;value=60-value=float('inf')&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;limits=(0, 180)-limits=(180, 0)&#93; | passed | 0.003 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;limits=(0, 180)-limits=(0, float('nan'))&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;z=(-1, 0, 0)-z=(2, 0, 0)&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;x=(0, 0, -1)-x=(1, 0, 0)&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;origin=(0, 33, 4)-origin=(0, True, 4)&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_source.test_hinge_rejects_bad_frame_or_angle&#91;name="Hinge"-name=" "&#93; | passed | 0.002 |
| tests.integration.source.test_hinge_stub.test_hinge_source_to_stub&#91;local-hinge&#93; | passed | 0.008 |
| tests.integration.source.test_hinge_stub.test_hinge_source_to_stub&#91;local-hinge_linked&#93; | passed | 0.006 |
| tests.integration.source.test_hinge_stub.test_hinge_source_to_stub&#91;imported-hinge&#93; | passed | 0.008 |
| tests.integration.source.test_hinge_stub.test_hinge_source_to_stub&#91;imported-hinge_linked&#93; | passed | 0.006 |
| tests.integration.source.test_hinge_stub.test_hinge_source_to_stub&#91;explicit-hinge&#93; | passed | 0.007 |
| tests.integration.source.test_hinge_stub.test_hinge_source_to_stub&#91;explicit-hinge_linked&#93; | passed | 0.006 |
| tests.integration.source.test_hole_translation.test_native_hole_plan&#91;None&#93; | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_native_hole_plan&#91;4&#93; | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_parameter_and_named_hole | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_hole_requires_placement_but_direction_can_be_unresolved | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_native_hole_options&#91;hole0-expected0&#93; | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_native_hole_options&#91;hole1-expected1&#93; | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_native_hole_options&#91;hole2-expected2&#93; | passed | 0.001 |
| tests.integration.source.test_hole_translation.test_face_hole_receiver_identity | passed | 0.001 |
| tests.integration.source.test_imported_constants.test_imported_component_fixed_constants&#91;True&#93; | passed | 0.003 |
| tests.integration.source.test_imported_constants.test_imported_component_fixed_constants&#91;False&#93; | passed | 0.002 |
| tests.integration.source.test_installed_cli.test_real_user_script | passed | 0.168 |
| tests.integration.source.test_installed_cli.test_frontend_import_is_independent | passed | 0.181 |
| tests.integration.source.test_installed_cli.test_unsupported_shell | passed | 0.343 |
| tests.integration.source.test_installed_cli.test_conflicting_anchor_is_compile_error | passed | 0.176 |
| tests.integration.source.test_installed_cli.test_cli_logging_on_load_failure | passed | 0.178 |
| tests.integration.source.test_installed_cli.test_connector_cli_uses_same_backend | passed | 0.290 |
| tests.integration.source.test_loader.test_load_user_dimensions | passed | 0.002 |
| tests.integration.source.test_loader.test_invalid_result&#91;other = 1-MODEL_MISSING&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_invalid_result&#91;model = 1-MODEL_INVALID_TYPE&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_invalid_result&#91;model = (-MODEL_SYNTAX_ERROR&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_invalid_result&#91;from cbpf import Shell-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_invalid_result&#91;from cbpf import Model-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_invalid_result&#91;raise NameError('custom')-MODEL_EXECUTION_ERROR&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_invalid_result&#91;import nonexistent_forge_test_dependency-MODEL_EXECUTION_ERROR&#93; | passed | 0.002 |
| tests.integration.source.test_loader.test_invalid_result&#91;from cbpf import Box\nmodel = Box(0, 1, 2)-INVALID_DIMENSION&#93; | passed | 0.002 |
| tests.integration.source.test_loader.test_missing_file | passed | 0.001 |
| tests.integration.source.test_loader.test_shape_substitution | passed | 0.002 |
| tests.integration.source.test_loader.test_loader_preserves_helpers_and_python_control_flow | passed | 0.002 |
| tests.integration.source.test_loader.test_loader_rejects_parameter_reassignment&#91;width_mm = 30&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_loader_rejects_parameter_reassignment&#91;width_mm += 2&#93; | passed | 0.002 |
| tests.integration.source.test_loader.test_loader_rejects_parameter_reassignment&#91;for width_mm in range(2):\n    pass&#93; | passed | 0.001 |
| tests.integration.source.test_loader.test_num_diagnostics_and_dependency | passed | 0.002 |
| tests.integration.source.test_loader.test_import_paths_nested_catalog | passed | 0.009 |
| tests.integration.source.test_loader.test_import_paths_isolate_same_module_name | passed | 0.007 |
| tests.integration.source.test_loader.test_import_paths_cleanup_on_model_failure | passed | 0.002 |
| tests.integration.source.test_loader.test_import_paths_validation_is_atomic | passed | 0.001 |
| tests.integration.source.test_loader.test_import_paths_refuse_core_module_shadowing | passed | 0.001 |
| tests.integration.source.test_logging.test_opt_in_and_collision | passed | 0.004 |
| tests.integration.source.test_logging.test_load_failure_keeps_diagnostic | passed | 0.002 |
| tests.integration.source.test_logging.test_native_protocol_evidence_from_scripted_connector&#91;False&#93; | passed | 0.005 |
| tests.integration.source.test_logging.test_native_protocol_evidence_from_scripted_connector&#91;True&#93; | passed | 0.005 |
| tests.integration.source.test_logging.test_repeated_sessions_and_invalid_level | passed | 0.003 |
| tests.integration.source.test_logging.test_malformed_response_and_cleanup_preserve_primary_error | passed | 0.006 |
| tests.integration.source.test_logging.test_failed_native_session_cannot_continue | passed | 0.006 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;absolute_box&#93; | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;cone&#93; | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;torus&#93; | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;parameter_box&#93; | passed | 0.004 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;sketch_plate&#93; | passed | 0.003 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;extrude_cut&#93; | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;parameter_plate&#93; | passed | 0.004 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;component_context&#93; | passed | 0.003 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;parameter_plate_function&#93; | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;component_parameter_model&#93; | passed | 0.003 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;component_constructor_model&#93; | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;shape_pattern_feature&#93; | passed | 0.004 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;fillet_vertical&#93; | passed | 0.003 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;chamfer_vertical&#93; | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_file_and_memory_sources_match&#91;chamfer_asymmetric&#93; | passed | 0.003 |
| tests.integration.source.test_memory_compiler.test_logical_source_name_and_encoding | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_parameter_diagnostic_preserves_source_name | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_warnings_use_injected_logger | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_errors_have_logical_location&#91;from cbpf import Box\nmodel = Box(\n-MODEL_SYNTAX_ERROR-2&#93; | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_errors_have_logical_location&#91;from cbpf import MissingSymbol\n-API_SYMBOL_UNAVAILABLE-1&#93; | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_errors_have_logical_location&#91;raise RuntimeError('failed')\n-MODEL_EXECUTION_ERROR-1&#93; | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_errors_have_logical_location&#91;from cbpf import Box\nmodel = Box(0, 2, 3)\n-INVALID_DIMENSION-2&#93; | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_memory_compile_needs_no_application_io | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_minimal_warning_sink | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_public_source_loader_text_and_bytes | passed | 0.001 |
| tests.integration.source.test_memory_compiler.test_source_string_is_never_a_path | passed | 0.002 |
| tests.integration.source.test_memory_compiler.test_public_source_api_without_standalone_imports | passed | 0.160 |
| tests.integration.source.test_model_set.test_model_set_keeps_original_input&#91;250&#93; | passed | 0.002 |
| tests.integration.source.test_model_set.test_model_set_keeps_original_input&#91;Parameter('length_mm', 250)&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_model_set_publishes_rhs_only_input | passed | 0.001 |
| tests.integration.source.test_model_set.test_model_set_inline_explicit_driver | passed | 0.001 |
| tests.integration.source.test_model_set.test_model_set_rejects_foreign_driver | passed | 0.002 |
| tests.integration.source.test_model_set.test_model_set_on_completed_component | passed | 0.001 |
| tests.integration.source.test_model_set.test_model_set_on_decorated_component_root | passed | 0.001 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set()-INVALID_PARAMETER_EDIT&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set(unknown_mm=50)-INVALID_PARAMETER_EDIT&#93; | passed | 0.002 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set(derived_mm=50)-INVALID_PARAMETER_EDIT&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set(length_mm=length_mm + 1)-INVALID_PARAMETER_EDIT&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set(length_mm=angle_deg)-PARAMETER_UNIT_MISMATCH&#93; | passed | 0.002 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set(length_mm=True)-INVALID_SCALAR&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_invalid_model_set&#91;model.set(length_mm=50)\nmodel = model - Box(2, 2, 2)-INVALID_PARAMETER_EDIT&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_invalid_suppression_switch&#91;other_mm-60&#93; | passed | 0.002 |
| tests.integration.source.test_model_set.test_invalid_suppression_switch&#91;length_mm-300&#93; | passed | 0.002 |
| tests.integration.source.test_model_set.test_invalid_suppression_switch&#91;length_mm-True&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_optional_cut_requires_exact_final_application&#91;model = body - cutter-Cylinder(d=5, h=20)&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_optional_cut_requires_exact_final_application&#91;model = body + cutter-cutter&#93; | passed | 0.001 |
| tests.integration.source.test_model_set.test_optional_cut_requires_exact_final_application&#91;model = body - cutter - Cylinder(d=3, h=20).move(x=10)-cutter&#93; | passed | 0.002 |
| tests.integration.source.test_parameter_publication.test_preprocessor_keeps_ordinary_python_scopes | passed | 0.001 |
| tests.integration.source.test_parameter_publication.test_preprocessor_evaluates_rhs_once | passed | 0.000 |
| tests.integration.source.test_parameter_publication.test_derived_and_private_values_keep_dependencies | passed | 0.002 |
| tests.integration.source.test_parameter_publication.test_explicit_dependent_and_alias_identity | passed | 0.001 |
| tests.integration.source.test_parameter_publication.test_dimensioned_constant_alias_is_not_an_input | passed | 0.001 |
| tests.integration.source.test_parameter_publication.test_authoring_guide_examples_are_executable | passed | 0.023 |
| tests.integration.source.test_parameter_translation.test_function_roles_and_native_expressions | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_length_unit_intent&#91;cm-6-60&#93; | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_length_unit_intent&#91;m-0.06-60&#93; | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_length_unit_intent&#91;in-2-50.8&#93; | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_length_unit_intent&#91;ft-1-304.8&#93; | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_derived_display_unit_does_not_rescale_canonical_expression | passed | 0.000 |
| tests.integration.source.test_parameter_translation.test_reachable_parameters_and_native_expressions | passed | 0.002 |
| tests.integration.source.test_parameter_translation.test_symbolic_move_preserves_zero_default_and_native_history | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_symbolic_rotation_uses_degree_role_and_authored_pivot | passed | 0.001 |
| tests.integration.source.test_parameter_translation.test_symbolic_absolute_position | passed | 0.001 |
| tests.integration.source.test_persistent_native_fixture.test_persistent_native_roles_and_failure_cleanup | passed | 0.004 |
| tests.integration.source.test_presentation_translation.test_presentation_is_immutable_and_order_independent | passed | 0.001 |
| tests.integration.source.test_presentation_translation.test_presentation_before_boolean_rejected | passed | 0.001 |
| tests.integration.source.test_presentation_translation.test_copy_source_is_annotated_before_copy | passed | 0.001 |
| tests.integration.source.test_presentation_translation.test_plan_explicit_copy_annotations_and_default_precedence | passed | 0.001 |
| tests.integration.source.test_presentation_translation.test_multi_body_pattern_defaults_fail_before_execution | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_native_command_contract&#91;profile0-sketch.rectangle.rounded-params0&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_native_command_contract&#91;profile1-sketch.ellipse-params1&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_native_command_contract&#91;profile2-sketch.polygon.circumscribed-params2&#93; | passed | 0.000 |
| tests.integration.source.test_primitive_translation.test_native_command_contract&#91;profile3-sketch.polygon.circumscribed-params3&#93; | passed | 0.000 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-center&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_bottom_left&#93; | passed | 0.002 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-front_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;0-back_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-center&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-front_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_bottom_left&#93; | passed | 0.002 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;10-back_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-center&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-right&#93; | passed | 0.002 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-front_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;40-back_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-center&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-front_top_right&#93; | passed | 0.002 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_bottom&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_bottom_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_bottom_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_top&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_top_left&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_oriented_cone_bounds&#91;60-back_top_right&#93; | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_torus_bottom_symbolic_native_center | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_frustum_axis_x_center | passed | 0.001 |
| tests.integration.source.test_primitive_translation.test_native_fillet_plan_and_names | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_defaults_overrides_and_helpers | passed | 0.002 |
| tests.integration.source.test_root_parameter_binding.test_existing_parameter_identity | passed | 0.002 |
| tests.integration.source.test_root_parameter_binding.test_ordinary_bare_call_and_private_arguments | passed | 0.002 |
| tests.integration.source.test_root_parameter_binding.test_arguments_and_root_called_once | passed | 0.002 |
| tests.integration.source.test_root_parameter_binding.test_root_diagnostics | passed | 0.002 |
| tests.integration.source.test_root_parameter_binding.test_invalid_root&#91;def plate(*args):\n    return Box(1, 2, 3)\nmodel = plate(1)\n-ROOT_VARIADIC_ARGUMENTS&#93; | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_invalid_root&#91;def plate(width_mm):\n    return Box(width_mm, 2, 3)\nmodel = plate()\n-ROOT_ARGUMENTS_INVALID&#93; | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_invalid_root&#91;width_mm = 10\ndef plate(width_mm=20):\n    return Box(width_mm, 2, 3)\nmodel = plate()\n-PARAMETER_NAME_CONFLICT&#93; | passed | 0.002 |
| tests.integration.source.test_root_parameter_binding.test_invalid_root&#91;def plate(width_mm=20):\n    return Box(width_mm, 2, 3)\nmodel = plate()\nmodel = Box(1, 2, 3)\n-AMBIGUOUS_MODEL_ROOT&#93; | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_invalid_root&#91;def plate(width_mm=20):\n    return Box(width_mm, 2, 3)\nplate = lambda: Box(1, 2, 3)\nmodel = plate()\n-AMBIGUOUS_MODEL_ROOT&#93; | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_decorated_functions_are_not_rewritten | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_imported_public_function_is_not_a_parameterized_root | passed | 0.001 |
| tests.integration.source.test_root_parameter_binding.test_imported_user_function_retains_parameter_binding | passed | 0.002 |
| tests.integration.source.test_shared_backend_references.test_planar_policy_has_no_native_handle_assumptions | passed | 0.000 |
| tests.integration.source.test_shared_backend_references.test_shared_policy_fails_closed&#91;normals0-FACE_NOT_FOUND&#93; | passed | 0.000 |
| tests.integration.source.test_shared_backend_references.test_shared_policy_fails_closed&#91;normals1-AMBIGUOUS_FACE&#93; | passed | 0.000 |
| tests.integration.source.test_shared_backend_references.test_shared_policy_fails_closed&#91;normals2-BACKEND_INVALID_RESPONSE&#93; | passed | 0.000 |
| tests.integration.source.test_shared_backend_references.test_signed_extrusion_cap_selection_uses_observed_normal&#91;Faces.TOP--5&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_signed_extrusion_cap_selection_uses_observed_normal&#91;Faces.TOP-5&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_signed_extrusion_cap_selection_uses_observed_normal&#91;Faces.BOTTOM--5&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_signed_extrusion_cap_selection_uses_observed_normal&#91;Faces.BOTTOM-5&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_extrusion_cap_fails_closed&#91;False-Faces.TOP&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_extrusion_cap_fails_closed&#91;False-Faces.BOTTOM&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_extrusion_cap_fails_closed&#91;True-Faces.TOP&#93; | passed | 0.001 |
| tests.integration.source.test_shared_backend_references.test_extrusion_cap_fails_closed&#91;True-Faces.BOTTOM&#93; | passed | 0.000 |
| tests.integration.source.test_shared_backend_references.test_non_xy_local_extrusion_remains_unqualified | passed | 0.001 |
| tests.integration.source.test_sheet_bracket_selection_source.test_actual_bracket_selection_intent&#91;fixed&#93; | passed | 0.004 |
| tests.integration.source.test_sheet_bracket_selection_source.test_actual_bracket_selection_intent&#91;semantic&#93; | passed | 0.005 |
| tests.integration.source.test_sheet_bracket_selection_source.test_actual_bracket_executes_scripted_native&#91;fixed&#93; | passed | 0.007 |
| tests.integration.source.test_sheet_bracket_selection_source.test_actual_bracket_executes_scripted_native&#91;cardinal&#93; | passed | 0.009 |
| tests.integration.source.test_sheet_bracket_selection_source.test_actual_bracket_executes_scripted_native&#91;named&#93; | passed | 0.008 |
| tests.integration.source.test_slot_translation.test_symbolic_radius_and_sweep | passed | 0.001 |
| tests.integration.source.test_slot_translation.test_symbolic_through_point_is_not_silently_baked | passed | 0.000 |
| tests.integration.source.test_slot_translation.test_slot_measurement_roles&#91;SlotCenterToCenter2D-20&#93; | passed | 0.000 |
| tests.integration.source.test_slot_translation.test_slot_measurement_roles&#91;SlotOverall2D-20&#93; | passed | 0.000 |
| tests.integration.source.test_slot_translation.test_slot_measurement_roles&#91;SlotCenterPoint2D-40&#93; | passed | 0.000 |
| tests.integration.source.test_slot_translation.test_symbolic_straight_slot_keeps_endpoint_and_width_dependencies | passed | 0.001 |
| tests.integration.source.test_slot_translation.test_symbolic_diagonal_slot_fails_as_backend_limit | passed | 0.000 |
| tests.integration.source.test_slot_translation.test_fixed_diagonal_symbolic_translation_preserves_native_dimensions&#91;30&#93; | passed | 0.001 |
| tests.integration.source.test_slot_translation.test_fixed_diagonal_symbolic_translation_preserves_native_dimensions&#91;45&#93; | passed | 0.001 |
| tests.integration.source.test_slot_translation.test_fixed_diagonal_symbolic_translation_preserves_native_dimensions&#91;135&#93; | passed | 0.001 |
| tests.integration.source.test_source_only.test_rect_tube_constructs_ir | passed | 0.001 |
| tests.integration.source.test_source_only.test_cli_import_path_patterns | passed | 0.199 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_positive-Profile1-XY-40-positive-None-selection0&#93; | passed | 0.003 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_negative-Profile1-XY-40-negative-None-selection1&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_symmetric-Profile1-XY-40-symmetric-None-selection2&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_interval-Profile1-XY-30-positive-10-selection3&#93; | passed | 0.002 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_xz-Side-XZ-40-negative-None-selection4&#93; | passed | 0.003 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_tube-Tube-XY-40-positive-None-selection5&#93; | passed | 0.003 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_cut-Profile1-XY-40-positive-None-selection6&#93; | passed | 0.003 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_union-Profile1-XY-40-positive-None-selection7&#93; | passed | 0.003 |
| tests.integration.test_example.test_extrusion_connector&#91;extrude_intersection-Profile1-XY-40-positive-None-selection8&#93; | passed | 0.003 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;2-payload0-Invalid sketch identity&#93; | passed | 0.002 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;3-payload1-curve identities&#93; | passed | 0.002 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;4-payload2-finished sketch&#93; | passed | 0.002 |
| tests.integration.test_example.test_missing_or_ambiguous_native_identity&#91;5-payload3-feature identity&#93; | passed | 0.002 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;20&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;25&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;30&#93; | passed | 0.001 |
| tests.integration.test_example.test_unqualified_planar_regions_fail_before_native_commands&#91;50&#93; | passed | 0.001 |
| tests.integration.test_example.test_independent_roots_connector | passed | 0.002 |
| tests.integration.test_example.test_component_example&#91;component_context&#93; | passed | 0.004 |
| tests.integration.test_example.test_component_example&#91;component_decorator&#93; | passed | 0.004 |
| tests.integration.test_example.test_invalid_component_identity&#91;component-None&#93; | passed | 0.003 |
| tests.integration.test_example.test_invalid_component_identity&#91;occurrence-True&#93; | passed | 0.003 |
| tests.integration.test_example.test_invalid_component_identity&#91;parent-2&#93; | passed | 0.002 |
| tests.integration.test_example.test_invalid_component_identity&#91;grounded-yes&#93; | passed | 0.003 |
| tests.integration.test_example.test_linked_copy | passed | 0.003 |
| tests.integration.test_example.test_bad_copy_identity&#91;payload0&#93; | passed | 0.002 |
| tests.integration.test_example.test_bad_copy_identity&#91;payload1&#93; | passed | 0.002 |
| tests.integration.test_example.test_copy_reply_cannot_hide_observed_body_reparenting | passed | 0.003 |
| tests.integration.test_example.test_occurrence_placement_connector | passed | 0.006 |
| tests.integration.test_example.test_invalid_placement_response&#91;pending-True&#93; | passed | 0.004 |
| tests.integration.test_example.test_invalid_placement_response&#91;reverted-True&#93; | passed | 0.004 |
| tests.integration.test_example.test_invalid_placement_response&#91;occurrence-99&#93; | passed | 0.004 |
| tests.integration.test_example.test_invalid_placement_response&#91;transform-value3&#93; | passed | 0.004 |
| tests.integration.test_example.test_nested_component_connector | passed | 0.007 |
| tests.integration.test_example.test_wrong_nested_owner&#91;4-parent-0&#93; | passed | 0.004 |
| tests.integration.test_example.test_wrong_nested_owner&#91;6-active-0&#93; | passed | 0.005 |
| tests.integration.test_face_extrusion.test_face_cut_observed_identity&#91;exact&#93; | passed | 0.004 |
| tests.integration.test_face_extrusion.test_face_cut_observed_identity&#91;legacy&#93; | passed | 0.003 |
| tests.integration.test_face_extrusion.test_face_cut_observed_identity&#91;reversed&#93; | passed | 0.003 |

### static cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.static.test_architecture.test_layer_dependencies | passed | 0.392 |
| tests.static.test_architecture.test_body_facade_has_no_runtime_primitive_imports | passed | 0.010 |
| tests.static.test_architecture.test_public_definitions_precede_private_helpers | passed | 0.229 |
| tests.static.test_architecture.test_solidcraft_executors_have_one_way_dependencies | passed | 0.028 |
| tests.static.test_architecture.test_engine_has_no_concrete_geometry_dependency | passed | 0.014 |
| tests.static.test_architecture.test_package_dependency_boundaries | passed | 0.411 |
| tests.static.test_architecture.test_boundary_policy_examples | passed | 0.000 |

### tooling cases

| Test | Status | Seconds |
| --- | --- | ---: |
| modules.common.tests.test_common_layout.test_active_and_legacy_layout | passed | 0.003 |
| modules.common.tests.test_common_layout.test_documentation_authority_is_exclusive | passed | 0.001 |
| modules.common.tests.test_common_layout.test_package_namespace_is_revision_bound | passed | 0.001 |
| modules.common.tests.test_common_layout.test_active_ci_is_sufficient | passed | 0.003 |
| modules.common.tests.test_common_layout.test_removing_legacy_marker_does_not_offer_new_step | passed | 0.044 |
| modules.common.tests.test_source_setup.test_source_setup_uses_only_declared_external_dependencies | passed | 0.003 |
| modules.common.tests.test_source_setup.test_source_setup_rejects_invalid_local_closure&#91;forge-dev-common==0.1.0-False-Missing local dependency&#93; | passed | 0.001 |
| modules.common.tests.test_source_setup.test_source_setup_rejects_invalid_local_closure&#91;forge-dev-common==0.2.0-True-Incompatible local requirement&#93; | passed | 0.001 |
| modules.common.tests.test_source_setup.test_source_setup_rejects_invalid_local_closure&#91;forge-dev-common-True-Incompatible local requirement&#93; | passed | 0.001 |
| modules.common.tests.test_source_setup.test_test_extras_are_explicit_and_use_declared_pins | passed | 0.002 |
| modules.verification.tests.test_agent_bundle.test_real_bundle_from_current_source | passed | 7.251 |
| modules.verification.tests.test_agent_bundle.test_dirty_checkout_is_rejected_before_loading | passed | 0.001 |
| modules.verification.tests.test_agent_bundle.test_dangling_navigation_rejected | passed | 0.000 |
| modules.verification.tests.test_agent_bundle.test_authored_guide_links_are_pinned_and_missing_links_fail | passed | 0.001 |
| modules.verification.tests.test_developer_context.test_current_checkout_pilot&#91;primitives3d.box-primitives3d/box-counts0-src/cbpf/frontend/primitives3d/box.py&#93; | passed | 4.431 |
| modules.verification.tests.test_developer_context.test_current_checkout_pilot&#91;features.shell-features/shell-counts1-src/cbpf/frontend/bodies/shape.py&#93; | passed | 0.084 |
| modules.verification.tests.test_developer_context.test_current_checkout_pilot&#91;components.at-occurrence-transformations/occurrence-placement-counts2-src/cbpf/frontend/components/component.py&#93; | passed | 0.117 |
| modules.verification.tests.test_developer_context.test_reverse_test_and_contract_navigation | passed | 0.022 |
| modules.verification.tests.test_developer_context.test_unmapped_operation_and_unknown_target_are_not_no_impact | passed | 2.245 |
| modules.verification.tests.test_developer_context.test_direct_scope_keeps_explicit_change_and_debug_relationships | passed | 0.056 |
| modules.verification.tests.test_developer_context.test_source_and_parameterized_case_queries | passed | 0.081 |
| modules.verification.tests.test_developer_context.test_unmarked_native_diagnostic_has_source_without_invented_contract | passed | 0.736 |
| modules.verification.tests.test_developer_context.test_markdown_links_use_exact_clean_revision | passed | 0.000 |
| modules.verification.tests.test_developer_context.test_shared_verification_does_not_expand_transitively | passed | 0.000 |
| modules.verification.tests.test_developer_context.test_only_exact_clean_evidence_is_joined | passed | 0.018 |
| modules.verification.tests.test_junit_outcomes.test_failed_call_and_teardown_preserve_both_causes | passed | 0.285 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records0&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records1&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records2&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records3&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records4&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records5&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_other_duplicate_junit_records_are_rejected&#91;records6&#93; | passed | 0.001 |
| modules.verification.tests.test_junit_outcomes.test_duplicate_across_suites_is_rejected | passed | 0.001 |
| modules.verification.tests.test_publish_agent.test_replaces_only_agent_subtree | passed | 0.233 |
| modules.verification.tests.test_publish_agent.test_rejects_moved_source | passed | 0.115 |
| modules.verification.tests.test_publish_agent.test_rejects_dirty_source | passed | 0.093 |
| modules.verification.tests.test_publish_agent.test_rejects_target_race | passed | 0.145 |
| modules.verification.tests.test_publish_agent.test_unavailable_baseline_has_no_direct_locator | passed | 0.182 |
| modules.verification.tests.test_published_evidence.test_historical_baseline_is_separate_and_retained_paths_only | passed | 0.002 |
| modules.verification.tests.test_published_evidence.test_incompatible_evidence_is_unavailable&#91;step0103/manifest.json-exploratory-True&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_incompatible_evidence_is_unavailable&#91;step0103/manifest.json-gates-value1&#93; | passed | 0.000 |
| modules.verification.tests.test_published_evidence.test_incompatible_evidence_is_unavailable&#91;step0103/manifest.json-result-failed&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_incompatible_evidence_is_unavailable&#91;step0103/tests/verification.json-source_sha-bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_incompatible_evidence_is_unavailable&#91;step0103/tests/verification.json-source_clean-False&#93; | passed | 0.000 |
| modules.verification.tests.test_published_evidence.test_incompatible_evidence_is_unavailable&#91;step0103/tests/verification.json-native_scope-extended&#93; | passed | 0.000 |
| modules.verification.tests.test_published_evidence.test_native_runtime_links_only_matching_retained_record&#91;observed0-retained0-True-True&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_native_runtime_links_only_matching_retained_record&#91;observed1-retained1-False-False&#93; | passed | 0.002 |
| modules.verification.tests.test_published_evidence.test_native_runtime_links_only_matching_retained_record&#91;observed2-retained2-True-False&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_native_runtime_links_only_matching_retained_record&#91;observed3-None-True-False&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_native_runtime_links_only_matching_retained_record&#91;observed4-retained4-True-False&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_native_runtime_links_only_matching_retained_record&#91;None-retained5-True-False&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_unreadable_runtime_does_not_invalidate_baseline | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_current_evidence_has_exact_current_paths | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_adopted_current_evidence_keeps_execution_source_distinct | passed | 0.002 |
| modules.verification.tests.test_published_evidence.test_adopted_baseline_refuses_invalid_identity&#91;missing&#93; | passed | 0.000 |
| modules.verification.tests.test_published_evidence.test_adopted_baseline_refuses_invalid_identity&#91;target&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_adopted_baseline_refuses_invalid_identity&#91;manifest&#93; | passed | 0.001 |
| modules.verification.tests.test_published_evidence.test_adopted_baseline_refuses_invalid_identity&#91;report&#93; | passed | 0.000 |
| modules.verification.tests.test_published_evidence.test_adopted_baseline_refuses_invalid_identity&#91;proof&#93; | passed | 0.000 |
| modules.verification.tests.test_published_evidence.test_adopted_baseline_refuses_invalid_identity&#91;historical&#93; | passed | 0.000 |
| modules.verification.tests.test_test_catalog.test_catalog_preserves_unmarked_and_missing_description | passed | 0.002 |
| modules.verification.tests.test_test_catalog.test_given_first_is_not_a_purpose | passed | 0.001 |
| modules.verification.tests.test_test_collection.test_inventory_records_exact_nodes_and_fixture_closure | passed | 0.237 |
| modules.verification.tests.test_test_collection.test_selection_is_not_reported_as_full_collection | passed | 0.232 |
| modules.verification.tests.test_test_collection.test_inventory_cannot_execute_tests | passed | 0.216 |
| modules.verification.tests.test_test_collection.test_existing_report_is_not_overwritten | passed | 0.217 |
| modules.verification.tests.test_test_collection.test_collection_error_does_not_publish_inventory | passed | 0.313 |
| modules.verification.tests.test_test_collection.test_inventory_records_source_and_dirty_state | passed | 0.500 |
| modules.verification.tests.test_verification_artifacts.test_only_changed_trace_content_is_captured | passed | 0.002 |
| modules.verification.tests.test_verification_artifacts.test_relocated_worker_artifact_and_replaced_bytes | passed | 0.002 |
| modules.verification.tests.test_verification_artifacts.test_pytest_capture_joins_marked_and_unmarked_cases | passed | 0.261 |
| modules.verification.tests.test_verification_delta.test_compare_reports_specific_debt_links_and_clause_changes | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_mapped_verification_has_passing_evidence_from_any_link | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_changed_remaining_debt_reports_direct_and_linked_changes | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_rename_keeps_semantic_test_identity | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_observed_case_loss_is_visible_without_losing_test_link | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_observed_case_move_and_changed_outcome_are_distinct | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_owner_only_change_distinct_from_criteria_change | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_baseline_requires_pinned_clean_full_permanent_evidence&#91;wrong-pin&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_baseline_requires_pinned_clean_full_permanent_evidence&#91;focused&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_baseline_requires_pinned_clean_full_permanent_evidence&#91;nonpermanent&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_baseline_requires_pinned_clean_full_permanent_evidence&#91;dirty&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_missing_or_invalid_candidate_is_not_zero_debt&#91;missing&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_missing_or_invalid_candidate_is_not_zero_debt&#91;stale&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_missing_or_invalid_candidate_is_not_zero_debt&#91;dangling&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_missing_or_invalid_candidate_is_not_zero_debt&#91;duplicate&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_delta.test_adopted_baseline_uses_accepted_pin_and_preserves_execution | passed | 0.003 |
| modules.verification.tests.test_verification_delta.test_adopted_baseline_rejects_incompatible_proof&#91;missing&#93; | passed | 0.003 |
| modules.verification.tests.test_verification_delta.test_adopted_baseline_rejects_incompatible_proof&#91;digest&#93; | passed | 0.003 |
| modules.verification.tests.test_verification_delta.test_adopted_baseline_rejects_incompatible_proof&#91;binding&#93; | passed | 0.003 |
| modules.verification.tests.test_verification_delta.test_adopted_baseline_rejects_incompatible_proof&#91;dirty&#93; | passed | 0.003 |
| modules.verification.tests.test_verification_impact.test_direct_api_source_and_family_associations_are_distinct | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_functional_requirement_and_backend_links_are_explicit | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_dhf_requirement_source_is_not_the_legacy_path | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_test_source_only_returns_its_exact_declaration | passed | 0.001 |
| modules.verification.tests.test_verification_impact.test_missing_and_stale_evidence_are_not_inferred | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_query_requires_exact_repository_paths&#91;../box.py&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_query_requires_exact_repository_paths&#91;/box.py&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_query_requires_exact_repository_paths&#91;src//box.py&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_query_requires_exact_repository_paths&#91;src\\box.py&#93; | passed | 0.002 |
| modules.verification.tests.test_verification_impact.test_geometry_implementation_and_unknown_backend_are_not_confused | passed | 0.002 |
| modules.documentation.tests.test_contract_examples.test_examples_execute_one_job_and_preserve_contract_order | passed | 0.003 |
| modules.documentation.tests.test_contract_examples.test_identical_source_with_conflicting_expectation_fails | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_build_job_rejects_invalid_inventory&#91;results0&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_build_job_rejects_invalid_inventory&#91;results1&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_build_job_rejects_invalid_inventory&#91;results2&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_build_job_rejects_invalid_inventory&#91;results3&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_build_job_propagates_worker_failure | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_worker_uses_fresh_forge_and_model_directory&#91;forge-False&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_worker_uses_fresh_forge_and_model_directory&#91;forge-True&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_worker_uses_fresh_forge_and_model_directory&#91;cbpf-False&#93; | passed | 0.001 |
| modules.documentation.tests.test_contract_examples.test_worker_closes_forge_on_failed_model | passed | 0.001 |
| modules.documentation.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-passed-observed&#93; | passed | 0.004 |
| modules.documentation.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-2-passed-not verified&#93; | passed | 0.004 |
| modules.documentation.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-failed-not verified&#93; | passed | 0.004 |
| modules.documentation.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;None-None-passed-not verified&#93; | passed | 0.004 |
| modules.documentation.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-True-simulated&#93; | passed | 0.004 |
| modules.documentation.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;other-True-not verified&#93; | passed | 0.004 |
| modules.documentation.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-False-not verified&#93; | passed | 0.004 |
| modules.build.tests.test_checks.test_check_failure_strategy&#91;fail-fast&#93; | passed | 0.014 |
| modules.build.tests.test_checks.test_check_failure_strategy&#91;continue-on-error&#93; | passed | 0.026 |
| modules.build.tests.test_checks.test_step_failure_strategy&#91;fail-fast&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_step_failure_strategy&#91;continue-on-error&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_integration_discovers_modules_and_excludes_separate_docs_gate | passed | 0.001 |
| modules.build.tests.test_checks.test_independent_read_only_check_can_overlap | passed | 0.001 |
| modules.build.tests.test_checks.test_background_failure_controls_future_dispatch&#91;fail-fast&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_background_failure_controls_future_dispatch&#91;continue-on-error&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_background_slot_does_not_queue_after_failure&#91;fail-fast&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_background_slot_does_not_queue_after_failure&#91;continue-on-error&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_foreground_failure_retains_in_flight_background_result | passed | 0.001 |
| modules.build.tests.test_checks.test_pre_stopped_graph_dispatches_nothing | passed | 0.001 |
| modules.build.tests.test_checks.test_invalid_graph_does_not_launch_background_check | passed | 0.001 |
| modules.build.tests.test_checks.test_check_output_is_visible_before_process_exits | passed | 0.038 |
| modules.build.tests.test_checks.test_docs_only_is_source_only_and_never_initializes_runtime | passed | 0.001 |
| modules.build.tests.test_checks.test_docs_preflight_blocks_native_and_preserves_full_evidence_gate | passed | 0.002 |
| modules.build.tests.test_checks.test_static_inventory_validates_only_selected_api_owner | passed | 0.002 |
| modules.build.tests.test_checks.test_no_contract_does_not_validate_unselected_owners | passed | 0.001 |
| modules.build.tests.test_checks.test_clean_setup_order_preserves_independent_install_and_runtime_gate&#91;fail-fast&#93; | passed | 0.002 |
| modules.build.tests.test_checks.test_clean_setup_order_preserves_independent_install_and_runtime_gate&#91;continue-on-error&#93; | passed | 0.002 |
| modules.build.tests.test_checks.test_clean_preparation_overlaps_only_independent_work&#91;fail-fast&#93; | passed | 0.002 |
| modules.build.tests.test_checks.test_clean_preparation_overlaps_only_independent_work&#91;continue-on-error&#93; | passed | 0.002 |
| modules.build.tests.test_checks.test_clean_install_failure_blocks_integration_and_native | passed | 0.002 |
| modules.build.tests.test_checks.test_qualification_summary_retains_original_check_timings&#91;False&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_qualification_summary_retains_original_check_timings&#91;True&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_qualification_excludes_publication_packages&#91;False&#93; | passed | 0.001 |
| modules.build.tests.test_checks.test_qualification_excludes_publication_packages&#91;True&#93; | passed | 0.002 |
| modules.build.tests.test_checks.test_source_tooling_preserves_product_installations | passed | 0.003 |
| modules.build.tests.test_checks.test_modern_tooling_overlap_preserves_native_failure_barrier&#91;fail-fast&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_modern_tooling_overlap_preserves_native_failure_barrier&#91;continue-on-error&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_configured_priority_changes_dispatch&#91;layers0-lint-unit&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_configured_priority_changes_dispatch&#91;layers1-unit-lint&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_configured_priority_changes_dispatch&#91;layers2-api_contract-unit&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_failed_source_contract_never_launches_native&#91;fail-fast&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_failed_source_contract_never_launches_native&#91;continue-on-error&#93; | passed | 0.003 |
| modules.build.tests.test_checks.test_invalid_active_root_order_is_rejected_before_execution | passed | 0.002 |
| modules.build.tests.test_composition.test_result_is_derived_from_current_junit&#91;-verified-True&#93; | passed | 0.005 |
| modules.build.tests.test_composition.test_result_is_derived_from_current_junit&#91;&lt;failure/&gt;-incomplete_or_failed-False&#93; | passed | 0.005 |
| modules.build.tests.test_composition.test_result_is_derived_from_current_junit&#91;&lt;error/&gt;-incomplete_or_failed-False&#93; | passed | 0.004 |
| modules.build.tests.test_composition.test_result_is_derived_from_current_junit&#91;&lt;skipped/&gt;-incomplete_or_failed-False&#93; | passed | 0.004 |
| modules.build.tests.test_composition.test_focused_missing_nodes_not_qualified | passed | 0.007 |
| modules.build.tests.test_composition.test_duplicate_and_runtime_mismatch_fail | passed | 0.007 |
| modules.build.tests.test_composition.test_rejection_distinct_from_positive_geometry | passed | 0.004 |
| modules.build.tests.test_composition.test_invalid_manifest_fails&#91;unknown-operation&#93; | passed | 0.004 |
| modules.build.tests.test_composition.test_invalid_manifest_fails&#91;missing-test&#93; | passed | 0.004 |
| modules.build.tests.test_composition.test_invalid_manifest_fails&#91;duplicate-id&#93; | passed | 0.005 |
| modules.build.tests.test_composition.test_focused_partial_proof_is_not_run | passed | 0.007 |
| modules.build.tests.test_composition.test_scoped_composition_defers_only_outside_scope | passed | 0.024 |
| modules.build.tests.test_developer_smoke.test_command_uses_authored_section | passed | 0.001 |
| modules.build.tests.test_developer_smoke.test_regression_requires_exact_boundary | passed | 0.000 |
| modules.build.tests.test_developer_smoke.test_disposable_route_does_not_inherit_launcher_import_paths | passed | 0.001 |
| modules.build.tests.test_developer_smoke.test_expected_regression_cases_cover_literal_and_symbolic_zero | passed | 0.000 |
| modules.build.tests.test_developer_trace.test_index_observed_exchanges_without_copying_image | passed | 0.002 |
| modules.build.tests.test_developer_trace.test_tool_error_and_out_of_order_reply | passed | 0.000 |
| modules.build.tests.test_extended_workflow.test_invalid_immutable_inputs&#91;GITHUB_REF_NAME-issue/773&#93; | passed | 0.000 |
| modules.build.tests.test_extended_workflow.test_invalid_immutable_inputs&#91;SOURCE_SHA-dev&#93; | passed | 0.000 |
| modules.build.tests.test_extended_workflow.test_invalid_immutable_inputs&#91;EVIDENCE_SHA-bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb&#93; | passed | 0.000 |
| modules.build.tests.test_extended_workflow.test_invalid_immutable_inputs&#91;STEP-../step0133&#93; | passed | 0.000 |
| modules.build.tests.test_extended_workflow.test_exact_primary_and_pinned_checkouts&#91;False&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_exact_primary_and_pinned_checkouts&#91;True&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_wrong_checkout_is_rejected&#91;aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_wrong_checkout_is_rejected&#91;bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_stale_current_falls_back_to_exact_snapshot | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;source_sha-cccccccccccccccccccccccccccccccccccccccc&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;branch-main&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;step-step0132&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;exploratory-True&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;result-failed&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;native_scope-extended&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_incompatible_primary_is_rejected&#91;gates-value6&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_actual_adoption_reader_validates_original_identity | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_missing_primary_runtime_field_is_rejected | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_runtime_match_requires_every_identity_field&#91;image&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_runtime_match_requires_every_identity_field&#91;image_id&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_runtime_match_requires_every_identity_field&#91;repo_digests&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_runtime_match_requires_every_identity_field&#91;cli_version&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_setup_uses_only_the_accepted_checkout&#91;source&#93; | passed | 0.002 |
| modules.build.tests.test_extended_workflow.test_setup_uses_only_the_accepted_checkout&#91;installed&#93; | passed | 0.001 |
| modules.build.tests.test_extended_workflow.test_setup_uses_only_the_accepted_checkout&#91;legacy&#93; | passed | 0.001 |
| modules.build.tests.test_migration_audit.test_relocation_preserves_inventory | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_reports_lost_node_and_changed_outcome | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_stale_composition_reference_is_not_normalized_in_candidate | passed | 0.005 |
| modules.build.tests.test_migration_audit.test_reject_invalid_move&#91;moves0&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_invalid_move&#91;moves1&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_invalid_move&#91;moves2&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_invalid_move&#91;moves3&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_invalid_move&#91;moves4&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_stale_or_partial_evidence&#91;manifest.json-source_sha-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_stale_or_partial_evidence&#91;tests/verification.json-source_clean-False&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_stale_or_partial_evidence&#91;manifest.json-exploratory-True&#93; | passed | 0.004 |
| modules.build.tests.test_migration_audit.test_reject_stale_or_partial_evidence&#91;composition.json-source_sha-aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa&#93; | passed | 0.005 |
| modules.build.tests.test_migration_audit.test_reject_missing_suite | passed | 0.005 |
| modules.build.tests.test_migration_audit.test_reject_duplicate_case | passed | 0.005 |
| modules.build.tests.test_migration_audit.test_validate_complete_receipt | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;summary.json-scope-selected&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;summary.json-mode-focused&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;manifest.json-branch-wrong&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;manifest.json-source_feedback-True&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;manifest.json-aggregate_tooling-False&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;manifest.json-exploratory-True&#93; | passed | 0.007 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;manifest.json-checks-value6&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;tests/model-selection.json-requested-value7&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;tests/model-selection.json-native_scope-extended&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;runtime-batch.json-cleanup_errors-value9&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;runtime-batch.json-observed_cli_launches-2&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_non_equivalent_evidence&#91;composition.json-require_all-False&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_invalid_file_or_node_inventory&#91;missing&#93; | passed | 0.007 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_invalid_file_or_node_inventory&#91;extra&#93; | passed | 0.007 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_invalid_file_or_node_inventory&#91;duplicate&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_invalid_file_or_node_inventory&#91;nonpassing&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_invalid_file_or_node_inventory&#91;lost&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_rejects_invalid_file_or_node_inventory&#91;source-lost&#93; | passed | 0.008 |
| modules.build.tests.test_migration_audit.test_receipt_cannot_replace_a_changed_check_plan | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_ready_reuses_original_bytes_without_running_tests | passed | 0.021 |
| modules.build.tests.test_migration_audit.test_ready_rejects_non_equivalent_candidate&#91;digest&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_ready_rejects_non_equivalent_candidate&#91;base&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_ready_rejects_non_equivalent_candidate&#91;runner&#93; | passed | 0.013 |
| modules.build.tests.test_migration_audit.test_ready_rejects_non_equivalent_candidate&#91;environment&#93; | passed | 0.016 |
| modules.build.tests.test_migration_audit.test_ready_rejects_non_equivalent_candidate&#91;runtime&#93; | passed | 0.016 |
| modules.build.tests.test_migration_audit.test_ready_rejects_non_equivalent_candidate&#91;focused&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_declined_reuse_falls_back_to_normal_runner | passed | 0.013 |
| modules.build.tests.test_migration_audit.test_adoption_validates_original_bytes_without_relabeling | passed | 0.016 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;digest&#93; | passed | 0.009 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;wrong_source&#93; | passed | 0.009 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;wrong_target&#93; | passed | 0.009 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;tree&#93; | passed | 0.014 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;environment&#93; | passed | 0.014 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;strategy&#93; | passed | 0.011 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;runtime&#93; | passed | 0.015 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;check_plan&#93; | passed | 0.017 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;partial&#93; | passed | 0.012 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;mixed_source&#93; | passed | 0.015 |
| modules.build.tests.test_migration_audit.test_adoption_declines_invalid_proof&#91;rerun&#93; | passed | 0.009 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_runs_only_setup_and_retains_original_bytes | passed | 0.021 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;kernel&#93; | passed | 0.011 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;runtime&#93; | passed | 0.016 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;milestone&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;tamper&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;rerun&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;push&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;main&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;explicit&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;partial&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_permanent_reuse_falls_back_to_real_qualification&#91;dirty&#93; | passed | 0.010 |
| modules.build.tests.test_migration_audit.test_receipt_requires_exact_ordered_plan_and_source_report&#91;order&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_requires_exact_ordered_plan_and_source_report&#91;dependency&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_requires_exact_ordered_plan_and_source_report&#91;overlap&#93; | passed | 0.006 |
| modules.build.tests.test_migration_audit.test_receipt_requires_exact_ordered_plan_and_source_report&#91;report&#93; | passed | 0.008 |
| modules.build.tests.test_model_collections.test_local_selection_and_escalation | passed | 0.012 |
| modules.build.tests.test_model_collections.test_plugin_records_selected_and_omitted | passed | 0.259 |
| modules.build.tests.test_model_collections.test_escalated_order_and_fail_fast&#91;False&#93; | passed | 0.255 |
| modules.build.tests.test_model_collections.test_escalated_order_and_fail_fast&#91;True&#93; | passed | 0.269 |
| modules.build.tests.test_model_collections.test_explicit_draft_feedback_retains_targeted_scope_for_broad_change | passed | 0.009 |
| modules.build.tests.test_model_collections.test_layered_shared_support_changes_escalate&#91;tests/conftest.py-changed&#93; | passed | 0.018 |
| modules.build.tests.test_model_collections.test_layered_shared_support_changes_escalate&#91;tests/integration/conftest.py-added&#93; | passed | 0.019 |
| modules.build.tests.test_model_collections.test_layered_shared_support_changes_escalate&#91;tests/tube_geometry.py-deleted&#93; | passed | 0.017 |
| modules.build.tests.test_model_collections.test_layered_shared_support_changes_escalate&#91;tests/fixtures/geometry.json-changed&#93; | passed | 0.018 |
| modules.build.tests.test_model_collections.test_active_root_model_collections_cover_native_inventory | passed | 0.111 |
| modules.build.tests.test_model_collections.test_active_root_model_selection_does_not_infer_dependencies&#91;False&#93; | passed | 0.003 |
| modules.build.tests.test_model_collections.test_active_root_model_selection_does_not_infer_dependencies&#91;True&#93; | passed | 0.003 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths0-primary-True-expected0&#93; | passed | 0.258 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths1-primary-True-expected1&#93; | passed | 0.250 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths2-primary-True-expected2&#93; | passed | 0.253 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths3-primary-True-None&#93; | passed | 0.252 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths4-primary-True-None&#93; | passed | 0.250 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths5-primary-True-None&#93; | passed | 0.257 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths6-primary-True-None&#93; | passed | 0.252 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths7-primary-True-None&#93; | passed | 0.251 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths8-all-True-None&#93; | passed | 0.251 |
| modules.build.tests.test_model_collections.test_direct_path_collection_exact_nodes&#91;paths9-primary-False-None&#93; | passed | 0.250 |
| modules.build.tests.test_model_probe.test_source_probe_matches_authored_intent | passed | 0.650 |
| modules.build.tests.test_model_probe.test_invalid_model_does_not_start_native_runtime | passed | 0.323 |
| modules.build.tests.test_model_probe.test_save_requires_native | passed | 0.080 |
| modules.build.tests.test_native_batch.test_reuses_container_but_not_cli_process | passed | 0.004 |
| modules.build.tests.test_native_batch.test_isolated_mode_keeps_case_mount | passed | 0.003 |
| modules.build.tests.test_native_batch.test_failed_container_identity_is_not_retried | passed | 0.003 |
| modules.build.tests.test_native_batch.test_mitcad_pin_is_prepared_once_and_recorded | passed | 0.003 |
| modules.build.tests.test_native_batch.test_process_records_and_private_home | passed | 0.037 |
| modules.build.tests.test_native_batch.test_incomplete_process_evidence_fails | passed | 0.003 |
| modules.build.tests.test_native_batch.test_cleanup_failure_fails_gate | passed | 0.003 |
| modules.build.tests.test_native_batch.test_requires_explicit_session | passed | 0.001 |
| modules.build.tests.test_native_batch.test_native_command_registers_actual_case_workspace | passed | 0.003 |
| modules.build.tests.test_native_batch.test_runtime_owned_allowed_paths | passed | 0.003 |
| modules.build.tests.test_native_batch.test_explicit_host_path_policy_uses_native_mcp_argv | passed | 0.036 |
| modules.build.tests.test_native_case.test_scope_and_output_guard | passed | 0.222 |
| modules.build.tests.test_native_case.test_exact_parameter_case_collection | passed | 0.482 |
| modules.build.tests.test_native_case.test_outcome_does_not_treat_skip_as_native_pass | passed | 0.002 |
| modules.build.tests.test_native_parallel.test_partition_uses_measured_module_costs_without_duplication | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_junit_requires_exact_passing_nodes&#91;missing&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_junit_requires_exact_passing_nodes&#91;duplicate&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_junit_requires_exact_passing_nodes&#91;failed&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_junit_requires_exact_passing_nodes&#91;skipped&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_merge_examples_preserves_disjoint_files_and_rejects_conflict | passed | 0.003 |
| modules.build.tests.test_native_parallel.test_native_overlay_accepts_only_equivalent_integration_ir | passed | 0.002 |
| modules.build.tests.test_native_parallel.test_overlay_never_masks_worker_or_semantic_conflicts&#91;ir.json-{"x": 1}-{"x": 1}\n-False&#93; | passed | 0.002 |
| modules.build.tests.test_native_parallel.test_overlay_never_masks_worker_or_semantic_conflicts&#91;ir.json-{"x": 1}-{"x": 2}-True&#93; | passed | 0.002 |
| modules.build.tests.test_native_parallel.test_overlay_never_masks_worker_or_semantic_conflicts&#91;ir.json-{"x": 1}-{"x": true}-True&#93; | passed | 0.002 |
| modules.build.tests.test_native_parallel.test_overlay_never_masks_worker_or_semantic_conflicts&#91;verification.json-{"x": 1}-{"x": 1}\n-True&#93; | passed | 0.002 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-qualification-True-False-batch-3-3&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-focused-True-False-batch-3-3&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-focused-False-False-batch-3-0&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-focused-True-True-batch-3-1&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-focused-True-False-isolated-3-1&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;extended-extended-True-False-batch-3-1&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;all-all-steps-True-False-batch-3-1&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;legacy-qualification-True-False-batch-3-1&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-qualification-True-False-batch-1-1&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_primary_worker_count_depends_on_execution_not_failure_policy&#91;primary-focused-True-False-batch-4-4&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_invalid_parallel_worker_override_is_rejected&#91;0&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_invalid_parallel_worker_override_is_rejected&#91;5&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_invalid_parallel_worker_override_is_rejected&#91;invalid&#93; | passed | 0.000 |
| modules.build.tests.test_native_parallel.test_worker_failure_signals_only_fail_fast&#91;fail-fast&#93; | passed | 0.001 |
| modules.build.tests.test_native_parallel.test_worker_failure_signals_only_fail_fast&#91;continue-on-error&#93; | passed | 0.001 |
| modules.build.tests.test_native_parallel.test_real_pytest_stop_preserves_teardown_and_does_not_run_next_case&#91;False&#93; | passed | 0.293 |
| modules.build.tests.test_native_parallel.test_real_pytest_stop_preserves_teardown_and_does_not_run_next_case&#91;True&#93; | passed | 0.217 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;none-fail-fast&#93; | passed | 0.010 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;none-continue-on-error&#93; | passed | 0.009 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;process-fail-fast&#93; | passed | 0.005 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;process-continue-on-error&#93; | passed | 0.005 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;missing-fail-fast&#93; | passed | 0.006 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;missing-continue-on-error&#93; | passed | 0.006 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;duplicate-fail-fast&#93; | passed | 0.005 |
| modules.build.tests.test_native_parallel.test_parallel_scheduler_publishes_only_complete_passing_evidence&#91;duplicate-continue-on-error&#93; | passed | 0.006 |
| modules.build.tests.test_native_probe_workflow.test_probe_requires_exact_failure_exit&#91;0&#93; | passed | 0.001 |
| modules.build.tests.test_native_probe_workflow.test_probe_requires_exact_failure_exit&#91;1&#93; | passed | 0.001 |
| modules.build.tests.test_native_probe_workflow.test_probe_requires_exact_failure_exit&#91;2&#93; | passed | 0.001 |
| modules.build.tests.test_native_probe_workflow.test_probe_requires_exact_failure_exit&#91;-9&#93; | passed | 0.001 |
| modules.build.tests.test_publish_evidence.test_integrated_publication_reports_acceptance_intent&#91;step0132&#93; | passed | 0.001 |
| modules.build.tests.test_publish_evidence.test_integrated_publication_reports_acceptance_intent&#91;step0133&#93; | passed | 0.001 |
| modules.build.tests.test_publish_evidence.test_publish_preserves_history_and_source_index | passed | 0.288 |
| modules.build.tests.test_publish_evidence.test_publish_rejects_moved_source | passed | 0.083 |
| modules.build.tests.test_publish_evidence.test_publish_rejects_target_race | passed | 0.153 |
| modules.build.tests.test_publish_evidence.test_publish_rejects_invalid_evidence&#91;failed&#93; | passed | 0.059 |
| modules.build.tests.test_publish_evidence.test_publish_rejects_invalid_evidence&#91;exploratory&#93; | passed | 0.056 |
| modules.build.tests.test_publish_evidence.test_publish_rejects_invalid_evidence&#91;missing&#93; | passed | 0.057 |
| modules.build.tests.test_publish_evidence.test_publish_rejects_invalid_evidence&#91;extra&#93; | passed | 0.058 |
| modules.build.tests.test_publish_evidence.test_ordinary_integration_preserves_accepted_step | passed | 1.011 |
| modules.build.tests.test_publish_evidence.test_main_ordinary_integration_preserves_historical_evidence | passed | 0.291 |
| modules.build.tests.test_publish_evidence.test_adoption_publishes_only_current_and_preserves_original_execution | passed | 0.305 |
| modules.build.tests.test_qualification_environment.test_same_contents_across_different_install_locations | passed | 0.004 |
| modules.build.tests.test_qualification_environment.test_changed_installed_contents_change_identity&#91;contents&#93; | passed | 0.004 |
| modules.build.tests.test_qualification_environment.test_changed_installed_contents_change_identity&#91;version&#93; | passed | 0.004 |
| modules.build.tests.test_qualification_environment.test_changed_installed_contents_change_identity&#91;script&#93; | passed | 0.004 |
| modules.build.tests.test_qualification_environment.test_unverifiable_distributions_are_rejected&#91;missing&#93; | passed | 0.002 |
| modules.build.tests.test_qualification_environment.test_unverifiable_distributions_are_rejected&#91;duplicate&#93; | passed | 0.003 |
| modules.build.tests.test_qualification_environment.test_unverifiable_distributions_are_rejected&#91;outside&#93; | passed | 0.002 |
| modules.build.tests.test_qualification_environment.test_capture_requires_actual_runner_and_all_three_interpreters | passed | 0.001 |
| modules.build.tests.test_qualification_environment.test_source_capture_verifies_actual_import_roots&#91;False&#93; | passed | 0.003 |
| modules.build.tests.test_qualification_environment.test_source_capture_verifies_actual_import_roots&#91;True&#93; | passed | 0.003 |
| modules.build.tests.test_qualification_environment.test_squash_environment_allows_only_proven_workflow_sha | passed | 0.001 |
| modules.build.tests.test_qualification_environment.test_source_squash_requires_same_tooling_and_product_boundaries | passed | 0.001 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;tree&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;base&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;head&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;reversed_parents&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;merge_parents&#93; | passed | 0.001 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;same_revision&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;invalid_sha&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;missing_commit&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;wrong_prior_workflow&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;wrong_current_workflow&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;kernel&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;image&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;workers&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;host&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;dev&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;clean&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;missing_interpreter&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;missing_runner&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;unavailable&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;unknown_schema&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_environment.test_squash_environment_rejects_non_equivalence&#91;unexpected_field&#93; | passed | 0.000 |
| modules.build.tests.test_qualification_report.test_slowest_tests_ranks_actual_testcases_across_reports | passed | 0.002 |
| modules.build.tests.test_qualification_report.test_report_reads_only_retained_dependency_and_runtime_fields | passed | 0.001 |
| modules.build.tests.test_qualification_report.test_summary_appends_without_rewriting_original_evidence&#91;False&#93; | passed | 0.001 |
| modules.build.tests.test_qualification_report.test_summary_appends_without_rewriting_original_evidence&#91;True&#93; | passed | 0.001 |
| modules.build.tests.test_qualification_scope.test_scopes_execute_exact_partition&#91;primary-1&#93; | passed | 0.250 |
| modules.build.tests.test_qualification_scope.test_scopes_execute_exact_partition&#91;extended-1&#93; | passed | 0.247 |
| modules.build.tests.test_qualification_scope.test_scopes_execute_exact_partition&#91;all-2&#93; | passed | 0.248 |
| modules.build.tests.test_qualification_scope.test_inventory_rejects_missing_overlapping_and_retired_proofs | passed | 0.007 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested0-True-expected0-unavailable0&#93; | passed | 0.251 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested1-True-expected1-unavailable1&#93; | passed | 0.256 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested2-True-expected2-unavailable2&#93; | passed | 0.250 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested3-True-expected3-unavailable3&#93; | passed | 0.250 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested4-True-expected4-unavailable4&#93; | passed | 0.256 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested5-True-expected5-unavailable5&#93; | passed | 0.252 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested6-True-expected6-unavailable6&#93; | passed | 0.257 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested7-False-expected7-unavailable7&#93; | passed | 0.251 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;extended-requested8-True-expected8-unavailable8&#93; | passed | 0.252 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;all-requested9-True-expected9-unavailable9&#93; | passed | 0.256 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;all-requested10-True-expected10-unavailable10&#93; | passed | 0.250 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;all-requested11-False-expected11-unavailable11&#93; | passed | 0.256 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;legacy-requested12-True-expected12-unavailable12&#93; | passed | 0.268 |
| modules.build.tests.test_qualification_scope.test_requested_groups_must_have_eligible_cases&#91;primary-requested13-False-expected13-unavailable13&#93; | passed | 0.268 |
| modules.build.tests.test_runtime.test_reuse_is_job_local_and_preserves_step_evidence | passed | 0.005 |
| modules.build.tests.test_runtime.test_preparation_times_only_executed_commands | passed | 0.004 |
| modules.build.tests.test_runtime.test_failed_pull_does_not_log_success_or_write_evidence | passed | 0.002 |
| modules.build.tests.test_runtime.test_reused_runtime_still_checks_step_version | passed | 0.003 |
| modules.build.tests.test_runtime.test_failed_version_does_not_populate_cache | passed | 0.002 |
| modules.build.tests.test_selection.test_selection | passed | 0.011 |
| modules.build.tests.test_selection.test_explicit_and_missing_focus | passed | 0.006 |
| modules.build.tests.test_selection.test_active_step_is_complete_qualification | passed | 0.005 |
| modules.build.tests.test_selection.test_active_steps_qualify_all_corrected_snapshots | passed | 0.007 |
| modules.build.tests.test_selection.test_model_collections_are_focused_only | passed | 0.004 |
| modules.build.tests.test_selection.test_full_qualification_ignores_stale_exploratory_override | passed | 0.004 |
| modules.build.tests.test_selection.test_targeted_feedback_only_on_exploratory_selection | passed | 0.003 |
| modules.build.tests.test_selection.test_automatic_draft_without_request_is_cheap_and_exploratory | passed | 0.003 |
| modules.build.tests.test_selection.test_automatic_draft_only_ignores_verified_inherited_request | passed | 0.007 |
| modules.build.tests.test_selection.test_automatic_draft_does_not_ignore_unproven_request | passed | 0.003 |
| modules.build.tests.test_selection.test_automatic_draft_rejects_malformed_request&#91;&#93; | passed | 0.002 |
| modules.build.tests.test_selection.test_automatic_draft_rejects_malformed_request&#91;&#91;&#93;&#93; | passed | 0.002 |
| modules.build.tests.test_selection.test_automatic_draft_rejects_malformed_request&#91;schema: 1\n&#93; | passed | 0.002 |
| modules.build.tests.test_selection.test_single_active_source_selection | passed | 0.003 |
| modules.build.tests.test_selection.test_automatic_draft_respects_explicit_full_request&#91;fail-fast&#93; | passed | 0.003 |
| modules.build.tests.test_selection.test_automatic_draft_respects_explicit_full_request&#91;continue-on-error&#93; | passed | 0.003 |
| modules.build.tests.test_selection.test_modern_complete_draft_uses_canonical_ready_scope&#91;fail-fast&#93; | passed | 0.010 |
| modules.build.tests.test_selection.test_modern_complete_draft_uses_canonical_ready_scope&#91;continue-on-error&#93; | passed | 0.010 |
| modules.build.tests.test_selection.test_incomplete_configured_gates_are_never_canonical_full_draft | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;absent-dev&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;absent-main&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;stale-dev&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;stale-main&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;malformed-dev&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;malformed-main&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;owned-dev&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_permanent_draft_keeps_light_feedback&#91;owned-main&#93; | passed | 0.004 |
| modules.build.tests.test_selection.test_active_root_priority_from_ci_and_owned_build | passed | 0.017 |
| modules.build.tests.test_selection.test_direct_path_selection_is_exploratory | passed | 0.023 |
| modules.build.tests.test_selection.test_direct_paths_expand_directory_without_duplicate_modules | passed | 0.013 |
| modules.build.tests.test_selection.test_all_library_tests_keeps_complete_draft | passed | 0.005 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths0&#93; | passed | 0.005 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;None&#93; | passed | 0.005 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;backend/test_box.py&#93; | passed | 0.005 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths3&#93; | passed | 0.007 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths4&#93; | passed | 0.007 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths5&#93; | passed | 0.007 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths6&#93; | passed | 0.005 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths7&#93; | passed | 0.007 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths8&#93; | passed | 0.007 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths9&#93; | passed | 0.007 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths10&#93; | passed | 0.011 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths11&#93; | passed | 0.009 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths12&#93; | passed | 0.009 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths13&#93; | passed | 0.009 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths14&#93; | passed | 0.009 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths15&#93; | passed | 0.009 |
| modules.build.tests.test_selection.test_direct_paths_fail_closed&#91;paths16&#93; | passed | 0.009 |
| modules.build.tests.test_selection.test_direct_paths_require_backend_and_reject_groups | passed | 0.012 |
| modules.build.tests.test_selection.test_direct_path_rejects_symlink_alias | passed | 0.009 |
| modules.build.tests.test_test_layout.test_review_inventory_records_owners_and_source | passed | 0.008 |
| modules.build.tests.test_test_layout.test_backend_contract_rejects_cross_layer_import&#91;from forge import Box&#93; | passed | 0.006 |
| modules.build.tests.test_test_layout.test_backend_contract_rejects_cross_layer_import&#91;from forge.forge import Forge&#93; | passed | 0.006 |
| modules.build.tests.test_test_layout.test_backend_contract_rejects_cross_layer_import&#91;import forge.frontend.sketch&#93; | passed | 0.006 |
| modules.build.tests.test_test_layout.test_backend_contract_rejects_cross_layer_import&#91;from forge.model_loader import load&#93; | passed | 0.006 |
| modules.build.tests.test_test_layout.test_missing_contract_fails | passed | 0.007 |
| modules.build.tests.test_test_layout.test_scope_rejects_wrong_directory_and_duplicate_module | passed | 0.008 |
| modules.build.tests.test_test_layout.test_real_pytest_collection_retains_exact_layout_inventory&#91;primary-2&#93; | passed | 0.267 |
| modules.build.tests.test_test_layout.test_real_pytest_collection_retains_exact_layout_inventory&#91;extended-1&#93; | passed | 0.265 |
| modules.build.tests.test_test_layout.test_real_pytest_collection_retains_exact_layout_inventory&#91;all-3&#93; | passed | 0.264 |
| modules.build.tests.test_test_layout.test_runner_separates_source_and_native_and_requires_review | passed | 0.006 |
| modules.build.tests.test_test_layout.test_owned_source_unit_rejects_wrong_layer&#91;backend-from forge import Box-Backend test crosses&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_owned_source_unit_rejects_wrong_layer&#91;frontend-from forge.backend import Backend-Frontend test crosses&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_owned_source_unit_rejects_wrong_layer&#91;ir-from forge.frontend import Box-IR test crosses&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_owned_source_unit_rejects_wrong_layer&#91;engine-from forge.backend import solidcraft-Engine test crosses&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_owned_source_unit_rejects_wrong_layer&#91;engine-from forge import Box-Engine test crosses&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_owned_source_unit_rejects_wrong_layer&#91;shared-from forge.ir import BoxIR-Shared test crosses&#93; | passed | 0.009 |
| modules.build.tests.test_test_layout.test_source_review_includes_pending_legacy_and_documented_owners | passed | 0.012 |
| modules.build.tests.test_test_layout.test_source_review_rejects_empty_repeated_or_unordered_contract&#91;"""Owned behavior of this test module."""\n\n\ndef test_contract():\n    """Verify one observable result.\n\n    Given:\n    When: The owning operation runs.\n    Then: The independently expected result is observed.\n    """\n    assert 2 + 2 == 4\n&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_source_review_rejects_empty_repeated_or_unordered_contract&#91;"""Owned behavior of this test module."""\n\n\ndef test_contract():\n    """Verify one observable result.\n\n    Given: A known input.\n    Given: Again.\n    When: The owning operation runs.\n    Then: The independently expected result is observed.\n    """\n    assert 2 + 2 == 4\n&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_source_review_rejects_empty_repeated_or_unordered_contract&#91;"""Owned behavior of this test module."""\n\n\ndef test_contract():\n    """Verify one observable result.\n\n    When: The owning operation runs.\n    Given: A known input.\n    Then: The independently expected result is observed.\n    """\n    assert 2 + 2 == 4\n&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_unowned_source_directories_cannot_escape_inventory&#91;unit/unowned&#93; | passed | 0.007 |
| modules.build.tests.test_test_layout.test_unowned_source_directories_cannot_escape_inventory&#91;integration/unowned&#93; | passed | 0.008 |
| modules.build.tests.test_test_layout.test_legacy_native_inventory_is_explicit_and_never_waives_execution | passed | 0.018 |
| modules.build.tests.test_test_layout.test_source_feedback_reuses_tools_and_keeps_source_contracts | passed | 0.003 |
| modules.build.tests.test_test_layout.test_full_qualification_retains_isolated_install_and_aggregate_tools | passed | 0.006 |
| modules.build.tests.test_workflow.test_qualification_modes&#91;auto-focus-flags0&#93; | passed | 0.001 |
| modules.build.tests.test_workflow.test_qualification_modes&#91;active-step-flags1&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_qualification_modes&#91;focused-flags2&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_qualification_modes&#91;all-steps-flags3&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_qualification_modes&#91;qualification-flags4&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_focused_selection_and_strategy | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_STEP-step0133-auto-focus&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_STEP-step0133-active-step&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_STEP-step0133-all-steps&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_STEP-step0133-qualification&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_LAYER-backend-auto-focus&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_LAYER-backend-active-step&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_LAYER-backend-all-steps&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_only_focused_mode_accepts_explicit_selection&#91;SELECTED_LAYER-backend-qualification&#93; | passed | 0.000 |
| modules.build.tests.test_workflow.test_unknown_mode_is_rejected | passed | 0.000 |
| modules.build.tests.test_workflow.test_runner_failure_remains_a_workflow_failure | passed | 0.001 |
| modules.build.tests.test_workflow.test_workflow_wiring_has_no_inline_implementation | passed | 0.013 |

### unit cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.unit.backend.test_applied_pattern_plans.test_named_and_direct_pattern_select_same_exact_native_command | passed | 0.006 |
| tests.unit.backend.test_applied_pattern_plans.test_named_composite_cut_retains_existing_native_combine_plan | passed | 0.005 |
| tests.unit.backend.test_applied_pattern_plans.test_additive_pattern_binds_one_native_join&#91;cylinder&#93; | passed | 0.002 |
| tests.unit.backend.test_applied_pattern_plans.test_additive_pattern_binds_one_native_join&#91;extrude&#93; | passed | 0.002 |
| tests.unit.backend.test_assembly_execution_planning.test_copy_pose_is_snapshotted_before_later_source_motion | passed | 0.001 |
| tests.unit.backend.test_assembly_execution_planning.test_nested_owner_placements_are_in_one_document_plan | passed | 0.001 |
| tests.unit.backend.test_assembly_execution_planning.test_identity_copies_need_no_synthetic_native_placement | passed | 0.001 |
| tests.unit.backend.test_assembly_execution_planning.test_first_editable_placement_keeps_exact_parameter_expression | passed | 0.001 |
| tests.unit.backend.test_assembly_execution_planning.test_fresh_instance_does_not_inherit_source_pose | passed | 0.001 |
| tests.unit.backend.test_assembly_execution_planning.test_fresh_instance_after_editable_source_has_independent_expression | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_observed_tree_matches_realized_definition_and_copy | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;reparent&#93; | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;duplicate-body&#93; | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;lost-copy&#93; | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;parent&#93; | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_duplicate_native_occurrence_result_is_not_hidden_by_sets | passed | 0.001 |
| tests.unit.backend.test_assembly_ownership.test_unexpected_child_in_leaf_definition_is_rejected | passed | 0.002 |
| tests.unit.backend.test_atomic_operation_commit.test_rejected_body_transition_leaves_no_feature_binding | passed | 0.002 |
| tests.unit.backend.test_atomic_operation_commit.test_conflicting_feature_commit_leaves_body_ledger_unchanged | passed | 0.002 |
| tests.unit.backend.test_commands.test_native_box_command | passed | 0.001 |
| tests.unit.backend.test_commands.test_native_alignment_command_uses_structured_exact_frames | passed | 0.001 |
| tests.unit.backend.test_compensation_lowering.test_bounded_compensation_native_expression | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;None-None-10&#93; | passed | 0.002 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;missing-binding-Missing native feature binding-0&#93; | passed | 0.002 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;feature-id-did not resolve to the authored identity-1&#93; | passed | 0.003 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;columns-Native table columns differ-3&#93; | passed | 0.002 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;activation-Configuration activation failed-9&#93; | passed | 0.002 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;row-value-Native configuration state differs-10&#93; | passed | 0.003 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;rule-value-Native configuration state differs-10&#93; | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_configuration_observed_native_binding&#91;target-id-Native configuration state differs-10&#93; | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_initially_suppressed_extrusion_observed_contract&#91;None&#93; | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_initially_suppressed_extrusion_observed_contract&#91;identity&#93; | passed | 0.002 |
| tests.unit.backend.test_configuration_binding.test_initially_suppressed_extrusion_observed_contract&#91;suppressed&#93; | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_initially_suppressed_extrusion_observed_contract&#91;geometry&#93; | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_fixed_sheet_switch_does_not_create_native_configuration&#91;50&#93; | passed | 0.004 |
| tests.unit.backend.test_configuration_binding.test_fixed_sheet_switch_does_not_create_native_configuration&#91;100&#93; | passed | 0.001 |
| tests.unit.backend.test_configuration_binding.test_fixed_sheet_switch_does_not_create_native_configuration&#91;120&#93; | passed | 0.001 |
| tests.unit.backend.test_contextual_literal_translation.test_literal_divisor_translation_respects_output_role | passed | 0.001 |
| tests.unit.backend.test_contextual_literal_translation.test_literal_ratio_translation_with_known_length | passed | 0.001 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_multi_profile_cut_targets_receiver&#91;default&#93; | passed | 0.003 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_multi_profile_cut_targets_receiver&#91;points&#93; | passed | 0.002 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;standalone&#93; | passed | 0.001 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;single&#93; | passed | 0.002 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;named&#93; | passed | 0.002 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;shifted&#93; | passed | 0.002 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;copied&#93; | passed | 0.002 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;join&#93; | passed | 0.002 |
| tests.unit.backend.test_detached_multi_profile_cut.test_detached_cut_preserves_other_tool_histories&#91;intersect&#93; | passed | 0.002 |
| tests.unit.backend.test_execution_owners.test_sketch_executor_without_backend | passed | 0.002 |
| tests.unit.backend.test_execution_owners.test_solid_executor_without_backend | passed | 0.002 |
| tests.unit.backend.test_execution_owners.test_assembly_executor_without_backend | passed | 0.005 |
| tests.unit.backend.test_execution_owners.test_parameter_executor_without_backend&#91;False&#93; | passed | 0.002 |
| tests.unit.backend.test_execution_owners.test_parameter_executor_without_backend&#91;True&#93; | passed | 0.003 |
| tests.unit.backend.test_execution_owners.test_sheet_executor_binds_rule_and_sketch | passed | 0.002 |
| tests.unit.backend.test_execution_owners.test_topology_executor_stages_and_resets_generated_faces | passed | 0.001 |
| tests.unit.backend.test_execution_owners.test_solid_reuses_only_current_edge_binding_faces | passed | 0.004 |
| tests.unit.backend.test_execution_owners.test_reused_prior_faces_reject_foreign_receiver | passed | 0.002 |
| tests.unit.backend.test_execution_owners.test_component_rename_reserves_free_physical_name | passed | 0.001 |
| tests.unit.backend.test_execution_owners.test_component_fallback_checks_exact_native_owner | passed | 0.002 |
| tests.unit.backend.test_exploded_view_commands.test_no_views_does_not_send_commands | passed | 0.001 |
| tests.unit.backend.test_historical_cap.test_historical_cap_targets_current_receiver | passed | 0.003 |
| tests.unit.backend.test_historical_cap.test_unrelated_historical_owner_is_rejected | passed | 0.003 |
| tests.unit.backend.test_hole_entry.test_native_entry_requires_observed_face_interior | passed | 0.001 |
| tests.unit.backend.test_hole_entry.test_native_entry_rejects_missing_actual_intersection | passed | 0.001 |
| tests.unit.backend.test_hole_entry.test_entry_rays_only_use_observed_planes_at_requested_point | passed | 0.001 |
| tests.unit.backend.test_join_demand_runtime.test_ordinary_combine_does_not_query_join_provenance | passed | 0.004 |
| tests.unit.backend.test_join_edge_binding.test_join_plan_binds_ordered_command_dependencies | passed | 0.008 |
| tests.unit.backend.test_join_edge_binding.test_direct_primitive_join_does_not_change_existing_lowering | passed | 0.004 |
| tests.unit.backend.test_join_edge_binding.test_observation_retains_original_face_through_later_join | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observation_rejects_invalid_original_operand&#91;missing&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observation_rejects_invalid_original_operand&#91;ambiguous&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observation_rejects_invalid_original_operand&#91;nonexact&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observation_rejects_invalid_original_operand&#91;overlap&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observed_join_pair_must_survive_exactly_once&#91;missing&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observed_join_pair_must_survive_exactly_once&#91;split&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observed_join_pair_must_survive_exactly_once&#91;nonexact&#93; | passed | 0.001 |
| tests.unit.backend.test_join_edge_binding.test_observed_join_pair_must_survive_exactly_once&#91;unrelated&#93; | passed | 0.001 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;None&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;grounding&#93; | passed | 0.001 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;joint_id&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;dof&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;endpoint&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;angle&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;limits&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;snap&#93; | passed | 0.002 |
| tests.unit.backend.test_joint_binding.test_exact_joint_binding_at_nested_world_poses&#91;suppressed&#93; | passed | 0.002 |
| tests.unit.backend.test_native_edge_adjacency.test_nested_face_history_separator | passed | 0.001 |
| tests.unit.backend.test_native_edge_adjacency.test_ambiguous_or_unresolved_names_are_not_guessed | passed | 0.001 |
| tests.unit.backend.test_native_edge_adjacency.test_numbered_wall_hook_history_edge | passed | 0.001 |
| tests.unit.backend.test_native_edge_adjacency.test_genuine_face_suffix_is_not_stripped | passed | 0.001 |
| tests.unit.backend.test_native_edge_adjacency.test_numbered_edge_collision_and_malformed_suffix_fail_closed | passed | 0.001 |
| tests.unit.backend.test_native_edge_adjacency.test_numbered_seam_preserves_existing_seam_contract | passed | 0.001 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;None-cylinder&#93; | passed | 0.004 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;None-cone&#93; | passed | 0.004 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;None-cylinder-join&#93; | passed | 0.004 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;id-cylinder&#93; | passed | 0.005 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;id-cone&#93; | passed | 0.004 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;id-cylinder-join&#93; | passed | 0.003 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;missing-name-cylinder&#93; | passed | 0.005 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;missing-name-cone&#93; | passed | 0.003 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;missing-name-cylinder-join&#93; | passed | 0.003 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;empty-name-cylinder&#93; | passed | 0.003 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;empty-name-cone&#93; | passed | 0.003 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;empty-name-cylinder-join&#93; | passed | 0.004 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;type-cylinder&#93; | passed | 0.004 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;type-cone&#93; | passed | 0.003 |
| tests.unit.backend.test_native_pattern_feature_response.test_direct_cut_pattern_uses_native_feature_response&#91;type-cylinder-join&#93; | passed | 0.003 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_accept_exact_effects&#91;None-None-live0-False-None-response0-expected0&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_accept_exact_effects&#91;Target-Tool-live1-False-None-response1-expected1&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_accept_exact_effects&#91;Source-None-live2-False-Mirror-response2-expected2&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_accept_exact_effects&#91;Target-None-live3-True-None-response3-expected3&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch0-Missing body identity lists&#93; | passed | 0.002 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch1-Missing body identity lists&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch2-update its target&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch3-consume only its tool&#93; | passed | 0.002 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch4-consume only its tool&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch5-Inconsistent observed&#93; | passed | 0.002 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch6-Inconsistent observed&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_result_bodies_reject_invalid_combine_effect&#91;patch7-Inconsistent observed&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_dependent_mirror_removal_cannot_change_an_unrelated_body | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_copy_fallback_requests_observed_owner_without_mutating_identity | passed | 0.003 |
| tests.unit.backend.test_native_result_contracts.test_fallback_owner_requires_exact_observed_membership&#91;components0&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_fallback_owner_requires_exact_observed_membership&#91;components1&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_fallback_owner_requires_exact_observed_membership&#91;components2&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_fallback_owner_accepts_only_one_matching_component | passed | 0.000 |
| tests.unit.backend.test_native_result_contracts.test_rename_response_has_its_own_exact_identity_contract | passed | 0.002 |
| tests.unit.backend.test_native_result_contracts.test_pattern_result_cardinality_is_defined_by_its_actual_source_mode&#91;feature_sources0-created0-expected0&#93; | passed | 0.002 |
| tests.unit.backend.test_native_result_contracts.test_pattern_result_cardinality_is_defined_by_its_actual_source_mode&#91;feature_sources1-created1-expected1&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_required_feature_identity_rejects_non_native_handle&#91;None&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_required_feature_identity_rejects_non_native_handle&#91;True&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_required_feature_identity_rejects_non_native_handle&#91;1.5&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_required_feature_identity_rejects_non_native_handle&#91;1&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_required_feature_identity_rejects_non_native_handle&#91;-1&#93; | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_legacy_pattern_feature_identity_domain_is_preserved | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_normalized_body_response_owns_immutable_native_lists | passed | 0.001 |
| tests.unit.backend.test_native_result_contracts.test_exact_dependent_mirror_remove_observation | passed | 0.001 |
| tests.unit.backend.test_native_taper_translation.test_native_taper_fields&#91;False&#93; | passed | 0.001 |
| tests.unit.backend.test_native_taper_translation.test_native_taper_fields&#91;True&#93; | passed | 0.001 |
| tests.unit.backend.test_operation_plan_values.test_moved_plan_values_preserve_class_identity | passed | 0.001 |
| tests.unit.backend.test_operation_plan_values.test_named_mirror_plan_preserves_exact_source_and_survivor | passed | 0.002 |
| tests.unit.backend.test_parameter_edits.test_parameter_edits_keep_units_and_batch_expressions | passed | 0.001 |
| tests.unit.backend.test_parameter_edits.test_numeric_edit_uses_declared_display_unit | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_plastic_point_selects_exact_coplanar_descendant | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_invalid_plastic_support&#91;False&#93; | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_invalid_plastic_support&#91;True&#93; | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_plastic_spec_and_native_command_keep_exact_fields&#91;spec0-boss-boss-dimensions0-vectors0&#93; | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_plastic_spec_and_native_command_keep_exact_fields&#91;spec1-lip-lip-dimensions1-vectors1&#93; | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_plastic_spec_and_native_command_keep_exact_fields&#91;spec2-rest-rest-dimensions2-vectors2&#93; | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_plastic_spec_and_native_command_keep_exact_fields&#91;spec3-snapfit-snap_fit-dimensions3-vectors3&#93; | passed | 0.001 |
| tests.unit.backend.test_plastic_binding.test_plastic_translation_retains_symbolic_dimension_and_rejects_unknown | passed | 0.002 |
| tests.unit.backend.test_presentation_observation.test_invalid_assignment_observation&#91;material&#93; | passed | 0.001 |
| tests.unit.backend.test_presentation_observation.test_invalid_assignment_observation&#91;material-body&#93; | passed | 0.001 |
| tests.unit.backend.test_presentation_observation.test_invalid_assignment_observation&#91;appearance-body&#93; | passed | 0.001 |
| tests.unit.backend.test_presentation_observation.test_invalid_assignment_observation&#91;color&#93; | passed | 0.001 |
| tests.unit.backend.test_presentation_observation.test_invalid_assignment_observation&#91;missing-look&#93; | passed | 0.001 |
| tests.unit.backend.test_session_notifications.test_notifications_are_not_responses | passed | 0.003 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;notification-id&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;notification-result&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;notification-error&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;invalid-params&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;wrong-version&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;server-request&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_invalid_or_mismatched_message_still_fails&#91;wrong-reply-id&#93; | passed | 0.002 |
| tests.unit.backend.test_session_notifications.test_notification_flood_is_bounded | passed | 0.013 |
| tests.unit.backend.test_session_notifications.test_solidcraft_connector_explicit_host_file_roots | passed | 0.005 |
| tests.unit.backend.test_shared_backend_execution.test_opaque_identity_lifecycle_and_owner_scope | passed | 0.001 |
| tests.unit.backend.test_shared_backend_execution.test_copy_retains_source_and_split_requires_single_operand | passed | 0.001 |
| tests.unit.backend.test_shared_backend_execution.test_reject_stale_duplicate_and_missing_results | passed | 0.001 |
| tests.unit.backend.test_sheet_edge_binding.test_bind_observed_sheet_edge&#91;0&#93; | passed | 0.004 |
| tests.unit.backend.test_sheet_edge_binding.test_bind_observed_sheet_edge&#91;1&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_bind_observed_sheet_edge&#91;2&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;missing&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;ambiguous&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;nonexact&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;unknown&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;bad_mid&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;off_edge&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;duplicate&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_sheet_binding_rejects_invalid_observation&#91;foreign&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_named_sheet_edge_uses_observed_identity | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_named_sheet_edge_rejects_invalid_lineage&#91;missing&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_named_sheet_edge_rejects_invalid_lineage&#91;split&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_edge_binding.test_named_sheet_edge_rejects_invalid_lineage&#91;opposite&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_plan_binds_observed_sketch_and_explicit_rule | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_plan_rejects_multiple_roots_before_rule_execution | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_native_sheet_rule_and_body_contracts_reject_wrong_observations | passed | 0.003 |
| tests.unit.backend.test_sheet_metal_backend.test_contour_plan_binds_ordered_observed_native_curves | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_rule_collision_does_not_authorize_native_rule_edit | passed | 0.003 |
| tests.unit.backend.test_sheet_metal_backend.test_fold_plan_binds_actual_receiver_and_line | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_edge_flange_plan_preserves_exact_receiver_and_defaults | passed | 0.003 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_continuation_requires_exact_changed_body | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_new_sheet_commands_preserve_receiver_and_defaults | passed | 0.004 |
| tests.unit.backend.test_sheet_metal_backend.test_perforation_requires_metadata_only_effect_and_new_field | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_cut_pattern_fold_reuses_direct_feature_plan | passed | 0.003 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_rejects_unqualified_solid_boolean&#91;join&#93; | passed | 0.002 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_rejects_unqualified_solid_boolean&#91;intersect&#93; | passed | 0.001 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_rejects_unqualified_solid_boolean&#91;cut&#93; | passed | 0.001 |
| tests.unit.backend.test_sheet_metal_backend.test_component_sheet_scope_preserves_linear_local_history | passed | 0.004 |
| tests.unit.backend.test_sheet_metal_backend.test_component_sheet_rule_collision_preserves_independent_expressions | passed | 0.001 |
| tests.unit.backend.test_sheet_metal_backend.test_component_sheet_creation_checks_owner_even_with_exact_name | passed | 0.001 |
| tests.unit.backend.test_sheet_metal_backend.test_standard_sheet_cuts_keep_one_receiver_before_and_after_fold | passed | 0.003 |
| tests.unit.backend.test_sheet_metal_backend.test_sheet_direct_sketch_patterns_keep_one_cut_receiver | passed | 0.003 |
| tests.unit.backend.test_sheet_metal_backend.test_component_independent_sheet_and_solid_roots | passed | 0.003 |
| tests.unit.backend.test_shell_binding.test_shell_binds_symbolic_thickness | passed | 0.002 |
| tests.unit.backend.test_shell_binding.test_shell_rejects_missing_or_duplicate_bound_faces&#91;names0&#93; | passed | 0.002 |
| tests.unit.backend.test_shell_binding.test_shell_rejects_missing_or_duplicate_bound_faces&#91;names1&#93; | passed | 0.001 |
| tests.unit.backend.test_shell_binding.test_shell_rejects_missing_or_duplicate_bound_faces&#91;names2&#93; | passed | 0.001 |
| tests.unit.backend.test_shell_binding.test_shell_requires_target_and_exact_face_bindings | passed | 0.003 |
| tests.unit.backend.test_shell_binding.test_shell_lineage_distinguishes_floor_rim_and_stale_faces | passed | 0.002 |
| tests.unit.backend.test_shell_binding.test_shell_face_provenance_preserves_native_history_boundaries | passed | 0.001 |
| tests.unit.backend.test_stub_connector.test_connector_rejects_unexpected_and_unused_messages | passed | 0.002 |
| tests.unit.backend.test_stub_connector.test_invalid_fixture | passed | 0.001 |
| tests.unit.backend.test_translation.test_box_translation&#91;dimensions0-corner0&#93; | passed | 0.002 |
| tests.unit.backend.test_translation.test_box_translation&#91;dimensions1-corner1&#93; | passed | 0.001 |
| tests.unit.backend.test_translation.test_nested_placement | passed | 0.004 |
| tests.unit.backend.test_translation.test_repeated_body_moves_preserve_history | passed | 0.002 |
| tests.unit.backend.test_translation.test_two_composite_unions_are_not_flattened | passed | 0.002 |
| tests.unit.backend.test_translation.test_plan_multiple_objects | passed | 0.001 |
| tests.unit.backend.test_translation.test_composite_tool_is_not_flattened | passed | 0.002 |
| tests.unit.backend.test_translation.test_specialized_box_coordinate_convention | passed | 0.001 |
| tests.unit.backend.test_translation.test_sketch_translation_is_an_ordered_command_list | passed | 0.001 |
| tests.unit.backend.test_unqualified_pattern_sources.test_new_selector_fails_closed_before_native_lowering&#91;box&#93; | passed | 0.002 |
| tests.unit.backend.test_unqualified_pattern_sources.test_new_selector_fails_closed_before_native_lowering&#91;linear-cylinder&#93; | passed | 0.002 |
| tests.unit.backend.test_unqualified_pattern_sources.test_new_selector_fails_closed_before_native_lowering&#91;earlier-cylinder&#93; | passed | 0.002 |
| tests.unit.backend.test_unqualified_pattern_sources.test_new_selector_fails_closed_before_native_lowering&#91;boss&#93; | passed | 0.002 |
| tests.unit.backend.test_unqualified_pattern_sources.test_modifier_source_is_identified_but_not_realized&#91;fillet&#93; | passed | 0.001 |
| tests.unit.backend.test_unqualified_pattern_sources.test_modifier_source_is_identified_but_not_realized&#91;chamfer&#93; | passed | 0.001 |
| tests.unit.engine.test_drawing_actions.test_explicit_drawing_actions | passed | 0.003 |
| tests.unit.engine.test_engine_lifecycle.test_lifecycle_and_reopen | passed | 0.003 |
| tests.unit.engine.test_engine_lifecycle.test_original_error_survives_cleanup_failure | passed | 0.002 |
| tests.unit.engine.test_instance_root_binding.test_explicit_instance_root_binds_parameters&#91;model = Part.instance(width_mm=12)&#93; | passed | 0.003 |
| tests.unit.engine.test_instance_root_binding.test_explicit_instance_root_binds_parameters&#91;Red = Part.with_appearance("Red")\nmodel = Red.instance(width_mm=12)&#93; | passed | 0.003 |
| tests.unit.engine.test_instance_root_binding.test_explicit_instance_root_binds_parameters&#91;model = Part.with_appearance("Red").instance(width_mm=12)&#93; | passed | 0.002 |
| tests.unit.engine.test_instance_root_binding.test_imported_instance_variant_binds_once | passed | 0.008 |
| tests.unit.engine.test_instance_root_binding.test_explicit_root_does_not_reuse_fixed_instance | passed | 0.006 |
| tests.unit.frontend.test_anchors.test_all_named_anchors_and_compositions | passed | 0.020 |
| tests.unit.frontend.test_anchors.test_conflicting_anchors&#91;bottom-top&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_conflicting_anchors&#91;bottom-bottom&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_conflicting_anchors&#91;left-right&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_conflicting_anchors&#91;front-back&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_conflicting_anchors&#91;front_bottom_left-left&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_absolute_placement_and_relative_move | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_curved_bounds_after_orientation | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_invalid_anchor&#91;not_an_anchor&#93; | passed | 0.002 |
| tests.unit.frontend.test_anchors.test_invalid_anchor&#91;inner_bottom&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_invalid_anchor&#91;value2&#93; | passed | 0.001 |
| tests.unit.frontend.test_anchors.test_invalid_absolute_placement | passed | 0.003 |
| tests.unit.frontend.test_anchors.test_composite_inherits_authored_left_origin | passed | 0.004 |
| tests.unit.frontend.test_applied_operands.test_boolean_application_keeps_exact_intents&#91;add-join&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_boolean_application_keeps_exact_intents&#91;or_-join&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_boolean_application_keeps_exact_intents&#91;sub-cut&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_boolean_application_keeps_exact_intents&#91;and_-intersect&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_placed_operands_keep_distinct_source_identity&#91;&lt;lambda&gt;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_placed_operands_keep_distinct_source_identity&#91;&lt;lambda&gt;1&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_failed_configured_application_keeps_roots_and_feature&#91;receiver&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_failed_configured_application_keeps_roots_and_feature&#91;tool&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_composed_hole_cannot_partially_capture_feature | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_second_hole_failure_leaves_no_intermediate_root | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_placed_operand_cannot_cross_component_owner&#91;&lt;lambda&gt;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_placed_operand_cannot_cross_component_owner&#91;&lt;lambda&gt;1&#93; | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_invalid_relations_keep_existing_diagnostics | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_already_captured_feature_keeps_original_operation | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_foreign_support_cannot_be_used_to_place_hole | passed | 0.001 |
| tests.unit.frontend.test_applied_operands.test_registration_failure_restores_shared_owner_dictionary | passed | 0.001 |
| tests.unit.frontend.test_attachment_intent.test_named_references_follow_original_cylinder_axis | passed | 0.001 |
| tests.unit.frontend.test_attachment_intent.test_attachment_preserves_owner_and_rotates_references | passed | 0.003 |
| tests.unit.frontend.test_attachment_intent.test_attachment_maps_noncenter_constructor_origin | passed | 0.002 |
| tests.unit.frontend.test_attachment_intent.test_cartesian_box_mating_and_sphere | passed | 0.002 |
| tests.unit.frontend.test_attachment_intent.test_diagonal_frame_mating | passed | 0.002 |
| tests.unit.frontend.test_attachment_intent.test_reference_ownership_and_explicit_scope | passed | 0.004 |
| tests.unit.frontend.test_body_mirror_intent.test_mirror_origin_and_immutable_source&#91;XY-expected0&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_mirror_intent.test_mirror_origin_and_immutable_source&#91;XZ-expected1&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_mirror_intent.test_mirror_origin_and_immutable_source&#91;YZ-expected2&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_mirror_intent.test_mirror_replaces_root | passed | 0.001 |
| tests.unit.frontend.test_body_mirror_intent.test_invalid_mirror_plane | passed | 0.001 |
| tests.unit.frontend.test_body_mirror_intent.test_cross_component_mirror | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_authored_names_without_backend | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_name_propagation | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_copy_and_rename_root_semantics | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_invalid_body_name&#91;&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_invalid_body_name&#91; &#93; | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_invalid_body_name&#91;aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_invalid_body_name&#91;3&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_name_intent.test_stale_copy_source_rejected | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_density&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_density&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_density&#91;1001&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_density&#91;nan&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_density&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_appearance&#91;red&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_appearance&#91;#123&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_appearance&#91;#12345678&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_invalid_appearance&#91;None&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_presentation_intent.test_repeated_annotation_replaces_only_its_category | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_rotation_preserves_authored_origin_and_name | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_zero_rotation_is_noop | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_angles&#91;inf&#93; | passed | 0.002 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_angles&#91;nan&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_angles&#91;45&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_angles&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_rotation_call_forms&#91;args0-kwargs0&#93; | passed | 0.002 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_rotation_call_forms&#91;args1-kwargs1&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_rotation_call_forms&#91;args2-kwargs2&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_rotation_call_forms&#91;args3-kwargs3&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_rotation_call_forms&#91;args4-kwargs4&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_invalid_rotation_call_forms&#91;args5-kwargs5&#93; | passed | 0.001 |
| tests.unit.frontend.test_body_rotation_intent.test_positional_xyz_is_not_accepted | passed | 0.001 |
| tests.unit.frontend.test_box.test_box_intent | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;True-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;True-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;True-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;10-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;10-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;10-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;None-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;None-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;None-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;0-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;0-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;0-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;-1-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;-1-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;-1-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;nan-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;nan-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;nan-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;inf-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;inf-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;inf-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;symbolic-zero-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;symbolic-zero-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;symbolic-zero-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;symbolic-negative-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;symbolic-negative-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_box.test_invalid_dimensions&#91;symbolic-negative-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;min-values0-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;max-values1-6&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;sqrt-values2-3&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;abs-values3-4&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;round-values4-3&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;floor-values5-3&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_literal_and_symbolic_math&#91;atan-values6-45&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_atan_role_is_angle | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_sqrt_requires_unitless_input | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_round_matches_cad_tie_convention&#91;2.5-3&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_round_matches_cad_tie_convention&#91;-2.5--3&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_round_matches_cad_tie_convention&#91;2.49-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_public_scalar_exports_have_one_frontend_owner | passed | 0.001 |
| tests.unit.frontend.test_cadmath.test_no_legacy_numeric_snapshot_alias | passed | 0.000 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;10-policy0-2-10-10&#93; | passed | 0.002 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;10-policy1-2-10.2-9.8&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;100-policy2-2-101-99&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;20-policy3-1-20.2-19.8&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;10-policy4-2-10.3-9.7&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;30-policy5-2-30.3-29.7&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;40-policy6-2-40.4-39.6&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;100-policy7-2-100.4-99.6&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;40-policy8-2-40.4-39.6&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;10-policy9-2-10.1-9.9&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;10-policy10-2-10.4-9.6&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;100-policy11-2-100.6-99.4&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;10--0.1-1-9.9-10.1&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_arithmetic&#91;0-0.1-2-0.2--0.2&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs0&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs1&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs2&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs3&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs4&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs5&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_policy&#91;kwargs6&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_faces&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_faces&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_faces&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_faces&#91;3&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_faces&#91;1.0&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_faces&#91;2&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_scalar&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_scalar&#91;inf&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_scalar&#91;nan&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_scalar&#91;10&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_invalid_scalar&#91;value4&#93; | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_policy_is_immutable_and_zero_is_identity | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_symbolic_policy_and_explicit_scalar_keep_dependencies | passed | 0.001 |
| tests.unit.frontend.test_compensation.test_compensation_uses_canonical_length | passed | 0.001 |
| tests.unit.frontend.test_component_authoring.test_component_direct_context | passed | 0.001 |
| tests.unit.frontend.test_component_authoring.test_constructor_and_single_shape | passed | 0.001 |
| tests.unit.frontend.test_component_authoring.test_invalid_class | passed | 0.001 |
| tests.unit.frontend.test_component_instances.test_instances_share_canonical_arguments_but_not_placement | passed | 0.002 |
| tests.unit.frontend.test_component_instances.test_variants_are_immutable_and_normalized | passed | 0.002 |
| tests.unit.frontend.test_component_instances.test_registry_is_owner_local_and_preserves_symbolic_identity | passed | 0.002 |
| tests.unit.frontend.test_component_instances.test_failed_instance_does_not_cache_or_register | passed | 0.002 |
| tests.unit.frontend.test_component_instances.test_mutable_instance_parameters_rejected_without_changing_normal_call | passed | 0.002 |
| tests.unit.frontend.test_component_instances.test_fresh_instance_datum_alignment_ignores_first_rotation | passed | 0.002 |
| tests.unit.frontend.test_component_instances.test_reusable_named_assembly_instances_share_child_definitions | passed | 0.002 |
| tests.unit.frontend.test_component_presentation_intent.test_context_and_fluent_defaults_match | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_existing_factory_fields_not_intercepted | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_assignment_after_exposure_rejected&#91;copy&#93; | passed | 0.002 |
| tests.unit.frontend.test_component_presentation_intent.test_assignment_after_exposure_rejected&#91;move&#93; | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_assignment_after_exposure_rejected&#91;to_ir&#93; | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_assignment_after_exposure_rejected&#91;child&#93; | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_assignment_after_exposure_rejected&#91;feature&#93; | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_frozen_child_and_linked_definition_identity | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_invalid_component_defaults_rejected | passed | 0.001 |
| tests.unit.frontend.test_component_presentation_intent.test_configuration_seals_component_defaults | passed | 0.001 |
| tests.unit.frontend.test_configuration.test_final_shape_configuration_uses_authored_handles | passed | 0.002 |
| tests.unit.frontend.test_configuration.test_configuration_rejects_unrelated_parameter | passed | 0.001 |
| tests.unit.frontend.test_configuration.test_initial_suppression_preserves_named_cut | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;origin-face&#93; | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;origin-reference&#93; | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;origin-revolve&#93; | passed | 0.002 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;origin-loft&#93; | passed | 0.002 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;origin-path&#93; | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;rotation-face&#93; | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;rotation-reference&#93; | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;rotation-revolve&#93; | passed | 0.001 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;rotation-loft&#93; | passed | 0.002 |
| tests.unit.frontend.test_construction_plane_limits.test_explicit_frame_support_limits&#91;rotation-path&#93; | passed | 0.002 |
| tests.unit.frontend.test_contour_transformations.test_independent_owned_copy_and_mirror | passed | 0.002 |
| tests.unit.frontend.test_contour_transformations.test_standalone_moved_arc_mirror_preserves_source_and_offset | passed | 0.001 |
| tests.unit.frontend.test_contour_transformations.test_contour_transform_scope_is_explicit | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_fillet_preserves_source_and_selection | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_radius&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_radius&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_radius&#91;nan&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_radius&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_empty_selection_rejected | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_consumer_cardinal_pair_and_direction_ir | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_chamfer_options&#91;options0&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_chamfer_options&#91;options1&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_chamfer_options&#91;options2&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_invalid_chamfer_options&#91;options3&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_asymmetric_chamfer_intent | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_tangent_chain_requires_boolean&#91;1-fillet&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_tangent_chain_requires_boolean&#91;1-chamfer&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_tangent_chain_requires_boolean&#91;None-fillet&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_tangent_chain_requires_boolean&#91;None-chamfer&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_tangent_chain_requires_boolean&#91;true-fillet&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_modifier_intent.test_tangent_chain_requires_boolean&#91;true-chamfer&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_selector_intent.test_between_requires_two_distinct_exact_names&#91;names0&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_selector_intent.test_between_requires_two_distinct_exact_names&#91;names1&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_selector_intent.test_between_requires_two_distinct_exact_names&#91;names2&#93; | passed | 0.001 |
| tests.unit.frontend.test_edge_selector_intent.test_group_preserves_typed_reference_ownership | passed | 0.002 |
| tests.unit.frontend.test_edge_selector_intent.test_invalid_endpoint_selector | passed | 0.001 |
| tests.unit.frontend.test_enum_binding.test_numeric_enum_is_never_an_automatic_parameter&#91;Enum&#93; | passed | 0.001 |
| tests.unit.frontend.test_enum_binding.test_numeric_enum_is_never_an_automatic_parameter&#91;IntEnum&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_extent_intent&#91;40-None-bounds0&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_extent_intent&#91;-40-None-bounds1&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_extent_intent&#91;40-negative-bounds2&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_extent_intent&#91;40-both-bounds3&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_extent_intent&#91;distance4-None-bounds4&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_preserve_source_and_symmetry | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_explicit_sketch | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;0-None&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;True-None&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;nan-None&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;distance3-None&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;distance4-None&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;distance5-both&#93; | passed | 0.001 |
| tests.unit.frontend.test_extrude.test_invalid_extent&#91;-40-negative&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;additive-linear&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;additive-rectangular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;additive-circular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;additive-path&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;boss-linear&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;boss-rectangular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;boss-circular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;boss-path&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-linear&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-rectangular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-circular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-path&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-linear&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-rectangular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-circular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-path&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-linear&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-rectangular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-circular&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-path&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_legacy_named_direct_and_body_selectors_keep_wire_format | passed | 0.002 |
| tests.unit.frontend.test_generic_pattern_source.test_exact_applied_result_selects_repeated_placed_source | passed | 0.002 |
| tests.unit.frontend.test_generic_pattern_source.test_foreign_placed_operand_rejected_before_registration | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_conflicting_selectors_do_not_register_a_pattern | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_modifier_source_rejects_equal_and_independent_results&#91;fillet&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_modifier_source_rejects_equal_and_independent_results&#91;chamfer&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_modifier_source_rejects_foreign_component&#91;fillet&#93; | passed | 0.001 |
| tests.unit.frontend.test_generic_pattern_source.test_modifier_source_rejects_foreign_component&#91;chamfer&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_composition.test_composed_seat_order_rotation_and_copy | passed | 0.004 |
| tests.unit.frontend.test_hole_composition.test_nonzero_pivot_and_mixed_axis_rotation | passed | 0.001 |
| tests.unit.frontend.test_hole_composition.test_all_hole_options_and_duplicate_application | passed | 0.001 |
| tests.unit.frontend.test_hole_composition.test_unsupported_intents_fail_explicitly | passed | 0.001 |
| tests.unit.frontend.test_hole_copy.test_copy_renews_every_authored_identity_without_application&#91;False&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_copy.test_copy_renews_every_authored_identity_without_application&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_pattern_source.test_composed_hole_is_not_a_native_pattern_source&#91;linear&#93; | passed | 0.002 |
| tests.unit.frontend.test_hole_pattern_source.test_composed_hole_is_not_a_native_pattern_source&#91;rectangular&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_pattern_source.test_composed_hole_is_not_a_native_pattern_source&#91;circular&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_pattern_source.test_composed_hole_is_not_a_native_pattern_source&#91;path&#93; | passed | 0.002 |
| tests.unit.frontend.test_hole_validation.test_invalid_hole_diameter&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_hole_diameter&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_hole_diameter&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_radius_alternatives_and_symbolic_identity | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;Hole-kwargs0&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;Hole-kwargs1&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;Hole-kwargs2&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;CounterboreHole-kwargs3&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;CounterboreHole-kwargs4&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;CountersinkHole-kwargs5&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_invalid_radius_alternatives&#91;ThreadedHole-kwargs6&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_hole_application_after_fillet_preserves_exact_receiver | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_hole_family_is_owned_by_primitives3d | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_extent_contract_across_hole_family&#91;Hole-options0&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_extent_contract_across_hole_family&#91;CounterboreHole-options1&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_extent_contract_across_hole_family&#91;CountersinkHole-options2&#93; | passed | 0.001 |
| tests.unit.frontend.test_hole_validation.test_extent_contract_across_hole_family&#91;ThreadedHole-options3&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_join_between_retains_order_and_original_receiver | passed | 0.002 |
| tests.unit.frontend.test_join_edge_intent.test_old_between_overloads_are_unchanged | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;Base-Base-faces0&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;-Lip-faces1&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91; Base-Lip-faces2&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;Base-Lip-faces3&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;Base-Lip-faces4&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;Base-Lip-faces5&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;Faces.RIGHT-Lip-faces6&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_invalid_scoped_selector_fails&#91;Base-Faces.BACK-faces7&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_join_requires_exact_source_roles&#91;Lip-Base&#93; | passed | 0.002 |
| tests.unit.frontend.test_join_edge_intent.test_join_requires_exact_source_roles&#91;Base-Missing&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_join_requires_exact_source_roles&#91;Other-Lip&#93; | passed | 0.001 |
| tests.unit.frontend.test_join_edge_intent.test_join_rejects_repeated_roles_and_intervening_cut | passed | 0.002 |
| tests.unit.frontend.test_local_path_directions.test_direction_helpers_remain_local | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;empty&#93; | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;blank&#93; | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;none&#93; | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;bool&#93; | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;too-long&#93; | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;min&#93; | passed | 0.001 |
| tests.unit.frontend.test_material_name_bounds.test_material_name_bounds&#91;max&#93; | passed | 0.001 |
| tests.unit.frontend.test_named_references.test_named_collections | passed | 0.002 |
| tests.unit.frontend.test_named_references.test_sketch_extrusion_collections | passed | 0.001 |
| tests.unit.frontend.test_named_references.test_named_selector_ownership_and_wildcards | passed | 0.002 |
| tests.unit.frontend.test_named_references.test_rounded_segments_include_native_fillet_labels | passed | 0.001 |
| tests.unit.frontend.test_named_references.test_named_reference_after_sketch_entity_move | passed | 0.001 |
| tests.unit.frontend.test_named_references.test_invalid_and_ambiguous_named_selectors | passed | 0.003 |
| tests.unit.frontend.test_parameter_expression.test_expression_preserves_named_dependencies | passed | 0.001 |
| tests.unit.frontend.test_parameter_expression.test_explicit_control_flow_and_units | passed | 0.002 |
| tests.unit.frontend.test_parameter_expression.test_explicit_parameter_not_rewrapped | passed | 0.001 |
| tests.unit.frontend.test_parameter_expression.test_num_returns_plain_numbers_without_mutating_expression | passed | 0.001 |
| tests.unit.frontend.test_parameter_expression.test_shared_root_value_binding_preserves_visibility_and_identity | passed | 0.001 |
| tests.unit.frontend.test_parameter_geometry_intent.test_radians_use_canonical_degrees_in_rotation | passed | 0.001 |
| tests.unit.frontend.test_parameter_geometry_intent.test_infer_unit_and_reject_incompatible_unit | passed | 0.001 |
| tests.unit.frontend.test_parameter_geometry_intent.test_distinct_declarations_cannot_alias | passed | 0.001 |
| tests.unit.frontend.test_parameter_geometry_intent.test_symbolic_angle_cannot_be_a_length | passed | 0.001 |
| tests.unit.frontend.test_parameter_geometry_intent.test_symbolic_center_retains_correct_initial_extent | passed | 0.003 |
| tests.unit.frontend.test_parameter_geometry_intent.test_direct_symbolic_rectangle | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_polygon_invalid&#91;kwargs0&#93; | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_polygon_invalid&#91;kwargs1&#93; | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_polygon_invalid&#91;kwargs2&#93; | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_polygon_invalid&#91;kwargs3&#93; | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_shape2d_collection_and_validation | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_bad_radius&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_bad_radius&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_bad_radius&#91;inf&#93; | passed | 0.002 |
| tests.unit.frontend.test_planar_primitives.test_generated_label_collision | passed | 0.001 |
| tests.unit.frontend.test_planar_primitives.test_mixed_inline_names_and_radii | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_placed_plastic_retains_receiver&#91;feature0&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_placed_plastic_retains_receiver&#91;feature1&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_placed_plastic_retains_receiver&#91;feature2&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_placed_plastic_retains_receiver&#91;feature3&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_symbolic_boss_dimension_and_literal_position | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_boss_exact_inner_bottom_intent | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_invalid_plastic_dimensions&#91;Boss-kwargs0-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_invalid_plastic_dimensions&#91;Lip-kwargs1-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_invalid_plastic_dimensions&#91;Rest-kwargs2-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_invalid_plastic_dimensions&#91;SnapFit-kwargs3-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_invalid_plastic_dimensions&#91;SnapFit-kwargs4-INVALID_PLASTIC_FEATURE&#93; | passed | 0.001 |
| tests.unit.frontend.test_plastic.test_invalid_plastic_dimensions&#91;SnapFit-kwargs5-INVALID_PLASTIC_FEATURE&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;empty-request&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;duplicate&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;out-of-range&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;negative&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;boolean-index&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;suppressed&#93; | passed | 0.001 |
| tests.unit.frontend.test_profile_selection_validation.test_invalid_grid_selection&#91;empty-complement&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_sphere_retains_legacy_positional_radius | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_radius_diameter_equivalent_intent | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs0&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs1&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs2&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs3&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs4&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Sphere-kwargs5&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs6&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs7&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs8&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Circle2D-kwargs9&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cylinder-kwargs10&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cylinder-kwargs11&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cylinder-kwargs12&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs13&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs14&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs15&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs16&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_round_size_selection&#91;Cone-kwargs17&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_symbolic_size_conversion_retains_parameter_identity | passed | 0.002 |
| tests.unit.frontend.test_round_dimensions.test_invalid_cone&#91;kwargs0&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_cone&#91;kwargs1&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_cone&#91;kwargs2&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_torus&#91;0-5&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_torus&#91;30-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_torus&#91;5-5&#93; | passed | 0.001 |
| tests.unit.frontend.test_round_dimensions.test_invalid_torus&#91;5-6&#93; | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_base_replaces_sketch_root | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_open_chain_consumption_and_symbolic_identity | passed | 0.003 |
| tests.unit.frontend.test_sheet_metal_frontend.test_open_chain_must_finish_and_remain_open | passed | 0.002 |
| tests.unit.frontend.test_sheet_metal_frontend.test_open_chain_rejects_mixed_entities_and_symbolic_arc_end | passed | 0.002 |
| tests.unit.frontend.test_sheet_metal_frontend.test_fold_line_consumes_exact_sketch_and_sheet_roots | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_fixed_fold_and_flange_preserve_receiver_history | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_fold_rejects_non_sheet_and_unfinished_line | passed | 0.002 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_hem_and_perforation_keep_exact_source | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_path_flange_consumes_owned_chain | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_path_flange_rejects_arc_without_consuming_roots | passed | 0.002 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_public_cut_pattern_fold_keeps_exact_source | passed | 0.002 |
| tests.unit.frontend.test_sheet_metal_frontend.test_ordinary_counterbore_and_hole_on_native_sheet | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_invalid_anchor_keeps_receiver&#91;top&#93; | passed | 0.002 |
| tests.unit.frontend.test_sheet_metal_frontend.test_sheet_invalid_anchor_keeps_receiver&#91;front_top_left&#93; | passed | 0.001 |
| tests.unit.frontend.test_sheet_metal_frontend.test_named_sheet_skin_owner | passed | 0.002 |
| tests.unit.frontend.test_shell.test_shell_preserves_source_and_symbolic_thickness | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_opening&#91;opening0&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_opening&#91;opening1&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_opening&#91;opening2&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_opening&#91;top&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_opening&#91;Faces.INNER_BOTTOM&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_thickness&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_thickness&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_invalid_shell_thickness&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_shell.test_shell_relative_edge_pair_is_explicit | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_axis_values&#91;X-X-positive0-negative0&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_axis_values&#91;Y-Y-positive1-negative1&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_axis_values&#91;Z-Z-positive2-negative2&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_hole_direction&#91;X-expected0&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_hole_direction&#91;Y-expected1&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_hole_direction&#91;Z-expected2&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_primitive_and_pattern_directions&#91;X-expected0&#93; | passed | 0.002 |
| tests.unit.frontend.test_signed_axis.test_signed_primitive_and_pattern_directions&#91;Y-expected1&#93; | passed | 0.002 |
| tests.unit.frontend.test_signed_axis.test_signed_primitive_and_pattern_directions&#91;Z-expected2&#93; | passed | 0.002 |
| tests.unit.frontend.test_signed_axis.test_signed_sketch_pattern_direction&#91;X-expected0&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_sketch_pattern_direction&#91;Y-expected1&#93; | passed | 0.001 |
| tests.unit.frontend.test_signed_axis.test_signed_axis_retains_operation_limits | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_count&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_count&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_count&#91;2.5&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_count&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_count&#91;501&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_wrong_owner_and_closed_scope | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_dimension_mismatch_rejected | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_incompatible_ratio_rejected | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_suppression&#91;indices0&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_suppression&#91;indices1&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_suppression&#91;indices2&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_suppression&#91;indices3&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_linear_direction&#91;Z&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_linear_direction&#91;direction1&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_invalid_linear_direction&#91;direction2&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_rectangular_requires_two_counts | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_old_public_alignment_is_rejected&#91;left&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_old_public_alignment_is_rejected&#91;right&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_old_public_alignment_is_rejected&#91;invalid&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_invalid_initial_count&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_invalid_initial_count&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_invalid_initial_count&#91;0.5&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_invalid_initial_count&#91;2.5&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_invalid_initial_count&#91;501&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_unsupported_context&#91;mixed&#93; | passed | 0.002 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_unsupported_context&#91;selection&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_unsupported_context&#91;unapplied&#93; | passed | 0.001 |
| tests.unit.frontend.test_sketch_pattern_validation.test_automatic_pattern_rejects_unsupported_context&#91;join&#93; | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_invalid_sweep&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_invalid_sweep&#91;360&#93; | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_invalid_sweep&#91;359&#93; | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_collinear_points | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_end_direction | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_major_clockwise_arc | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_width_cannot_collapse_inner_radius | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_degenerate_slots&#91;SlotOverall2D-p00-p10-8&#93; | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_degenerate_slots&#91;SlotCenterToCenter2D-p01-p11-8&#93; | passed | 0.001 |
| tests.unit.frontend.test_slot_intent.test_degenerate_slots&#91;SlotCenterPoint2D-p02-p12-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_wrong_feature_owner | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_empty_feature | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_old_solid_alignment_is_rejected&#91;left&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_old_solid_alignment_is_rejected&#91;right&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_old_solid_alignment_is_rejected&#91;invalid&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_pattern_count_one_does_not_relax_other_cardinality_checks&#91;0&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_pattern_count_one_does_not_relax_other_cardinality_checks&#91;-1&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_pattern_count_one_does_not_relax_other_cardinality_checks&#91;1.5&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_pattern_count_one_does_not_relax_other_cardinality_checks&#91;501&#93; | passed | 0.001 |
| tests.unit.frontend.test_solid_pattern_validation.test_unapplied_unrelated_and_multiply_applied_source_are_rejected | passed | 0.001 |
| tests.unit.frontend.test_surface_placement.test_on_uses_local_bottom_and_surface_offsets | passed | 0.003 |
| tests.unit.frontend.test_surface_placement.test_on_moved_and_rotated_target | passed | 0.001 |
| tests.unit.frontend.test_surface_placement.test_align_preserves_tangents_and_orientation | passed | 0.002 |
| tests.unit.frontend.test_surface_placement.test_align_opposed_normals_and_noop | passed | 0.002 |
| tests.unit.frontend.test_surface_placement.test_invalid_placement_rejected | passed | 0.003 |
| tests.unit.frontend.test_tapered_extrude.test_taper_angular_dependency&#91;False&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_taper_angular_dependency&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_invalid_taper&#91;10-None-90&#93; | passed | 0.002 |
| tests.unit.frontend.test_tapered_extrude.test_invalid_taper&#91;10-None--90&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_invalid_taper&#91;10-None-True&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_invalid_taper&#91;10-None-nan&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_invalid_taper&#91;10-both-5&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_invalid_taper&#91;distance5-None-5&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_taper_length_parameter_is_rejected | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_authored_anchor&#91;bottom-origin0&#93; | passed | 0.002 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_authored_anchor&#91;center-origin1&#93; | passed | 0.002 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_authored_anchor&#91;front_top_right-origin2&#93; | passed | 0.002 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_invalid_dimensions&#91;0-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_invalid_dimensions&#91;20-2&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_invalid_dimensions&#91;5-0&#93; | passed | 0.001 |
| tests.unit.frontend.test_tapered_extrude.test_tapered_box_invalid_dimensions&#91;5-20&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_relative_move_is_immutable&#91;offsets0&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_relative_move_is_immutable&#91;offsets1&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_relative_move_is_immutable&#91;offsets2&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_move_preserves_composition_order | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_invalid_move&#91;inf&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_invalid_move&#91;nan&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_invalid_move&#91;True&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_invalid_move&#91;2&#93; | passed | 0.001 |
| tests.unit.frontend.test_translation_intent.test_invalid_move&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_round_tube_axis_and_parameter_dependencies&#91;X-faces0&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_round_tube_axis_and_parameter_dependencies&#91;Y-faces1&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_round_tube_axis_and_parameter_dependencies&#91;Z-faces2&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_invalid_tube_dimensions&#91;round-wall-limit&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_invalid_tube_dimensions&#91;rect-wall-limit&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_invalid_tube_dimensions&#91;oval-curvature-limit&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_invalid_tube_dimensions&#91;swapped-ellipse-axes&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_invalid_tube_dimensions&#91;circular-ellipse&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_invalid_tube_dimensions&#91;zero-height&#93; | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_oval_keeps_own_origin_and_symbolic_anchor | passed | 0.001 |
| tests.unit.frontend.test_tube_family.test_rect_tube_keeps_box_anchor_and_parameters | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;True-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;True-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;True-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;10-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;10-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;10-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;None-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;None-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;None-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;0-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;0-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;0-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;-1-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;-1-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;-1-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;nan-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;nan-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;nan-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;inf-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;inf-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;inf-2&#93; | passed | 0.002 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;symbolic-zero-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;symbolic-zero-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;symbolic-zero-2&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;symbolic-negative-0&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;symbolic-negative-1&#93; | passed | 0.001 |
| tests.unit.ir.test_box_dimensions.test_invalid_dimensions&#91;symbolic-negative-2&#93; | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_plain_divisor_uses_required_result_role | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_plain_numerator_can_match_known_dimension&#91;mm&#93; | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_plain_numerator_can_match_known_dimension&#91;deg&#93; | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_ratio_can_scale_a_known_length | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_two_ambiguous_quotients_are_not_guessed | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_explicit_incompatible_divisor_is_not_reinterpreted&#91;deg&#93; | passed | 0.001 |
| tests.unit.ir.test_contextual_literal_units.test_explicit_incompatible_divisor_is_not_reinterpreted&#91;&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_drawing_exact_root_identity | passed | 0.002 |
| tests.unit.ir.test_drawing.test_drawing_duplicate_artifact_paths | passed | 0.002 |
| tests.unit.ir.test_drawing.test_invalid_drawing_value&#91;&lt;lambda&gt;0&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_invalid_drawing_value&#91;&lt;lambda&gt;1&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_invalid_drawing_value&#91;&lt;lambda&gt;2&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_invalid_drawing_value&#91;&lt;lambda&gt;3&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_invalid_drawing_value&#91;&lt;lambda&gt;4&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_invalid_drawing_value&#91;&lt;lambda&gt;5&#93; | passed | 0.001 |
| tests.unit.ir.test_drawing.test_drawing_tangent_edge_intent | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;positive-extents0-XY-top-bottom-2-1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;positive-extents0-XZ-front-back-1--1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;positive-extents0-YZ-right-left-0-1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;negative-extents1-XY-top-bottom-2-1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;negative-extents1-XZ-front-back-1--1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;negative-extents1-YZ-right-left-0-1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;both-extents2-XY-top-bottom-2-1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;both-extents2-XZ-front-back-1--1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_standard_plane_caps&#91;both-extents2-YZ-right-left-0-1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_translated_cap_keeps_symbolic_offset | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_side_datum_is_not_frozen_from_initial_profile | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XY-right-point0-normal0&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XY-left-point1-normal1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XY-front-point2-normal2&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XY-back-point3-normal3&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XZ-right-point4-normal4&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XZ-left-point5-normal5&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XZ-bottom-point6-normal6&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;XZ-top-point7-normal7&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;YZ-front-point8-normal8&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;YZ-back-point9-normal9&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;YZ-bottom-point10-normal10&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rectangle_side_datums&#91;YZ-top-point11-normal11&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_other_exact_side_profiles&#91;profile0&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_other_exact_side_profiles&#91;profile1&#93; | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_literal_rotation_preserves_symbolic_datum_origin | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_symbolic_rotation_is_explicitly_unsupported | passed | 0.002 |
| tests.unit.ir.test_extrusion_cap.test_literal_interval_caps | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_joined_datum_is_current_not_historical | passed | 0.001 |
| tests.unit.ir.test_extrusion_cap.test_current_cut_datum_does_not_inherit_the_left_bound | passed | 0.001 |
| tests.unit.ir.test_field_parameter_units.test_new_geometry_declares_its_own_units_and_order | passed | 0.001 |
| tests.unit.ir.test_field_parameter_units.test_shared_nested_object_is_revisited_under_another_role | passed | 0.001 |
| tests.unit.ir.test_field_parameter_units.test_shared_same_role_does_not_duplicate_declarations | passed | 0.001 |
| tests.unit.ir.test_field_parameter_units.test_distinct_equal_named_declarations_are_not_deduplicated | passed | 0.001 |
| tests.unit.ir.test_field_parameter_units.test_geometry_cycle_fails_instead_of_silently_disappearing | passed | 0.002 |
| tests.unit.ir.test_field_parameter_units.test_invalid_metadata_is_not_treated_as_a_length | passed | 0.002 |
| tests.unit.ir.test_hole_options.test_hole_option_applicability_preserves_diagnostic_order&#91;option0-Recess diameter must exceed drill diameter.&#93; | passed | 0.001 |
| tests.unit.ir.test_hole_options.test_hole_option_applicability_preserves_diagnostic_order&#91;option1-Counterbore depth must be less than drill depth.&#93; | passed | 0.001 |
| tests.unit.ir.test_hole_options.test_hole_option_applicability_preserves_diagnostic_order&#91;option2-Recess diameter must exceed drill diameter.&#93; | passed | 0.001 |
| tests.unit.ir.test_hole_options.test_hole_option_applicability_preserves_diagnostic_order&#91;option3-Thread exceeds drill depth.&#93; | passed | 0.001 |
| tests.unit.ir.test_hole_options.test_hole_option_depth_not_limited_by_through_all&#91;option0&#93; | passed | 0.001 |
| tests.unit.ir.test_hole_options.test_hole_option_depth_not_limited_by_through_all&#91;option1&#93; | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_primitive_owns_neutral_support&#91;box&#93; | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_primitive_owns_neutral_support&#91;cylinder-x&#93; | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_primitive_owns_neutral_support&#91;cone&#93; | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_primitive_owns_neutral_support&#91;sphere&#93; | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_primitive_owns_neutral_support&#91;torus&#93; | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_symbolic_support_retains_authored_parameter | passed | 0.001 |
| tests.unit.ir.test_ir_ownership.test_boolean_and_source_operations_own_authored_origins | passed | 0.001 |
| tests.unit.ir.test_parameter_edit_cycle.test_cyclic_batch_rejected_before_backend | passed | 0.002 |
| tests.unit.ir.test_pose.test_compose_keeps_symbolic_child_in_rotated_parent | passed | 0.001 |
| tests.unit.ir.test_pose.test_ordered_move_and_rotate_retain_translation_expression | passed | 0.001 |
| tests.unit.ir.test_pose.test_coefficient_policies_remain_distinct | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_rotated_cylinder_support_is_local&#91;top-point0-normal0&#93; | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_rotated_cylinder_support_is_local&#91;bottom-point1-normal1&#93; | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_rotated_cylinder_support_is_local&#91;right-point2-normal2&#93; | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_rotated_cylinder_support_is_local&#91;left-point3-normal3&#93; | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_rotated_cylinder_support_is_local&#91;front-point4-normal4&#93; | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_rotated_cylinder_support_is_local&#91;back-point5-normal5&#93; | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_symbolic_primitive_datum_retains_literal_inspection_boundary | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_symbolic_sphere_support_preserves_qualified_expression | passed | 0.001 |
| tests.unit.ir.test_primitive_cardinal_datums.test_unsupported_primitive_does_not_infer_support_from_bounds | passed | 0.002 |
| tests.unit.ir.test_receiver_history.test_receiver_spine_excludes_tool_history | passed | 0.002 |
| tests.unit.ir.test_receiver_history.test_equal_and_reused_boolean_tools_require_exact_identity | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_native_applications_use_authored_keys_not_dimensions | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_independent_body_history_stops_at_boundary&#91;copy&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_independent_body_history_stops_at_boundary&#91;mirror&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_independent_body_history_stops_at_boundary&#91;body-pattern&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_placement_retains_two_dependencies_but_stops_receiver_history&#91;attachment&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_placement_retains_two_dependencies_but_stops_receiver_history&#91;alignment&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_feature_pattern_keeps_continuity_without_becoming_seed | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_intersection_is_ancestry_not_an_applied_feature_seed | passed | 0.002 |
| tests.unit.ir.test_receiver_history.test_receiver_walk_rejects_cycles_by_identity | passed | 0.002 |
| tests.unit.ir.test_receiver_history.test_invalid_or_multiple_operation_selectors&#91;selectors0&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_invalid_or_multiple_operation_selectors&#91;selectors1&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_invalid_or_multiple_operation_selectors&#91;selectors2&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_invalid_or_multiple_operation_selectors&#91;selectors3&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_invalid_or_multiple_operation_selectors&#91;selectors4&#93; | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_named_operation_policy_does_not_expand_with_generic_selection | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_operation_identity_is_independent_of_feature_eligibility&#91;fillet&#93; | passed | 0.002 |
| tests.unit.ir.test_receiver_history.test_operation_identity_is_independent_of_feature_eligibility&#91;chamfer&#93; | passed | 0.002 |
| tests.unit.ir.test_receiver_history.test_operation_matches_expose_ambiguous_operand_without_guessing | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_legacy_policy_filters_matches_before_rejecting_ambiguity | passed | 0.001 |
| tests.unit.ir.test_receiver_history.test_dual_role_result_and_operand_remains_ambiguous | passed | 0.001 |
| tests.unit.ir.test_relative_snapshot.test_relative_snapshot_uses_validated_copy_time_history | passed | 0.004 |
| tests.unit.ir.test_relative_snapshot.test_relative_snapshot_rejects_equal_named_distinct_parameter | passed | 0.004 |
| tests.unit.ir.test_relative_snapshot.test_relative_snapshot_rejects_forged_orientation | passed | 0.005 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rule_parameter_roles_and_identity | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rule_rejects_invalid_k_factor&#91;0&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rule_rejects_invalid_k_factor&#91;1&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rule_rejects_invalid_k_factor&#91;-0.5&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rule_rejects_invalid_k_factor&#91;True&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rule_rejects_invalid_k_factor&#91;nan&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_base_rejects_unqualified_sketch&#91;blank0&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_base_rejects_unqualified_sketch&#91;blank1&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_base_rejects_unqualified_sketch&#91;blank2&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_base_rejects_unqualified_sketch&#91;blank3&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_continuation_angle_and_height_units | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_fold_invalid_angle&#91;0&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_fold_invalid_angle&#91;180&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_fold_invalid_angle&#91;-180&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_fold_invalid_angle&#91;True&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_fold_invalid_angle&#91;nan&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_edge_flange_requires_fixed_xyz&#91;edges0&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_edge_flange_requires_fixed_xyz&#91;edges1&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_edge_flange_requires_fixed_xyz&#91;edges2&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_additional_continuations_keep_scalar_roles | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_path_rejects_closed_profile | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_perforate_rejects_invalid_pattern&#91;hex&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_perforate_rejects_invalid_pattern&#91;&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_perforate_rejects_invalid_pattern&#91;None&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_cardinal_edge_intent | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rejects_unqualified_edge_kinds&#91;edges0&#93; | passed | 0.002 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rejects_unqualified_edge_kinds&#91;edges1&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rejects_unqualified_edge_kinds&#91;edges2&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_rejects_unqualified_edge_kinds&#91;edges3&#93; | passed | 0.001 |
| tests.unit.ir.test_sheet_metal_ir.test_sheet_path_flange_identity_does_not_imply_pattern_eligibility | passed | 0.001 |
| tests.unit.ir.test_sketch_explicit_frame.test_explicit_frame_euler_order&#91;xy&#93; | passed | 0.001 |
| tests.unit.ir.test_sketch_explicit_frame.test_explicit_frame_euler_order&#91;xz&#93; | passed | 0.001 |
| tests.unit.ir.test_sketch_explicit_frame.test_explicit_frame_euler_order&#91;yz&#93; | passed | 0.001 |
| tests.unit.shared.test_rotation_matrices.test_matrix_fixes_moved_pivot | passed | 0.001 |
| tests.unit.shared.test_rotation_matrices.test_ordered_xyz_matrix | passed | 0.001 |
| tests.unit.shared.test_standard_plane_frames.test_standard_plane_basis&#91;XY-u0-v0-normal0&#93; | passed | 0.001 |
| tests.unit.shared.test_standard_plane_frames.test_standard_plane_basis&#91;XZ-u1-v1-normal1&#93; | passed | 0.001 |
| tests.unit.shared.test_standard_plane_frames.test_standard_plane_basis&#91;YZ-u2-v2-normal2&#93; | passed | 0.001 |
| tests.unit.test_assembly.test_named_context_contains_independent_occurrences | passed | 0.003 |
| tests.unit.test_assembly.test_addition_selects_members_without_spurious_native_groups | passed | 0.004 |
| tests.unit.test_assembly.test_decorated_assembly_root_binds_only_parent_dimensions | passed | 0.003 |
| tests.unit.test_assembly.test_named_subassembly_remains_nested_and_linked | passed | 0.004 |
| tests.unit.test_assembly.test_invalid_assembly_compositions&#91;a = Board(); model = a + a-DUPLICATE_ASSEMBLY_MEMBER&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_invalid_assembly_compositions&#91;model = Board() + Box(1, 2, 3)-INVALID_ASSEMBLY_MEMBER&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_invalid_assembly_compositions&#91;with Assembly("Bad"):\n    Box(1, 2, 3)-INVALID_ASSEMBLY_MEMBER&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_invalid_assembly_compositions&#91;a = Board(); b = a.copy(); model = b + Board()-INVALID_OCCURRENCE_SOURCE&#93; | passed | 0.003 |
| tests.unit.test_assembly.test_invalid_assembly_compositions&#91;model = (Board() + Board()).at(x=10)-UNNAMED_ASSEMBLY&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_invalid_assembly_compositions&#91;@assembly\nclass Bad:\n    def build(self):\n        a = Board()\n        Board()\n        return a\nmodel = Bad()-INVALID_ASSEMBLY_BUILD&#93; | passed | 0.003 |
| tests.unit.test_assembly.test_imported_assembly_roots_share_native_parameter_binding&#91;from imported_component_geometry import ImportedStaticFrame\nmodel = ImportedStaticFrame()&#93; | passed | 0.007 |
| tests.unit.test_assembly.test_imported_assembly_roots_share_native_parameter_binding&#91;from imported_component_geometry import ImportedStaticFrame as Frame\nmodel = Frame()&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_imported_assembly_roots_share_native_parameter_binding&#91;import imported_component_geometry as geometry\nmodel = geometry.ImportedStaticFrame()&#93; | passed | 0.003 |
| tests.unit.test_assembly.test_symbolic_relative_alignment_keeps_semantic_paths | passed | 0.007 |
| tests.unit.test_assembly.test_literal_alignment_preserves_tangential_pose | passed | 0.005 |
| tests.unit.test_assembly.test_on_side_mates_frames_with_local_offsets | passed | 0.005 |
| tests.unit.test_assembly.test_invalid_relative_placement_does_not_guess&#91;part.align(base.datum(Anchor.RIGHT), part.datum(Anchor.BOTTOM))&#93; | passed | 0.006 |
| tests.unit.test_assembly.test_invalid_relative_placement_does_not_guess&#91;part.align(base.datum(Anchor.TOP), base.datum(Anchor.BOTTOM))&#93; | passed | 0.003 |
| tests.unit.test_assembly.test_invalid_relative_placement_does_not_guess&#91;part.datum(Anchor.CENTER)&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_invalid_relative_placement_does_not_guess&#91;part.datum(Anchor.TOP, body='Missing')&#93; | passed | 0.002 |
| tests.unit.test_assembly.test_invalid_relative_placement_does_not_guess&#91;part.on(base.datum(Anchor.TOP)); model = part&#93; | passed | 0.004 |
| tests.unit.test_assembly.test_multibody_datum_requires_explicit_local_body_name | passed | 0.003 |
| tests.unit.test_assembly.test_selected_assembly_preserves_authoring_not_selection_order | passed | 0.004 |
| tests.unit.test_boolean.test_composite_preserves_order | passed | 0.001 |
| tests.unit.test_boolean.test_invalid_operand_and_direct_ir | passed | 0.002 |
| tests.unit.test_boolean.test_ordered_cut_and_intersection | passed | 0.001 |
| tests.unit.test_boolean.test_common_body_identity_in_fresh_process | passed | 0.427 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A"):\n    pass&#93; | passed | 0.003 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A") as c:\n    Box(1, 2, 3)\nwith c:\n    Box(1, 2, 3)&#93; | passed | 0.003 |
| tests.unit.test_component.test_invalid_component_context&#91;a = Box(1, 2, 3)\nwith Component("A"):\n    a.move(x=3)&#93; | passed | 0.003 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A"):\n    a = Box(1, 2, 3)\na.move(x=3)&#93; | passed | 0.003 |
| tests.unit.test_component.test_invalid_component_context&#91;a = Box(1, 2, 3)\nwith Component("A"):\n    Box(1, 2, 3).on(a.top)&#93; | passed | 0.003 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A"):\n    Rectangle2D(1, 2)&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component(""):\n    Box(1, 2, 3)&#93; | passed | 0.002 |
| tests.unit.test_component.test_invalid_component_context&#91;with Component("A") as c:\n    Box(1, 2, 3)\nBox(1, 2, 3) + c&#93; | passed | 0.003 |
| tests.unit.test_component.test_failed_scope_restores_root | passed | 0.003 |
| tests.unit.test_component.test_explicit_component_selection | passed | 0.003 |
| tests.unit.test_component_decorator.test_declaration_does_not_author_geometry | passed | 0.003 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;return 123&#93; | passed | 0.003 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;return foreign&#93; | passed | 0.003 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;a = Box(1, 2, 3); Box(2, 3, 4); return a&#93; | passed | 0.003 |
| tests.unit.test_component_decorator.test_invalid_build_restores_root&#91;pass&#93; | passed | 0.003 |
| tests.unit.test_component_decorator.test_failed_build_restores_root | passed | 0.003 |
| tests.unit.test_component_enum.test_enum_selects_only_reachable_feature&#91;CornerBracket()-fillet&#93; | passed | 0.003 |
| tests.unit.test_component_enum.test_enum_selects_only_reachable_feature&#91;CornerBracket(CornerType.CHAMFER)-chamfer&#93; | passed | 0.003 |
| tests.unit.test_component_enum.test_enum_selects_only_reachable_feature&#91;CornerBracket(inner_corner_type=CornerType.SHARP)-None&#93; | passed | 0.003 |
| tests.unit.test_component_enum.test_numeric_members_in_inherited_fields_and_nested_calls&#91;Enum&#93; | passed | 0.005 |
| tests.unit.test_component_enum.test_numeric_members_in_inherited_fields_and_nested_calls&#91;IntEnum&#93; | passed | 0.005 |
| tests.unit.test_component_enum.test_explicit_constructor_preserves_enum_identity | passed | 0.003 |
| tests.unit.test_component_parameters.test_explicit_constructor_root | passed | 0.004 |
| tests.unit.test_component_parameters.test_inherited_fields_and_fixed_constants | passed | 0.003 |
| tests.unit.test_component_parameters.test_ordinary_component_calls_keep_fixed_defaults | passed | 0.004 |
| tests.unit.test_component_parameters.test_parent_and_local_identity | passed | 0.006 |
| tests.unit.test_component_parameters.test_component_root_diagnostics | passed | 0.004 |
| tests.unit.test_component_parameters.test_invalid_fields&#91;Plate(80, width_mm=70)&#93; | passed | 0.004 |
| tests.unit.test_component_parameters.test_invalid_fields&#91;Plate(other=70)&#93; | passed | 0.003 |
| tests.unit.test_component_parameters.test_distinct_local_parameters_cannot_share_name | passed | 0.004 |
| tests.unit.test_component_parameters.test_root_preserves_passed_parameter_identity | passed | 0.003 |
| tests.unit.test_component_parameters.test_nested_constructor_inputs_remain_ordinary | passed | 0.003 |
| tests.unit.test_composite_reference.test_composite_join_preserves_exact_symbolic_support | passed | 0.004 |
| tests.unit.test_composite_reference.test_local_top_projects_actual_plane_points_and_explicit_face_stays_strict | passed | 0.001 |
| tests.unit.test_composite_reference.test_composite_top_fails_closed&#91;None-FACE_PICK_UNAVAILABLE&#93; | passed | 0.001 |
| tests.unit.test_composite_reference.test_composite_top_fails_closed&#91;point1-AMBIGUOUS_FACE&#93; | passed | 0.001 |
| tests.unit.test_composite_reference.test_composite_attachment_never_falls_back_to_numeric_geometry | passed | 0.004 |
| tests.unit.test_construction_plane.test_explicit_origin_and_rotation | passed | 0.001 |
| tests.unit.test_construction_plane.test_legacy_negative_offset&#91;XY-expected0&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_legacy_negative_offset&#91;XZ-expected1&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_legacy_negative_offset&#91;YZ-expected2&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_invalid_explicit_frame&#91;kwargs0&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_invalid_explicit_frame&#91;kwargs1&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_invalid_explicit_frame&#91;kwargs2&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_invalid_explicit_frame&#91;kwargs3&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_invalid_explicit_frame&#91;kwargs4&#93; | passed | 0.001 |
| tests.unit.test_construction_plane.test_invalid_explicit_frame&#91;kwargs5&#93; | passed | 0.001 |
| tests.unit.test_contour.test_names_and_movement | passed | 0.001 |
| tests.unit.test_contour.test_one_native_draw_command&#91;4&#93; | passed | 0.001 |
| tests.unit.test_contour.test_one_native_draw_command&#91;20&#93; | passed | 0.001 |
| tests.unit.test_contour.test_one_native_draw_command&#91;100&#93; | passed | 0.005 |
| tests.unit.test_contour.test_one_native_draw_command&#91;1000&#93; | passed | 0.067 |
| tests.unit.test_contour.test_invalid_vertices&#91;points0&#93; | passed | 0.001 |
| tests.unit.test_contour.test_invalid_vertices&#91;points1&#93; | passed | 0.001 |
| tests.unit.test_contour.test_invalid_vertices&#91;points2&#93; | passed | 0.001 |
| tests.unit.test_contour.test_invalid_vertices&#91;points3&#93; | passed | 0.001 |
| tests.unit.test_contour.test_duplicate_explicit_names | passed | 0.001 |
| tests.unit.test_contour.test_unnamed_vertices_and_edges | passed | 0.001 |
| tests.unit.test_contour.test_inline_vertex_name_collision | passed | 0.001 |
| tests.unit.test_curved_primitives.test_neutral_primitives | passed | 0.001 |
| tests.unit.test_curved_primitives.test_vector_direction_scaling&#91;1e-300&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_vector_direction_scaling&#91;1.0&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_vector_direction_scaling&#91;1e+300&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;True&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;1&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;None&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;inf&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;nan&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_vector&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;axis0&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;x&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;bad&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;axis3&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_axis&#91;None&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;0&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;-1&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;True&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;None&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;10&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;inf&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_invalid_primitive_dimensions&#91;nan&#93; | passed | 0.001 |
| tests.unit.test_curved_primitives.test_diagonal_cylinder_center_and_direction | passed | 0.001 |
| tests.unit.test_direct_pattern_sources.test_exact_hole_not_geometrically_equal_new_operand | passed | 0.003 |
| tests.unit.test_direct_pattern_sources.test_earlier_cut_not_last_operation_and_explicit_cut_result | passed | 0.005 |
| tests.unit.test_direct_pattern_sources.test_attached_through_all_extrude_is_applied_operation_not_tool_body | passed | 0.002 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;linear&#93; | passed | 0.002 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;rectangular&#93; | passed | 0.002 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;circular&#93; | passed | 0.002 |
| tests.unit.test_direct_pattern_sources.test_all_patterns_accept_same_applied_source&#91;path&#93; | passed | 0.003 |
| tests.unit.test_direct_pattern_sources.test_model_authoring_csg_root_does_not_require_model_variable | passed | 0.006 |
| tests.unit.test_edge_modifiers.test_select_edges_excludes_seams_and_includes_hole_rim | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_group_selection_with_curved_adjacency | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_unqualified_native_flip_is_rejected_before_geometry_plan | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_group_selects_union_without_dropping_invalid_member | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_tangent_chain_intent_and_native_command&#91;False-fillet&#93; | passed | 0.002 |
| tests.unit.test_edge_modifiers.test_tangent_chain_intent_and_native_command&#91;False-chamfer&#93; | passed | 0.001 |
| tests.unit.test_edge_modifiers.test_tangent_chain_intent_and_native_command&#91;True-fillet&#93; | passed | 0.002 |
| tests.unit.test_edge_modifiers.test_tangent_chain_intent_and_native_command&#91;True-chamfer&#93; | passed | 0.001 |
| tests.unit.test_edges_between.test_between_preserves_named_intent_and_reuses_vertex_binding&#91;names0-b&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_between_preserves_named_intent_and_reuses_vertex_binding&#91;names1-b&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_between_preserves_named_intent_and_reuses_vertex_binding&#91;names2-a&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_between_requires_actual_authored_adjacency&#91;names0&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_between_requires_actual_authored_adjacency&#91;names1&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_between_requires_actual_authored_adjacency&#91;names2&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_between_does_not_invent_removed_rounded_vertex | passed | 0.002 |
| tests.unit.test_edges_between.test_endpoint_matches_shared_vertex&#91;selector0-pair0-a&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_endpoint_matches_shared_vertex&#91;selector1-pair1-b&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_endpoint_matches_shared_vertex&#91;selector2-pair2-a&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_endpoint_matches_shared_vertex&#91;selector3-pair3-c&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_endpoint_composition_retains_members_and_deduplicates_provenance | passed | 0.002 |
| tests.unit.test_edges_between.test_missing_endpoint_is_not_guessed&#91;selector0&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_missing_endpoint_is_not_guessed&#91;selector1&#93; | passed | 0.002 |
| tests.unit.test_edges_between.test_endpoint_does_not_invent_removed_rounded_vertex | passed | 0.002 |
| tests.unit.test_edges_between.test_reversed_segment_traversal | passed | 0.003 |
| tests.unit.test_edges_between.test_arc_endpoint_retains_sharp_vertex | passed | 0.003 |
| tests.unit.test_edges_between.test_between_operation_and_profile_keeps_exact_receiver_provenance&#91;names0&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_between_operation_and_profile_keeps_exact_receiver_provenance&#91;names1&#93; | passed | 0.003 |
| tests.unit.test_edges_between.test_between_two_named_operations_and_reject_collision | passed | 0.006 |
| tests.unit.test_embedded_connector.test_embedded_box_uses_shared_backend_and_observed_identity | passed | 0.003 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;not JSON-BACKEND_INVALID_RESPONSE&#93; | passed | 0.003 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;&#91;&#93;-BACKEND_INVALID_RESPONSE&#93; | passed | 0.002 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;{"error":"rejected"}-BACKEND_COMMAND_FAILED&#93; | passed | 0.002 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;{"error":{"code":17,"message":"rejected"}}-BACKEND_COMMAND_FAILED&#93; | passed | 0.003 |
| tests.unit.test_embedded_connector.test_embedded_failures_preserve_diagnostics&#91;{"created_bodies":&#91;&#93;,"changed_bodies":&#91;&#93;,"removed_bodies":&#91;&#93;,"bodies":&#91;&#93;}-BACKEND_INVALID_RESPONSE&#93; | passed | 0.002 |
| tests.unit.test_embedded_connector.test_permission_denial_and_guest_scope | passed | 0.001 |
| tests.unit.test_embedded_connector.test_embedded_backend_import_and_execute_without_os_adapters | passed | 0.558 |
| tests.unit.test_embedded_connector.test_timeline_inspection_preserves_nullable_feature_diagnostics | passed | 0.001 |
| tests.unit.test_face_extrusion.test_explicit_through_subtraction | passed | 0.004 |
| tests.unit.test_face_extrusion.test_through_requires_cardinal_support_and_no_other_extent | passed | 0.003 |
| tests.unit.test_face_extrusion.test_cardinal_datum_cut_preserves_ir_owner_and_native_plan&#91;top-1&#93; | passed | 0.002 |
| tests.unit.test_face_extrusion.test_cardinal_datum_cut_preserves_ir_owner_and_native_plan&#91;bottom--1&#93; | passed | 0.002 |
| tests.unit.test_face_extrusion.test_translated_parametric_datum_has_authored_origin | passed | 0.002 |
| tests.unit.test_face_extrusion.test_unqualified_moved_literal_support_is_not_frozen | passed | 0.002 |
| tests.unit.test_face_extrusion.test_cardinal_datum_refuses_mismatched_native_plane_and_frame | passed | 0.003 |
| tests.unit.test_faces.test_face_is_neutral_and_does_not_consume_root | passed | 0.002 |
| tests.unit.test_faces.test_native_pick_is_not_centroid | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces0-FACE_NOT_FOUND&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces1-FACE_NOT_FOUND&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces2-AMBIGUOUS_FACE&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces3-FACE_PICK_UNAVAILABLE&#93; | passed | 0.001 |
| tests.unit.test_faces.test_face_resolution_failures&#91;faces4-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_faces.test_native_body_identity_required | passed | 0.001 |
| tests.unit.test_faces.test_local_hole_selection_uses_actual_modified_receiver | passed | 0.001 |
| tests.unit.test_faces.test_local_cylinder_axis_is_not_component_top | passed | 0.001 |
| tests.unit.test_faces.test_unqualified_composite_reference_is_backend_failure | passed | 0.001 |
| tests.unit.test_imported_component_root.test_imported_component_root_parameters&#91;model = Part()&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_component_root_parameters&#91;model: object = Part()&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_component_root_parameters&#91;model = Part().with_material(PETG).with_appearance('#112233')&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_component_root_parameters&#91;model = Part().with_appearance('#112233').with_material(PETG)&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_root_matches_local_root | passed | 0.004 |
| tests.unit.test_imported_component_root.test_imported_root_only_evaluates_argument_once | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_root_does_not_bind_child_defaults | passed | 0.002 |
| tests.unit.test_imported_component_root.test_plain_imported_helper_remains_unbound | passed | 0.002 |
| tests.unit.test_imported_component_root.test_imported_root_rebinding_is_rejected&#91;model = ImportedPart()\n&#93; | passed | 0.002 |
| tests.unit.test_imported_component_root.test_imported_root_rebinding_is_rejected&#91;ImportedPart = None\n&#93; | passed | 0.002 |
| tests.unit.test_imported_component_root.test_imported_function_root_parameters&#91;from imported_component_geometry import imported_box\nmodel = imported_box()&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_function_root_parameters&#91;from imported_component_geometry import imported_box as part\nmodel = part()&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_function_root_parameters&#91;import imported_component_geometry as geometry\nmodel = geometry.imported_box()&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_function_root_parameters&#91;import imported_component_geometry\nmodel = imported_component_geometry.imported_box().with_appearance('#112233')&#93; | passed | 0.003 |
| tests.unit.test_imported_component_root.test_qualified_component_root_parameters | passed | 0.002 |
| tests.unit.test_imported_component_root.test_imported_function_helper_is_not_a_root | passed | 0.002 |
| tests.unit.test_imported_component_root.test_forge_primitive_function_is_not_a_model_signature | passed | 0.003 |
| tests.unit.test_imported_component_root.test_imported_function_root_preserves_symbolic_argument | passed | 0.002 |
| tests.unit.test_imported_component_root.test_imported_function_root_rebinding_is_rejected&#91;from imported_component_geometry import imported_box\nmodel = imported_box()\nmodel = imported_box()\n&#93; | passed | 0.002 |
| tests.unit.test_imported_component_root.test_imported_function_root_rebinding_is_rejected&#91;import imported_component_geometry as geometry\nmodel = geometry.imported_box()\ngeometry = None\n&#93; | passed | 0.002 |
| tests.unit.test_loft.test_loft_consumes_both_roots_and_preserves_symbolic_sections | passed | 0.002 |
| tests.unit.test_loft.test_direct_loft_binds_exact_receiver&#91;join&#93; | passed | 0.002 |
| tests.unit.test_loft.test_direct_loft_binds_exact_receiver&#91;cut&#93; | passed | 0.002 |
| tests.unit.test_loft.test_loft_rejects_ambiguous_sections | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_preflight_retains_exact_source_chain_and_scalar | passed | 0.002 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model0&#93; | passed | 0.002 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model1&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model2&#93; | passed | 0.002 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model3&#93; | passed | 0.002 |
| tests.unit.test_mitcad_adapter.test_unsupported_preflight_does_not_mutate_native_document&#91;model4&#93; | passed | 0.002 |
| tests.unit.test_mitcad_adapter.test_actual_face_aliases_use_shared_ambiguity_policy | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_mitcad_tool_payload_validation&#91;payload0-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_mitcad_tool_payload_validation&#91;payload1-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_mitcad_adapter.test_mitcad_tool_payload_validation&#91;payload2-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_named_operations.test_operation_labels_and_plan_bind_exact_receiver | passed | 0.002 |
| tests.unit.test_named_operations.test_invalid_operation_name&#91;&#93; | passed | 0.001 |
| tests.unit.test_named_operations.test_invalid_operation_name&#91; &#93; | passed | 0.001 |
| tests.unit.test_named_operations.test_invalid_operation_name&#91; padded&#93; | passed | 0.001 |
| tests.unit.test_named_operations.test_invalid_operation_name&#91;5&#93; | passed | 0.001 |
| tests.unit.test_named_operations.test_wrong_history_and_duplicate_labels_fail_before_backend | passed | 0.003 |
| tests.unit.test_named_operations.test_generated_operation_edges_are_current_not_cached_indices | passed | 0.001 |
| tests.unit.test_named_operations.test_operation_filter_requires_each_face_and_exact_lineage | passed | 0.001 |
| tests.unit.test_named_operations.test_profile_face_from_two_exact_cap_observations | passed | 0.002 |
| tests.unit.test_named_operations.test_provenance_pair_selects_actual_shared_edges_and_rejects_stale_faces | passed | 0.002 |
| tests.unit.test_named_operations.test_named_profile_single_extent_preserves_solid_contract&#91;both-expected0&#93; | passed | 0.002 |
| tests.unit.test_named_operations.test_named_profile_single_extent_preserves_solid_contract&#91;top-expected1&#93; | passed | 0.002 |
| tests.unit.test_named_operations.test_named_profile_single_extent_preserves_solid_contract&#91;bottom-expected2&#93; | passed | 0.002 |
| tests.unit.test_nested_components.test_nested_named_decorator_and_lookup | passed | 0.001 |
| tests.unit.test_nested_components.test_three_levels_and_assembly_only | passed | 0.001 |
| tests.unit.test_nested_components.test_duplicate_explicit_labels | passed | 0.002 |
| tests.unit.test_nested_components.test_ambiguous_unnamed_children | passed | 0.001 |
| tests.unit.test_nested_components.test_reserved_constructor_name | passed | 0.001 |
| tests.unit.test_nested_components.test_escaped_child&#91;child.move(x=5)&#93; | passed | 0.003 |
| tests.unit.test_nested_components.test_escaped_child&#91;child.copy()&#93; | passed | 0.003 |
| tests.unit.test_nested_components.test_escaped_child&#91;model = child&#93; | passed | 0.003 |
| tests.unit.test_occurrence.test_linked_identity | passed | 0.001 |
| tests.unit.test_occurrence.test_equal_definitions_not_deduplicated | passed | 0.001 |
| tests.unit.test_occurrence.test_incomplete_and_unresolved_source | passed | 0.001 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;with Component('Other'):\\n    part.copy()&#93; | passed | 0.003 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;with Sketch():\\n    part.copy()&#93; | passed | 0.003 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;model = part.copy()&#93; | passed | 0.003 |
| tests.unit.test_occurrence.test_invalid_copy_context&#91;Box(1, 2, 3) + part.copy()&#93; | passed | 0.003 |
| tests.unit.test_parameter_sketch_move.test_parametric_sketch_entity_move | passed | 0.001 |
| tests.unit.test_parameter_sketch_move.test_independent_rectangle_move_retains_corner_dependency | passed | 0.001 |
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
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;cylinder_x-back&#93; | passed | 0.002 |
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
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_bottom_left&#93; | passed | 0.002 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_bottom_right&#93; | passed | 0.002 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_top_left&#93; | passed | 0.002 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-front_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_bottom&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_bottom_left&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_bottom_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_top&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_top_left&#93; | passed | 0.002 |
| tests.unit.test_parametric_placement.test_primitive_symbolic_anchor_matrix&#91;diagonal-back_top_right&#93; | passed | 0.001 |
| tests.unit.test_parametric_placement.test_symbolic_reference_orientation_does_not_read_numeric_bounds | passed | 0.002 |
| tests.unit.test_parametric_placement.test_numeric_only_relative_placement_reports_backend_limitation | passed | 0.002 |
| tests.unit.test_parametric_sketch.test_script_retains_planar_dimensions_and_extrusion | passed | 0.004 |
| tests.unit.test_parametric_sketch.test_symbolic_extrusion_direction&#91;None-positive&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_extrusion_direction&#91;both-symmetric&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_extrusion_direction&#91;negative-negative&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_contour_coordinates_and_radius&#91;polygon&#93; | passed | 0.001 |
| tests.unit.test_parametric_sketch.test_symbolic_contour_coordinates_and_radius&#91;path&#93; | passed | 0.001 |
| tests.unit.test_path.test_equivalent_absolute_relative_and_polygon | passed | 0.002 |
| tests.unit.test_path.test_arc_names_and_batched_straight_runs | passed | 0.001 |
| tests.unit.test_path.test_absolute_arc_matches_relative | passed | 0.001 |
| tests.unit.test_path.test_invalid_path&#91;elements0&#93; | passed | 0.001 |
| tests.unit.test_path.test_invalid_path&#91;elements1&#93; | passed | 0.001 |
| tests.unit.test_path.test_invalid_path&#91;elements2&#93; | passed | 0.001 |
| tests.unit.test_path.test_invalid_path&#91;elements3&#93; | passed | 0.001 |
| tests.unit.test_path.test_symbolic_coincident_closure_preserves_exact_parameter_identity | passed | 0.002 |
| tests.unit.test_path.test_symbolic_explicit_closure_accepts_same_declaration | passed | 0.001 |
| tests.unit.test_placement.test_pose_order_and_absolute_position | passed | 0.001 |
| tests.unit.test_placement.test_explicit_component_selection | passed | 0.004 |
| tests.unit.test_placement.test_invalid_placement&#91;part.move(x=float('inf'))&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement&#91;part.rotate(z=True)&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement&#91;part.at(rotation=(0, 1))&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement&#91;with Component('Other'):\\n    part.move(x=5)&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement&#91;with Sketch():\\n    part.rotate(z=90)&#93; | passed | 0.003 |
| tests.unit.test_placement.test_outside_scope_and_forward_target | passed | 0.001 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;X-part&#93; | passed | 0.008 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;X-copy&#93; | passed | 0.008 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Y-part&#93; | passed | 0.008 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Y-copy&#93; | passed | 0.008 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Z-part&#93; | passed | 0.008 |
| tests.unit.test_placement.test_equivalent_placement_rotation_forms&#91;Z-copy&#93; | passed | 0.008 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;angle=45-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;angle=45-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, 45, x=0-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, 45, x=0-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;axis=Axis.Z, angle=45, z=0-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;axis=Axis.Z, angle=45, z=0-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;45, 0-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;45, 0-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;'Z', 45-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;'Z', 45-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, True-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;Axis.Z, True-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;z=float('nan')-part&#93; | passed | 0.003 |
| tests.unit.test_placement.test_invalid_placement_rotation_forms&#91;z=float('nan')-copy&#93; | passed | 0.003 |
| tests.unit.test_placement.test_symbolic_occurrence_position_intent | passed | 0.001 |
| tests.unit.test_profile_ir_ownership.test_profile_owners_preserve_identity_and_serialization | passed | 0.001 |
| tests.unit.test_profile_ir_ownership.test_target_dependent_primitive_keeps_receiver_and_type_identity | passed | 0.001 |
| tests.unit.test_profile_selection.test_point_selection | passed | 0.001 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points0&#93; | passed | 0.001 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points1&#93; | passed | 0.001 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points2&#93; | passed | 0.001 |
| tests.unit.test_profile_selection.test_invalid_points&#91;points3&#93; | passed | 0.001 |
| tests.unit.test_profile_selection.test_pattern_subset_and_complement | passed | 0.001 |
| tests.unit.test_profile_selection.test_other_sketch_is_rejected | passed | 0.001 |
| tests.unit.test_profiles.test_independent_planar_values_and_operators | passed | 0.001 |
| tests.unit.test_profiles.test_independent_move_returns_new_value | passed | 0.001 |
| tests.unit.test_profiles.test_boolean_is_not_contour_collection | passed | 0.001 |
| tests.unit.test_profiles.test_reject_mixed_dimensions | passed | 0.001 |
| tests.unit.test_profiles.test_load_profile_expression | passed | 0.003 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_immutable_symbolic_frame | passed | 0.008 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_diagonal_mirror_origin&#91;45-expected0&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_diagonal_mirror_origin&#91;-45-expected1&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_diagonal_mirror_origin&#91;0-expected2&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_invalid_reusable_plane_value&#91;True&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_invalid_reusable_plane_value&#91;nan&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_invalid_reusable_plane_value&#91;inf&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_invalid_reusable_plane_value&#91;angle&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_rejects_duplicate_frame&#91;kwargs0&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_rejects_duplicate_frame&#91;kwargs1&#93; | passed | 0.001 |
| tests.unit.test_reusable_construction_plane.test_reusable_plane_rejects_duplicate_frame&#91;kwargs2&#93; | passed | 0.001 |
| tests.unit.test_revolve.test_shifted_symbolic_revolve_preserves_units_and_roots | passed | 0.002 |
| tests.unit.test_revolve.test_revolve_rejects_non_coplanar_and_ambiguous_intent | passed | 0.001 |
| tests.unit.test_revolve.test_direct_revolve_pattern_plans_one_applied_feature&#91;False&#93; | passed | 0.003 |
| tests.unit.test_revolve.test_direct_revolve_pattern_plans_one_applied_feature&#91;True&#93; | passed | 0.003 |
| tests.unit.test_revolve.test_legacy_revolve_history_indices_follow_cuts_before_joins | passed | 0.002 |
| tests.unit.test_shape_patterns.test_grid_plane_and_count | passed | 0.002 |
| tests.unit.test_shape_patterns.test_named_cut_is_distinct_from_body | passed | 0.002 |
| tests.unit.test_shape_patterns.test_terminal_body_pattern | passed | 0.002 |
| tests.unit.test_shape_patterns.test_solid_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | passed | 0.003 |
| tests.unit.test_shape_patterns.test_solid_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | passed | 0.003 |
| tests.unit.test_shape_patterns.test_solid_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | passed | 0.003 |
| tests.unit.test_shape_patterns.test_one_original_retains_exact_applied_pattern&#91;False-linear&#93; | passed | 0.002 |
| tests.unit.test_shape_patterns.test_one_original_retains_exact_applied_pattern&#91;False-rectangular&#93; | passed | 0.002 |
| tests.unit.test_shape_patterns.test_one_original_retains_exact_applied_pattern&#91;True-linear&#93; | passed | 0.002 |
| tests.unit.test_shape_patterns.test_one_original_retains_exact_applied_pattern&#91;True-rectangular&#93; | passed | 0.002 |
| tests.unit.test_sketch_context.test_sketch_collects_each_entity_once | passed | 0.002 |
| tests.unit.test_sketch_context.test_context_restored_on_error | passed | 0.002 |
| tests.unit.test_sketch_context.test_invalid_entity_does_not_register | passed | 0.001 |
| tests.unit.test_sketch_context.test_loader_accepts_sketch | passed | 0.003 |
| tests.unit.test_sketch_patterns.test_typed_grid_and_derived_count | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_circular_and_mirror_chain_retains_source | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_grid_binding_uses_observed_positions_not_return_order | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_rectangular_pairs_and_shared_spacing | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_linear_vector_and_local_direction | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | passed | 0.001 |
| tests.unit.test_sketch_patterns.test_automatic_pattern_binds_exclusive_cut | passed | 0.002 |
| tests.unit.test_text2d.test_symbolic_text_intent | passed | 0.002 |
| tests.unit.test_text2d.test_invalid_text&#91;&#93; | passed | 0.001 |
| tests.unit.test_text2d.test_invalid_text&#91; &#93; | passed | 0.001 |
| tests.unit.test_text2d.test_invalid_text&#91;I\nO&#93; | passed | 0.001 |
| tests.unit.test_text2d.test_invalid_text&#91;\xe9&#93; | passed | 0.001 |
| tests.unit.test_text2d.test_standalone_text_extrusion_rejected | passed | 0.001 |
| tests.unit.test_text2d.test_native_region_selection_excludes_counter | passed | 0.001 |
| tests.unit.test_text2d.test_text_capability_retains_caller_specific_diagnostics | passed | 0.003 |
| tests.unit.test_text2d.test_attached_text_extrusion_rejects_unqualified_extent&#91;extent0&#93; | passed | 0.001 |
| tests.unit.test_text2d.test_attached_text_extrusion_rejects_unqualified_extent&#91;extent1&#93; | passed | 0.001 |
| tests.unit.test_text2d.test_attached_text_extrusion_rejects_unqualified_extent&#91;extent2&#93; | passed | 0.001 |
| tests.unit.test_text2d.test_attached_text_extrusion_rejects_unqualified_extent&#91;extent3&#93; | passed | 0.002 |

Line coverage: **79.7%**

## Raw evidence

- [api-examples/body.configure/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.configure/1.json)
- [api-examples/body.copy/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.copy/1.json)
- [api-examples/body.face/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.face/1.json)
- [api-examples/body.face/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.face/2.json)
- [api-examples/body.feature-suppress-when/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.feature-suppress-when/1.json)
- [api-examples/body.name/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.name/1.json)
- [api-examples/body.rename/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.rename/1.json)
- [api-examples/body.segments/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.segments/1.json)
- [api-examples/body.set/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.set/1.json)
- [api-examples/body.vertices/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.vertices/1.json)
- [api-examples/body.with-appearance/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.with-appearance/1.json)
- [api-examples/body.with-material/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/body.with-material/1.json)
- [api-examples/booleans.add/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.add/1.json)
- [api-examples/booleans.add/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.add/2.json)
- [api-examples/booleans.cut/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.cut/1.json)
- [api-examples/booleans.cut/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.cut/2.json)
- [api-examples/booleans.cut/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.cut/3.json)
- [api-examples/booleans.cut/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.cut/4.json)
- [api-examples/booleans.cut/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.cut/5.json)
- [api-examples/booleans.cut2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.cut2d/1.json)
- [api-examples/booleans.intersect/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.intersect/1.json)
- [api-examples/booleans.intersect/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.intersect/2.json)
- [api-examples/booleans.intersect/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.intersect/3.json)
- [api-examples/booleans.intersect/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.intersect/4.json)
- [api-examples/booleans.intersect2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.intersect2d/1.json)
- [api-examples/booleans.union/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.union/1.json)
- [api-examples/booleans.union/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.union/2.json)
- [api-examples/booleans.union/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.union/3.json)
- [api-examples/booleans.union/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.union/4.json)
- [api-examples/booleans.union/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.union/5.json)
- [api-examples/booleans.union2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/booleans.union2d/1.json)
- [api-examples/cadmath.abs/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.abs/1.json)
- [api-examples/cadmath.atan/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.atan/1.json)
- [api-examples/cadmath.floor/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.floor/1.json)
- [api-examples/cadmath.max/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.max/1.json)
- [api-examples/cadmath.min/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.min/1.json)
- [api-examples/cadmath.round/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.round/1.json)
- [api-examples/cadmath.sqrt/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/cadmath.sqrt/1.json)
- [api-examples/components.align-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.align-component/1.json)
- [api-examples/components.align-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.align-occurrence/1.json)
- [api-examples/components.assembly-decorator/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.assembly-decorator/1.json)
- [api-examples/components.assembly/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.assembly/1.json)
- [api-examples/components.at-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.at-component/1.json)
- [api-examples/components.at-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.at-occurrence/1.json)
- [api-examples/components.attach-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.attach-component/1.json)
- [api-examples/components.attach-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.attach-occurrence/1.json)
- [api-examples/components.child-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.child-component/1.json)
- [api-examples/components.child-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.child-occurrence/1.json)
- [api-examples/components.child-reference/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.child-reference/1.json)
- [api-examples/components.component-properties/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.component-properties/1.json)
- [api-examples/components.component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.component/1.json)
- [api-examples/components.compose/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.compose/1.json)
- [api-examples/components.configure/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.configure/1.json)
- [api-examples/components.configure/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.configure/2.json)
- [api-examples/components.configure/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.configure/3.json)
- [api-examples/components.copy-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.copy-occurrence/1.json)
- [api-examples/components.copy/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.copy/1.json)
- [api-examples/components.datum-child/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.datum-child/1.json)
- [api-examples/components.datum-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.datum-component/1.json)
- [api-examples/components.datum-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.datum-occurrence/1.json)
- [api-examples/components.decorator/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.decorator/1.json)
- [api-examples/components.decorator/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.decorator/2.json)
- [api-examples/components.decorator/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.decorator/3.json)
- [api-examples/components.drawing-dimension/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-dimension/1.json)
- [api-examples/components.drawing-faces/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-faces/1.json)
- [api-examples/components.drawing-linear/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-linear/1.json)
- [api-examples/components.drawing-note/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-note/1.json)
- [api-examples/components.drawing-radial/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-radial/1.json)
- [api-examples/components.drawing-revision/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-revision/1.json)
- [api-examples/components.drawing-view/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.drawing-view/1.json)
- [api-examples/components.feature-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.feature-component/1.json)
- [api-examples/components.feature-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.feature-occurrence/1.json)
- [api-examples/components.feature-reference/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.feature-reference/1.json)
- [api-examples/components.material/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.material/1.json)
- [api-examples/components.move-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.move-component/1.json)
- [api-examples/components.move-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.move-occurrence/1.json)
- [api-examples/components.on-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.on-component/1.json)
- [api-examples/components.on-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.on-occurrence/1.json)
- [api-examples/components.rotate-component/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.rotate-component/1.json)
- [api-examples/components.rotate-occurrence/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.rotate-occurrence/1.json)
- [api-examples/components.set/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.set/1.json)
- [api-examples/components.show-assembled/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.show-assembled/1.json)
- [api-examples/components.show-exploded/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.show-exploded/1.json)
- [api-examples/components.with-appearance/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.with-appearance/1.json)
- [api-examples/components.with-drawing/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.with-drawing/1.json)
- [api-examples/components.with-exploded-view/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.with-exploded-view/1.json)
- [api-examples/components.with-material/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/components.with-material/1.json)
- [api-examples/features.boss/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.boss/1.json)
- [api-examples/features.chamfer/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.chamfer/1.json)
- [api-examples/features.chamfer/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.chamfer/2.json)
- [api-examples/features.contour-flange/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.contour-flange/1.json)
- [api-examples/features.extrude-sketch/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/1.json)
- [api-examples/features.extrude-sketch/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/2.json)
- [api-examples/features.extrude-sketch/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/3.json)
- [api-examples/features.extrude-sketch/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/4.json)
- [api-examples/features.extrude-sketch/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/5.json)
- [api-examples/features.extrude-sketch/6.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/6.json)
- [api-examples/features.extrude-sketch/7.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude-sketch/7.json)
- [api-examples/features.extrude/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/1.json)
- [api-examples/features.extrude/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/2.json)
- [api-examples/features.extrude/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/3.json)
- [api-examples/features.extrude/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/4.json)
- [api-examples/features.extrude/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/5.json)
- [api-examples/features.extrude/6.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/6.json)
- [api-examples/features.extrude/7.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/7.json)
- [api-examples/features.extrude/8.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.extrude/8.json)
- [api-examples/features.feature/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.feature/1.json)
- [api-examples/features.fillet/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.fillet/1.json)
- [api-examples/features.fillet/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.fillet/2.json)
- [api-examples/features.fillet/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.fillet/3.json)
- [api-examples/features.flange/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.flange/1.json)
- [api-examples/features.fold/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.fold/1.json)
- [api-examples/features.hem/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.hem/1.json)
- [api-examples/features.lip/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.lip/1.json)
- [api-examples/features.loft/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.loft/1.json)
- [api-examples/features.path-flange/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.path-flange/1.json)
- [api-examples/features.perforate/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.perforate/1.json)
- [api-examples/features.plastic-at/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.plastic-at/1.json)
- [api-examples/features.plastic-on/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.plastic-on/1.json)
- [api-examples/features.rest/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.rest/1.json)
- [api-examples/features.revolve/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.revolve/1.json)
- [api-examples/features.shape-circular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shape-circular-pattern/1.json)
- [api-examples/features.shape-linear-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shape-linear-pattern/1.json)
- [api-examples/features.shape-linear-pattern/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shape-linear-pattern/2.json)
- [api-examples/features.shape-path-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shape-path-pattern/1.json)
- [api-examples/features.shape-rectangular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shape-rectangular-pattern/1.json)
- [api-examples/features.shape-rectangular-pattern/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shape-rectangular-pattern/2.json)
- [api-examples/features.sheet-metal/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.sheet-metal/1.json)
- [api-examples/features.shell/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.shell/1.json)
- [api-examples/features.snap-fit/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/features.snap-fit/1.json)
- [api-examples/parameters.compensation/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.compensation/1.json)
- [api-examples/parameters.grow/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.grow/1.json)
- [api-examples/parameters.half/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.half/1.json)
- [api-examples/parameters.midpoint/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.midpoint/1.json)
- [api-examples/parameters.num/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.num/1.json)
- [api-examples/parameters.parameter/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.parameter/1.json)
- [api-examples/parameters.parameter/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.parameter/2.json)
- [api-examples/parameters.parameter/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.parameter/3.json)
- [api-examples/parameters.shrink/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/parameters.shrink/1.json)
- [api-examples/primitives2d.arc-by/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.arc-by/1.json)
- [api-examples/primitives2d.arc-to/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.arc-to/1.json)
- [api-examples/primitives2d.circle/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.circle/1.json)
- [api-examples/primitives2d.circle/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.circle/2.json)
- [api-examples/primitives2d.circle/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.circle/3.json)
- [api-examples/primitives2d.close/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.close/1.json)
- [api-examples/primitives2d.down/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.down/1.json)
- [api-examples/primitives2d.ellipse/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.ellipse/1.json)
- [api-examples/primitives2d.left/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.left/1.json)
- [api-examples/primitives2d.line-by/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.line-by/1.json)
- [api-examples/primitives2d.line-to/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.line-to/1.json)
- [api-examples/primitives2d.path/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.path/1.json)
- [api-examples/primitives2d.path/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.path/2.json)
- [api-examples/primitives2d.polygon/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.polygon/1.json)
- [api-examples/primitives2d.polygon/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.polygon/2.json)
- [api-examples/primitives2d.polygon/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.polygon/3.json)
- [api-examples/primitives2d.rectangle/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.rectangle/1.json)
- [api-examples/primitives2d.rectangle/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.rectangle/2.json)
- [api-examples/primitives2d.regular-polygon/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.regular-polygon/1.json)
- [api-examples/primitives2d.right/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.right/1.json)
- [api-examples/primitives2d.rounded-rectangle/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.rounded-rectangle/1.json)
- [api-examples/primitives2d.slot-arc-center/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.slot-arc-center/1.json)
- [api-examples/primitives2d.slot-arc-three-point/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.slot-arc-three-point/1.json)
- [api-examples/primitives2d.slot-center-point/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.slot-center-point/1.json)
- [api-examples/primitives2d.slot-center-to-center/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.slot-center-to-center/1.json)
- [api-examples/primitives2d.slot-overall/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.slot-overall/1.json)
- [api-examples/primitives2d.start/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.start/1.json)
- [api-examples/primitives2d.text/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.text/1.json)
- [api-examples/primitives2d.up/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives2d.up/1.json)
- [api-examples/primitives3d.box/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.box/1.json)
- [api-examples/primitives3d.box/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.box/2.json)
- [api-examples/primitives3d.box/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.box/3.json)
- [api-examples/primitives3d.cone/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cone/1.json)
- [api-examples/primitives3d.cone/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cone/2.json)
- [api-examples/primitives3d.counterbore-hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.counterbore-hole/1.json)
- [api-examples/primitives3d.countersink-hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.countersink-hole/1.json)
- [api-examples/primitives3d.cylinder/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/1.json)
- [api-examples/primitives3d.cylinder/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/2.json)
- [api-examples/primitives3d.cylinder/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/3.json)
- [api-examples/primitives3d.cylinder/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/4.json)
- [api-examples/primitives3d.cylinder/5.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/5.json)
- [api-examples/primitives3d.cylinder/6.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/6.json)
- [api-examples/primitives3d.cylinder/7.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/7.json)
- [api-examples/primitives3d.cylinder/8.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/8.json)
- [api-examples/primitives3d.cylinder/9.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.cylinder/9.json)
- [api-examples/primitives3d.hole-at/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-at/1.json)
- [api-examples/primitives3d.hole-compose/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-compose/1.json)
- [api-examples/primitives3d.hole-copy/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-copy/1.json)
- [api-examples/primitives3d.hole-move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-move/1.json)
- [api-examples/primitives3d.hole-on/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-on/1.json)
- [api-examples/primitives3d.hole-on/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-on/2.json)
- [api-examples/primitives3d.hole-placed-at/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-placed-at/1.json)
- [api-examples/primitives3d.hole-rotate/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole-rotate/1.json)
- [api-examples/primitives3d.hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.hole/1.json)
- [api-examples/primitives3d.oval-tube/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.oval-tube/1.json)
- [api-examples/primitives3d.rect-tube/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.rect-tube/1.json)
- [api-examples/primitives3d.sphere/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.sphere/1.json)
- [api-examples/primitives3d.sphere/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.sphere/2.json)
- [api-examples/primitives3d.sphere/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.sphere/3.json)
- [api-examples/primitives3d.sphere/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.sphere/4.json)
- [api-examples/primitives3d.tapered-box/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.tapered-box/1.json)
- [api-examples/primitives3d.threaded-hole/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.threaded-hole/1.json)
- [api-examples/primitives3d.torus/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.torus/1.json)
- [api-examples/primitives3d.tube/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/primitives3d.tube/1.json)
- [api-examples/shape2d.copy/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/shape2d.copy/1.json)
- [api-examples/shape2d.mirror/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/shape2d.mirror/1.json)
- [api-examples/shape2d.named-geometry.segments/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/shape2d.named-geometry.segments/1.json)
- [api-examples/shape2d.named-geometry.vertices/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/shape2d.named-geometry.vertices/1.json)
- [api-examples/sketch.chain-finish/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.chain-finish/1.json)
- [api-examples/sketch.chain-line-to/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.chain-line-to/1.json)
- [api-examples/sketch.chain-tangent-arc-to/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.chain-tangent-arc-to/1.json)
- [api-examples/sketch.chain/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.chain/1.json)
- [api-examples/sketch.circular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.circular-pattern/1.json)
- [api-examples/sketch.exclude/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.exclude/1.json)
- [api-examples/sketch.line/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.line/1.json)
- [api-examples/sketch.linear-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.linear-pattern/1.json)
- [api-examples/sketch.mirror/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.mirror/1.json)
- [api-examples/sketch.rectangular-pattern/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.rectangular-pattern/1.json)
- [api-examples/sketch.select/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.select/1.json)
- [api-examples/sketch.sketch/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.sketch/1.json)
- [api-examples/sketch.sketch/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.sketch/2.json)
- [api-examples/sketch.sketch/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/sketch.sketch/3.json)
- [api-examples/transformations.align/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.align/1.json)
- [api-examples/transformations.at/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.at/1.json)
- [api-examples/transformations.at/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.at/2.json)
- [api-examples/transformations.at/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.at/3.json)
- [api-examples/transformations.attach/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.attach/1.json)
- [api-examples/transformations.attach/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.attach/2.json)
- [api-examples/transformations.attach/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.attach/3.json)
- [api-examples/transformations.construction-plane-move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.construction-plane-move/1.json)
- [api-examples/transformations.construction-plane-rotate/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.construction-plane-rotate/1.json)
- [api-examples/transformations.mirror/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.mirror/1.json)
- [api-examples/transformations.move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.move/1.json)
- [api-examples/transformations.move/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.move/2.json)
- [api-examples/transformations.move/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.move/3.json)
- [api-examples/transformations.move/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.move/4.json)
- [api-examples/transformations.move2d/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.move2d/1.json)
- [api-examples/transformations.move2d/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.move2d/2.json)
- [api-examples/transformations.on/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.on/1.json)
- [api-examples/transformations.on/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.on/2.json)
- [api-examples/transformations.on/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.on/3.json)
- [api-examples/transformations.plane-move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.plane-move/1.json)
- [api-examples/transformations.plane-rotate/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.plane-rotate/1.json)
- [api-examples/transformations.rotate/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.rotate/1.json)
- [api-examples/transformations.rotate/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/api-examples/transformations.rotate/2.json)
- [docs/api.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/api.json)
- [docs/cheatsheet.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/cheatsheet.md)
- [docs/concepts.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/concepts.md)
- [docs/modeling.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/modeling.json)
- [docs/modeling.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/modeling.md)
- [docs/reference.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/reference.md)
- [docs/specifications.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/docs/specifications.json)
- [examples/component_context/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/component_context/ir.json)
- [examples/component_decorator/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/component_decorator/ir.json)
- [examples/invalid_anchor/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/invalid_anchor/diagnostic.json)
- [examples/invalid_anchor/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/invalid_anchor/exit_status.json)
- [examples/linked_copy/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/linked_copy/ir.json)
- [examples/nested_components/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/nested_components/ir.json)
- [examples/occurrence_placement/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/occurrence_placement/ir.json)
- [examples/single_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/single_box/ir.json)
- [examples/stub_absolute_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_absolute_box/execution.json)
- [examples/stub_absolute_composite/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_absolute_composite/execution.json)
- [examples/stub_absolute_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_absolute_sphere/execution.json)
- [examples/stub_align_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_align_top/execution.json)
- [examples/stub_anchor_corner/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_anchor_corner/execution.json)
- [examples/stub_anchored_cylinder/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_anchored_cylinder/execution.json)
- [examples/stub_attach_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_attach_cut/execution.json)
- [examples/stub_attach_side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_attach_side/execution.json)
- [examples/stub_attach_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_attach_top/execution.json)
- [examples/stub_body_copy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_body_copy/execution.json)
- [examples/stub_component_context/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_component_context/execution.json)
- [examples/stub_component_decorator/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_component_decorator/execution.json)
- [examples/stub_composite_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_composite_intersect/execution.json)
- [examples/stub_containing_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_containing_intersect/execution.json)
- [examples/stub_curved_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_curved_intersect/execution.json)
- [examples/stub_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cut/execution.json)
- [examples/stub_cylinder_arbitrary/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_arbitrary/execution.json)
- [examples/stub_cylinder_diagonal/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_diagonal/execution.json)
- [examples/stub_cylinder_negative/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_negative/execution.json)
- [examples/stub_cylinder_scaled/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_scaled/execution.json)
- [examples/stub_cylinder_x/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_x/execution.json)
- [examples/stub_cylinder_y/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_y/execution.json)
- [examples/stub_cylinder_z/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_cylinder_z/execution.json)
- [examples/stub_extrude_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_cut/execution.json)
- [examples/stub_extrude_intersection/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_intersection/execution.json)
- [examples/stub_extrude_interval/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_interval/execution.json)
- [examples/stub_extrude_negative/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_negative/execution.json)
- [examples/stub_extrude_positive/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_positive/execution.json)
- [examples/stub_extrude_symmetric/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_symmetric/execution.json)
- [examples/stub_extrude_tube/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_tube/execution.json)
- [examples/stub_extrude_union/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_union/execution.json)
- [examples/stub_extrude_xz/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_extrude_xz/execution.json)
- [examples/stub_face_through/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_face_through/execution.json)
- [examples/stub_face_through/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_face_through/session.json)
- [examples/stub_hinge/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_hinge/execution.json)
- [examples/stub_hinge_linked/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_hinge_linked/execution.json)
- [examples/stub_independent_bodies/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_independent_bodies/execution.json)
- [examples/stub_independent_bodies/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_independent_bodies/session.json)
- [examples/stub_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_intersect/execution.json)
- [examples/stub_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_join/execution.json)
- [examples/stub_linked_copy/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_linked_copy/execution.json)
- [examples/stub_mirror_shape/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_mirror_shape/execution.json)
- [examples/stub_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_move/execution.json)
- [examples/stub_move_cut_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_move_cut_move/execution.json)
- [examples/stub_moved_composite_tool/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_composite_tool/execution.json)
- [examples/stub_moved_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_cut/execution.json)
- [examples/stub_moved_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_join/execution.json)
- [examples/stub_moved_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_moved_sphere/execution.json)
- [examples/stub_nested_components/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_nested_components/execution.json)
- [examples/stub_nested_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_nested_cut/execution.json)
- [examples/stub_occurrence_placement/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_occurrence_placement/execution.json)
- [examples/stub_on_center/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_on_center/execution.json)
- [examples/stub_on_side/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_on_side/execution.json)
- [examples/stub_on_top/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_on_top/execution.json)
- [examples/stub_overlapping_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_overlapping_join/execution.json)
- [examples/stub_parameter_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_parameter_box/execution.json)
- [examples/stub_parameter_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_parameter_box/ir.json)
- [examples/stub_parameter_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_parameter_box/session.json)
- [examples/stub_path_mixed/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_path_mixed/execution.json)
- [examples/stub_polygon/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_polygon/execution.json)
- [examples/stub_rotate_shape/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_rotate_shape/execution.json)
- [examples/stub_round_boss/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_round_boss/execution.json)
- [examples/stub_round_through_hole/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_round_through_hole/execution.json)
- [examples/stub_single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_single_box/execution.json)
- [examples/stub_sketch_plate/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_sketch_plate/execution.json)
- [examples/stub_sphere/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_sphere/execution.json)
- [examples/stub_triple_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_triple_join/execution.json)
- [examples/stub_unchanged_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/stub_unchanged_cut/execution.json)
- [examples/unsupported_shell/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/unsupported_shell/diagnostic.json)
- [examples/unsupported_shell/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/examples/unsupported_shell/exit_status.json)
- [logs/active_api_contract.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/active_api_contract.log)
- [logs/api_contract.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/api_contract.log)
- [logs/api_examples.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/api_examples.log)
- [logs/api_generate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/api_generate.log)
- [logs/api_preflight.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/api_preflight.log)
- [logs/api_validate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/api_validate.log)
- [logs/architecture.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/architecture.log)
- [logs/clean_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/clean_env.log)
- [logs/clean_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/clean_install.log)
- [logs/composition_contract.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/composition_contract.log)
- [logs/dev_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/dev_env.log)
- [logs/dev_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/dev_install.log)
- [logs/format.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/format.log)
- [logs/integration.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/integration.log)
- [logs/lint.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/lint.log)
- [logs/test_contracts.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/test_contracts.log)
- [logs/tooling_tests.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/tooling_tests.log)
- [logs/types.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/types.log)
- [logs/unit.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/unit.log)
- [logs/versions.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/logs/versions.log)
- [manifest.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/manifest.json)
- [tests/api-active.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/api-active.xml)
- [tests/coverage.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/coverage.xml)
- [tests/docs-contract.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/docs-contract.xml)
- [tests/docs.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/docs.xml)
- [tests/integration.verification-collection.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/integration.verification-collection.json)
- [tests/integration.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/integration.xml)
- [tests/review-inventory.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/review-inventory.json)
- [tests/static.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/static.xml)
- [tests/tooling.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/tooling.xml)
- [tests/unit.verification-collection.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/unit.verification-collection.json)
- [tests/unit.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/unit.xml)
- [tests/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23e64d2d7913d0441cd739e278a58da1c846b581/step0136/tests/verification.json)
