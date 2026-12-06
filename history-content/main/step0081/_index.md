---
title: "step0081"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **unavailable**

Qualified source: `Unavailable`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/design-log.md)

## Model source

Current unqualified source.

### Single box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/model.py)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Absolute box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/absolute_box/model.py)

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

### Absolute composite

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/absolute_composite/model.py)

```python
from forge import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

### Absolute sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/absolute_sphere/model.py)

```python
from forge import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

### Align top

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/align_top/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

### Anchor corner

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/anchor_corner/model.py)

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

### Anchored cylinder

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/anchored_cylinder/model.py)

```python
from forge import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

### Arc center slot

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/arc_center_slot/model.py)

```python
from forge import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

### Arc three point slot

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/arc_three_point_slot/model.py)

```python
from forge import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

### Attach cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/attach_cut/model.py)

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

### Attach side

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/attach_side/model.py)

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

### Attach top

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/attach_top/model.py)

```python
from forge import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

### Body copy

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/body_copy/model.py)

```python
from forge import Box, Cylinder

left = Box(60, 40, 10, name="Left") - Cylinder(d=8, h=20).move(x=15, y=8)
right = left.copy(name="Right").rename("RightPlate").move(x=100)
right - Cylinder(d=4, h=20).move(x=85, y=-8)

assert left.name == "Left"
assert right.name == "RightPlate"
```

### Center point slot

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/center_point_slot/model.py)

```python
from forge import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Center to center slot

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/center_to_center_slot/model.py)

```python
from forge import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Chamfer asymmetric

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/chamfer_asymmetric/model.py)

```python
from forge import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, distance2=distance2_mm, edges=FRONT + LEFT)
```

### Chamfer vertical

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/chamfer_vertical/model.py)

```python
from forge import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

### Component constructor model

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/component_constructor_model/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/component_context/model.py)

```python
from forge import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

### Component decorator

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/component_decorator/model.py)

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

### Component parameter model

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/component_parameter_model/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/component_siblings/model.py)

```python
from forge import Box, Component, Cylinder, Rectangle2D

with Component("Plate"):
    Box(40, 20, 10) - Cylinder(d=10, h=20)

with Component("Pad"):
    Rectangle2D(10, 10).extrude(6)
```

### Composite intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/composite_intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

### Cone

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cone/model.py)

```python
from forge import Cone

Cone(d=40, h=30, top_d=20)
```

### Cone mixed radius

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cone_mixed_radius/model.py)

```python
from forge import Cone

Cone(d=40, top_r=10, h=30)
```

### Consumer bracket

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/consumer_bracket/model.py)

```python
from forge import Close, Down, Edges, Hole, Left, Path2D, Plane, Right, Sketch, Start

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/consumer_plate/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/containing_intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

### Contour copy mirror

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/contour_copy_mirror/model.py)

```python
from forge import Axis, Polygon2D, Sketch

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/curved_intersect/model.py)

```python
from forge import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

### Cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

### Cut2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cut2d/model.py)

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

### Cylinder arbitrary

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_arbitrary/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

### Cylinder diagonal

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_diagonal/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

### Cylinder negative

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_negative/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

### Cylinder radius

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_radius/model.py)

```python
from forge import Cylinder

Cylinder(r=5, h=20)
```

### Cylinder scaled

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_scaled/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

### Cylinder x

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_x/model.py)

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

### Cylinder y

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_y/model.py)

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

### Cylinder z

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/cylinder_z/model.py)

```python
from forge import Cylinder

model = Cylinder(d=10, h=20)
```

### Dimensioned constants

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/dimensioned_constants/model.py)

```python
from forge import Axis, Box, Parameter, cadmath

PITCH_MM = 100
length_mm = 250
count = Parameter("count", cadmath.floor(length_mm / PITCH_MM))

model = Box(10, 6, 4).linear_pattern(count=count, spacing=PITCH_MM, direction=Axis.X)
```

### Ellipse2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/ellipse2d/model.py)

```python
from forge import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

