---
title: "Transformations"
---


## Reference {#modeling-api}

Snapshot: **step0133**

Qualified source: `a221c0487e8fec187eec38d597b7f937eb477d85`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Transformations

#### Shape.align {#transformations-align}

**Method** — Make two parallel datum planes coincide.

**Usage**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

**Syntax**

```python
shape.align(target, child)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](../geometry/#geometry-reference) | — | Required | Cardinal reference on the target primitive.  |
| child | [Reference](../geometry/#geometry-reference) | — | Required | Cardinal reference on this exact child shape.  |

**Returns:** Shape. A newly positioned child, without an implicit Boolean.

**Behavior and limitations**

Translate only along the target normal. Retain the child's orientation and tangential coordinates. Parallel and antiparallel normals are supported; nonparallel normals and noncardinal references are rejected. The target need not be realized as a body. Symbolic relative reference coordinates are not yet qualified; the backend reports a placement limitation rather than invalid dimensions.

**Complete examples**

**align top**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

{{< forge-example-link "dev" "examples/align_top/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/align_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/align_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/align_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_align_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.align/1.json)

#### Shape.at {#transformations-at}

**Method** — Place a shape at absolute XYZ coordinates.

**Usage**

Put the bottom origin at Z=20, ignoring the previous move.

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

Place the inherited origin of a joined body at Z=20.

```python
from cbpf import Anchor, Box

a = Box(60, 40, 10, anchor=Anchor.BOTTOM)
b = Box(20, 20, 10).at(z=15)
model = (a + b).at(z=20)
```

**Syntax**

```python
shape.at(x=0, y=0, z=0, *, anchor=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str &#124; None | — | None | Primitive datum; None uses the inherited local origin.  |

**Returns:** Shape. A positioned shape preserving its local datum.

**Behavior and limitations**

Place the local origin at the requested XYZ position. For a primitive an explicit anchor selects another bounds datum without changing the local origin. A Boolean result inherits the authored left operand's origin, regardless of the native target body. Composite at emits a body move from that origin; explicit composite anchors are deferred. Unspecified coordinates are zero. Shape-to-shape alignment is deferred. Symbolic coordinates or angles retain native parameter dependencies. Primitive absolute placement (including an explicit alternate anchor) and ordered moves/rotations preserve the authored origin and its dependencies. Numeric-only relative reference frames remain a separate limitation.

**Complete examples**

**Absolute box**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

{{< forge-example-link "dev" "examples/absolute_box/model.py" >}}

**Explicit sphere datum**

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

{{< forge-example-link "dev" "examples/absolute_sphere/model.py" >}}

**Absolute placement of a right-nested union**

```python
from cbpf import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

{{< forge-example-link "dev" "examples/absolute_composite/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/absolute_composite/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/absolute_composite/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/absolute_composite/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_absolute_composite/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.at/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.at/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.at/3.json)

#### Shape.attach {#transformations-attach}

**Method** — Mate two object-owned reference frames.

**Usage**

Automatically orient a cylinder against a box side.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Use an attached cylinder as a cutter.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

**Syntax**

```python
shape.attach(target, child)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](../geometry/#geometry-reference) | — | Required | Named reference on the target primitive.  |
| child | [Reference](../geometry/#geometry-reference) | — | Required | Named reference on this exact child shape.  |

**Returns:** Shape. A new oriented and positioned child. No Boolean operation is performed.

**Behavior and limitations**

A primitive supplies named local references: origin, center, top, bottom, left, right, front and back. They follow the object's authored orientation and position. Unlike Anchor.BOTTOM, cylinder.bottom remains the original cylinder end when its axis changes.

Attach returns the child with its selected point coincident with the target point, outward normals opposed and X tangents aligned. The inputs are unchanged. Use Boolean operators separately to join or cut. A cutter can use its center to straddle the target surface.

Verified cases cover primitives and Box rotations aligned with the X, Y or Z axes. Each reference keeps the original shape's geometry and frame. SolidCraft resolves placement when it prepares the commands. General symbolic relative coordinates, composite attachment with attach, custom references and persistent constraints in saved CAD models are not established.

**Complete examples**

**Side attachment**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

{{< forge-example-link "dev" "examples/attach_side/model.py" >}}

**Top attachment of an oriented cylinder**

```python
from cbpf import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

{{< forge-example-link "dev" "examples/attach_top/model.py" >}}

**Attached cutter**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

{{< forge-example-link "dev" "examples/attach_cut/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/attach_side/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/attach_side/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/attach_side/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_attach_side/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.attach/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.attach/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.attach/3.json)

#### ConstructionPlane.move {#transformations-construction-plane-move}

**Method** — Translate along the owner-local XYZ axes without rotating the plane.

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**Syntax**

```python
construction_plane.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | mm | 0 | Owner X component.  |
| y | PlaneArgument | mm | 0 | Owner Y component.  |
| z | PlaneArgument | mm | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Behavior and limitations**

Translate along the owner-local XYZ axes without rotating the plane. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< forge-example-link "dev" "examples/reusable_construction_plane/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.construction-plane-move/1.json)

#### ConstructionPlane.rotate {#transformations-construction-plane-rotate}

**Method** — Rotate about the plane's own origin using owner X, Y, Z axes in that order.

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**Syntax**

```python
construction_plane.rotate(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | deg | 0 | Owner X component.  |
| y | PlaneArgument | deg | 0 | Owner Y component.  |
| z | PlaneArgument | deg | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Behavior and limitations**

Rotate about the plane's own origin using owner X, Y, Z axes in that order. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< forge-example-link "dev" "examples/reusable_construction_plane/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.construction-plane-rotate/1.json)

#### Shape.mirror {#transformations-mirror}

**Method** — Reflect a shape across a standard or transformed plane.

**Usage**

Reflect an asymmetric shape across YZ.

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

Reflect an independent copy across the diagonal x=y.

```python
from cbpf import Box, Plane

seed = Box(4, 2, 6, name="Seed").move(x=10, y=2)
diagonal = Plane.XZ.rotate(z=45)
model = seed.copy(name="Reflected").mirror(diagonal)
```

**Syntax**

```python
shape.mirror(plane)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) | — | Required | Owner-local reflection plane. Standard or transformed Plane. |

**Returns:** Shape. The reflected shape with source history preserved.

**Behavior and limitations**

Reflect one body across a plane in its owning component's coordinates. The source remains in native feature history but not in final geometry. Component and occurrence placements are not reflected.

**Complete examples**

**Mirror an asymmetric body**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

{{< forge-example-link "dev" "examples/mirror_shape/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.mirror/1.json)

#### Shape.move {#transformations-move}

**Method** — Move a shape by relative XYZ offsets.

**Usage**

Move a box 6.5 mm upwards along Z.

```python
from cbpf import Box

model = Box(20, 20, 8).move(z=6.5)
```

Move in all three axes, including a negative Y offset.

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

Translate a joined body after the Boolean operation.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 10).move(z=10)
model = (a + b).move(x=20)
```

**Syntax**

```python
shape.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement. Finite. |
| y | Scalar | mm | 0 | Relative Y displacement. Finite. |
| z | Scalar | mm | 0 | Relative Z displacement. Finite. |

**Returns:** Shape. A translated shape preserving the original geometry intent.

**Behavior and limitations**

Translate any primitive or composite shape in millimeters. Each offset defaults to zero. The original shape is unchanged.

A primitive move changes initial placement. A nonzero move of a composite preserves an ordered body translation in IR and creates a SolidCraft Move feature after the source operations. Repeated body moves remain separate. A zero move is a no-op. No earlier geometry is rewritten. Symbolic coordinates or angles retain native parameter dependencies. Primitive absolute placement (including an explicit alternate anchor) and ordered moves/rotations preserve the authored origin and its dependencies. Numeric-only relative reference frames remain a separate limitation.

**Complete examples**

**Move a box**

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

{{< forge-example-link "dev" "examples/move/model.py" >}}

**Move the result of a nested union**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

{{< forge-example-link "dev" "examples/moved_join/model.py" >}}

**Move, cut, then move again**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

{{< forge-example-link "dev" "examples/move_cut_move/model.py" >}}

**Move a composite Boolean tool**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

{{< forge-example-link "dev" "examples/moved_composite_tool/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/moved_join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/moved_join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/moved_join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_moved_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.move/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.move/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.move/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.move/4.json)

#### Shape2D.move {#transformations-move2d}

**Method** — Move a planar value or an entity inside its owning sketch.

**Usage**

Author one plate sketch.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Syntax**

```python
entity.move(x=0, y=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative local X offset.  |
| y | Scalar | mm | 0 | Relative local Y offset.  |

**Returns:** Shape2D. A new independent value, or the same active sketch entity handle.

**Behavior and limitations**

Move a planar value or an entity inside its owning sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. Symbolic offsets retain their parameter dependencies in sketch coordinates. No solid is produced.

**Complete examples**

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

{{< forge-example-link "dev" "examples/sketch_plate/model.py" >}}

**Editable plate with movable hole**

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

{{< forge-example-link "dev" "examples/parameter_plate/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.move2d/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.move2d/2.json)

#### Shape.on {#transformations-on}

**Method** — Place the local bottom on a target datum.

**Usage**

Place, join and drill a stepped block.

```python
from cbpf import Anchor, Box, Hole

base = Box(60, 40, 10, anchor=Anchor.BOTTOM)
upper = Box(20, 20, 8).on(base.top)
joined = base + upper
model = joined + Hole(d=4).on(joined.top)
```

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

**Syntax**

```python
shape.on(target, *, x=0, y=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](../geometry/#geometry-reference) | — | Required | Cardinal reference on the target body.  |
| x | Scalar | mm | 0 | Local X offset.  |
| y | Scalar | mm | 0 | Local Y offset.  |

**Returns:** Shape. A newly positioned child, without an implicit Boolean.

**Behavior and limitations**

Place the child's local bottom on the target reference, with opposing outward normals. The x and y offsets follow the target's tangent axes. Placement does not perform a Boolean operation. Origin and center targets are unsupported. For a composite TOP, SolidCraft resolves the actual top face when evaluating the model. The supported child is a Box or Cylinder aligned with the Cartesian axes; its target must be the same receiving shape in the same model or component. Other composite references are not supported by this placement method. SolidCraft supports symbolic dimensions and offsets for Box placement on TOP or BOTTOM when the target is an earlier, separate shape in the same model or component. Supported composite TOP placement also retains symbolic dimensions and offsets. Other relative placement paths require numeric coordinates and report a backend limitation otherwise.

**Complete examples**

**on top**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

{{< forge-example-link "dev" "examples/on_top/model.py" >}}

**on side**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

{{< forge-example-link "dev" "examples/on_side/model.py" >}}

**Centered on the top face**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

{{< forge-example-link "dev" "examples/on_center/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/on_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/on_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/on_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_on_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.on/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.on/3.json)

#### Plane.move {#transformations-plane-move}

**Method** — Translate along the owner-local XYZ axes without rotating the plane.

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**Syntax**

```python
plane.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | mm | 0 | Owner X component.  |
| y | PlaneArgument | mm | 0 | Owner Y component.  |
| z | PlaneArgument | mm | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Behavior and limitations**

Translate along the owner-local XYZ axes without rotating the plane. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< forge-example-link "dev" "examples/reusable_construction_plane/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.plane-move/1.json)

#### Plane.rotate {#transformations-plane-rotate}

**Method** — Rotate about the plane's own origin using owner X, Y, Z axes in that order.

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**Syntax**

```python
plane.rotate(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | deg | 0 | Owner X component.  |
| y | PlaneArgument | deg | 0 | Owner Y component.  |
| z | PlaneArgument | deg | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Behavior and limitations**

Rotate about the plane's own origin using owner X, Y, Z axes in that order. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< forge-example-link "dev" "examples/reusable_construction_plane/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.plane-rotate/1.json)

#### Shape.rotate {#transformations-rotate}

**Method** — Rotate a body around its authored origin in degrees.

**Usage**

Rotate a moved body without orbiting the component origin.

```python
from cbpf import Box

model = Box(60, 40, 10).move(x=100).rotate(z=90)
```

Equivalent single-axis forms.

```python
from cbpf import Axis, Box

model = Box(60, 40, 10).rotate(Axis.Z, 45)
# Equivalently: .rotate(axis=Axis.Z, angle=45) or .rotate(z=45)
```

Multiple owner axes in X, Y, Z order.

```python
from cbpf import Box

model = Box(60, 40, 10).rotate(x=30, y=45, z=90)
```

**Syntax**

```python
shape.rotate(axis, angle)
shape.rotate(*, x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) &#124; None | — | None | Principal owner axis for the axis-angle form.  |
| angle | Scalar &#124; None | degrees | None | Required with axis.  |
| x | Scalar &#124; None | degrees | None | Rotation about owner X; omitted means zero.  |
| y | Scalar &#124; None | degrees | None | Rotation about owner Y; omitted means zero.  |
| z | Scalar &#124; None | degrees | None | Rotation about owner Z; omitted means zero.  |

**Returns:** Shape. The rotated shape, with its authored origin unchanged.

**Behavior and limitations**

Rotate about the Shape's own origin (including its constructor anchor and previous placement), using the owner's X, Y and Z axes in that order. The pivot stays fixed. The returned shape retains its name and native body identity; source history remains intact. Within authoring contexts the new shape replaces the source among final roots. Use either one principal Axis and its angle, or keyword-only XYZ degrees. The two forms are equivalent; do not combine them. Zero angles are a no-op. Chained calls preserve their order. Unlike Component.rotate and Occurrence.rotate, this changes geometry, not occurrence placement. Explicit pivot and rotated face references are deferred. Production Forge uses a different transform API. Symbolic coordinates or angles retain native parameter dependencies. Primitive absolute placement (including an explicit alternate anchor) and ordered moves/rotations preserve the authored origin and its dependencies. Numeric-only relative reference frames remain a separate limitation.

**Complete examples**

**Rotate an asymmetric body**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

{{< forge-example-link "dev" "examples/rotate_shape/model.py" >}}

**Rotate the same body using axis and angle**

```python
from cbpf import Axis, Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(Axis.Z, 90)
```

{{< forge-example-link "dev" "examples/rotate_axis_angle/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/rotate_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/rotate_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/rotate_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/examples/stub_rotate_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.rotate/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2eeda299161f04e35c09b14f06b656a20a0fd707/current/step0133/api-examples/transformations.rotate/2.json)