### Extrude cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_cut/model.py)

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

### Extrude intersection

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_intersection/model.py)

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

### Extrude interval

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_interval/model.py)

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

### Extrude negative

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_negative/model.py)

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

### Extrude positive

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_positive/model.py)

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

### Extrude symmetric

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_symmetric/model.py)

```python
from forge import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

### Extrude tube

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_tube/model.py)

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

### Extrude union

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_union/model.py)

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

### Extrude xz

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrude_xz/model.py)

```python
from forge import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
```

### Extrusion hole bottom

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/extrusion_hole_bottom/model.py)

```python
from forge import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5, name="Plate")
model = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

### Face selection

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/face_selection/model.py)

```python
from forge import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

### Face through

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/face_through/model.py)

```python
from forge import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

### Fillet hole

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/fillet_hole/model.py)

```python
from forge import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
```

### Fillet top

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/fillet_top/model.py)

```python
from forge import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

### Fillet vertical

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/fillet_vertical/model.py)

```python
from forge import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

### Hole composition

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/hole_composition/model.py)

```python
from forge import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

### Hole counterbore

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/hole_counterbore/model.py)

```python
from forge import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Hole countersink

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/hole_countersink/model.py)

```python
from forge import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Hole face

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/hole_face/model.py)

```python
from forge import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

### Hole simple

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/hole_simple/model.py)

```python
from forge import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

### Hole threaded

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/hole_threaded/model.py)

```python
from forge import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

### Independent bodies

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/independent_bodies/model.py)

```python
from forge import Box

base = Box(60, 40, 10)
pin = Box(10, 10, 30).move(x=40)
```

### Intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

### Intersect2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/intersect2d/model.py)

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

### Invalid anchor

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/invalid_anchor/model.py)

```python
from forge import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.TOP + Anchor.BOTTOM)
```

### Join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/join/model.py)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Linked copy

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/linked_copy/model.py)

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

### Loft frustum

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/loft_frustum/model.py)

```python
from forge import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

### Mirror components

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mirror_components/model.py)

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

### Mirror hole probe

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mirror_hole_probe/model.py)

```python
from forge import Box, Cylinder, Plane

source = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = source.mirror(Plane.YZ) - Cylinder(d=4, h=20).move(x=-15, y=8)
```

### Mirror move

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mirror_move/model.py)

```python
from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.YZ).move(x=5)
```

### Mirror shape

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mirror_shape/model.py)

```python
from forge import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

### Mirror xy

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mirror_xy/model.py)

```python
from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.XY)
```

### Mirror xz

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mirror_xz/model.py)

```python
from forge import Box, Plane

model = Box(10, 20, 30).move(x=12, y=18, z=20).mirror(Plane.XZ)
```

### Mounting rail m8

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/mounting_rail_m8/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/move/model.py)

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Move cut move

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/move_cut_move/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

### Moved composite tool

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/moved_composite_tool/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

### Moved cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/moved_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

### Moved join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/moved_join/model.py)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Moved sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/moved_sphere/model.py)

```python
from forge import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

### Nested components

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/nested_components/model.py)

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

### Nested cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/nested_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

### Occurrence placement

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/occurrence_placement/model.py)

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

### On center

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/on_center/model.py)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

### On side

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/on_side/model.py)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

### On top

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/on_top/model.py)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

### Overall slot

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/overall_slot/model.py)

```python
from forge import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

### Overlapping bodies

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/overlapping_bodies/model.py)

```python
from forge import Box

base = Box(60, 40, 10)
pin = Box(10, 10, 30)
```

### Overlapping join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/overlapping_join/model.py)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Parameter box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parameter_box/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parameter_math/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parameter_path_radius/model.py)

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

### Parameter plate

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parameter_plate/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parameter_plate_function/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parameter_polygon_radius/model.py)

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

### Parametric bottom box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/parametric_bottom_box/model.py)

```python
from forge import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

### Path absolute

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/path_absolute/model.py)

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

### Path mixed

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/path_mixed/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/polygon/model.py)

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

### Presentation

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/presentation/model.py)

```python
from forge import Box

body = Box(20, 10, 5, name="Part").with_material(
    "PETG prototype", density_g_cm3=1.27, color="#30343B"
)
body = body.with_appearance("#B80D0A")
```

### Profile grid exclude

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/profile_grid_exclude/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/profile_grid_select/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/profile_points_both/model.py)

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

### Profile points inside

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/profile_points_inside/model.py)

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

### Profile points outside

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/profile_points_outside/model.py)

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

### Regular polygon2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/regular_polygon2d/model.py)

```python
from forge import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

### Revolve cylinder

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/revolve_cylinder/model.py)

```python
from forge import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

### Rotate 45

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_45/model.py)

```python
from forge import Box

model = Box(10, 20, 30).rotate(z=45)
```

### Rotate anchor

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_anchor/model.py)

```python
from forge import Anchor, Box

model = Box(10, 20, 30, anchor=Anchor.BOTTOM_LEFT).move(x=100).rotate(y=90)
```

### Rotate axis angle

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_axis_angle/model.py)

```python
from forge import Axis, Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(Axis.Z, 90)
```

### Rotate chain

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_chain/model.py)

```python
from forge import Box

model = Box(10, 20, 30).rotate(x=90).rotate(z=90).move(x=50)
```

### Rotate components

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_components/model.py)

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

### Rotate hole probe

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_hole_probe/model.py)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90) - Cylinder(d=4, h=20).move(x=-8, y=15)
```

### Rotate shape

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rotate_shape/model.py)

```python
from forge import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

### Round boss

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/round_boss/model.py)

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

### Round through hole

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/round_through_hole/model.py)

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

### Rounded rectangle

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rounded_rectangle/model.py)

```python
from forge import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

### Rounded rectangle2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/rounded_rectangle2d/model.py)

```python
from forge import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

### Shape pattern circular

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/shape_pattern_circular/model.py)

```python
from forge import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

### Shape pattern feature

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/shape_pattern_feature/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/shape_pattern_linear/model.py)

```python
from forge import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

### Shape pattern path

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/shape_pattern_path/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/shape_pattern_rectangular/model.py)

```python
from forge import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

### Shell box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/shell_box/model.py)

```python
from forge import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

### Sketch pattern circular

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sketch_pattern_circular/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sketch_pattern_linear/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sketch_pattern_mirror/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sketch_pattern_rectangular/model.py)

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

### Sketch plate

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sketch_plate/model.py)

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

### Sketch plate radius

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sketch_plate_radius/model.py)

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(r=4).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

### Slot family

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/slot_family/model.py)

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

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sphere/model.py)

```python
from forge import Sphere

model = Sphere(10)
```

### Sphere diameter

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/sphere_diameter/model.py)

```python
from forge import Sphere

Sphere(d=20)
```

### Text2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/text2d/model.py)

```python
from forge import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

### Torus

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/torus/model.py)

```python
from forge import Torus

Torus(major=30, minor=5)
```

### Triple join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/triple_join/model.py)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Tube oval

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/tube_oval/model.py)

```python
from forge import OvalTube

model = OvalTube(60, 40, 2, 30)
```

### Tube rect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/tube_rect/model.py)

```python
from forge import RectTube

model = RectTube(80, 50, 2, 30)
```

### Tube round

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/tube_round/model.py)

```python
from forge import Tube

model = Tube(d=40, wall=2, h=30)
```

### Unchanged cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/unchanged_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

### Union2d

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/union2d/model.py)

```python
from forge import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

### Unsupported shell

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/02eb8863a9d496272b5ed8545dacb4381a66eb7f/examples/unsupported_shell/model.py)

```python
from forge import Shell

model = Shell()
```

No qualified evidence is available for this step.
