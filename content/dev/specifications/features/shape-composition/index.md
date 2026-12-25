---
title: "Shape placement and composition"
sidebar:
  exclude: true
excludeSearch: true
---

Build a part from separate shapes. Place the upper shape on the lower shape, join them, and use the top of the combined solid for the next operation.

Snapshot **step0185** · passed (stale)

[Modeling Guide](../../../modeling-guide/) · [API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Create a stepped block with a through hole

Start with a 60 by 40 by 10 mm Box with its bottom at Z zero. Place a 20 by 20 by 8 mm Box on its top, then join the boxes.

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

The joined solid is 18 mm high and has volume 27200 mm³ before drilling. The highest top face is at Z 18 mm. A centered 4 mm diameter through hole removes material through the full 18 mm height.

[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-shape-independent" "Separate shapes remain separate" >}} | Declaring independent shapes without a Boolean operation does not join them. Each standalone Box retains its own solid and position, including when the two solids overlap. |
| {{< forge-anchor "spec-shape-join" "Join shapes explicitly" >}} | Joining two solid shapes with + or &#124; returns a new Shape and does not modify the operands. Preserve the authored operand order and grouping. A join of two connected rectangular solids produces their geometric union. |
| {{< forge-anchor "spec-shape-cut-intersect" "Remove or retain shared material" >}} | Subtraction removes the right shape from the left shape. Intersection retains their shared material. The result is a new Shape. Preserve operand order and grouping in the model definition. Do not assume that one Shape always produces exactly one solid. |
| {{< forge-anchor "spec-shape-place-on" "Place a shape on another shape" >}} | The on method returns a positioned child with its local bottom at the target reference, and opposing outward normals. The x and y offsets follow the target reference's tangent axes. The original child is unchanged. Placement alone does not join the shapes. |
| {{< forge-anchor "spec-shape-reference-owner" "References identify their owning shape" >}} | A named reference belongs to the exact shape from which it was obtained. A reference to an earlier shape does not change when a new moved shape is created. A reference is not a bounds anchor. |
| {{< forge-anchor "spec-shape-composite-top" "Continue modeling on the top of a joined solid" >}} | For a supported joined solid, a local top reference selects the outward-facing planar surface at the greatest position along the local top direction. If multiple distinct faces share that greatest position, the reference is ambiguous and must not select one arbitrarily. An explicit directional face selector is not a request to choose the highest of several faces. |
| {{< forge-anchor "spec-shape-top-offset-edit" "Change an attached child's offset" >}} | For a supported Box joined to the top of a stepped rectangular solid, an editable tangential offset changes the child position without changing its size or detaching it from the support. This does not establish general persistent constraints or associativity for arbitrary references or topology changes. |
| {{< forge-anchor "spec-shape-pattern-tool" "Use a rectangular cylinder pattern as a material tool" >}} | A separate, unshared direct cylinder repeated in an ordinary rectangular grid can be joined to or subtracted from a single material receiver. Preserve the authored Boolean and pattern operands, original-inclusive counts, pitch and dimensions, with literal seed placement. Initially support start alignment, no reversal or omission, connected join and a single remaining cut solid. Count one retains an editable repeat. |
| {{< forge-anchor "spec-shape-attached-pattern-tool" "Join an ordinary pattern of face-attached extrusions" >}} | A separate unshared extrusion of one rectangle or concentric annulus on the exact current receiver face may be repeated in an ordinary rectangular grid and joined to that receiver. Preserve the authored Boolean and pattern, positive one-sided height and editable original- inclusive counts and pitches. Support literal profile geometry, default XY directions and start alignment, without reversal or omission. Count one retains an editable repeat. |
| {{< forge-anchor "spec-shape-symbolic-cylinder-repeat" "Repeat an applied cylinder with a parameter-dependent position" >}} | Repeat the exact immediate applied join of one exclusive unnamed, unannotated cylinder and its relative move chain. Preserve dimensions, anchor, signed axis and parameter-dependent coordinates. Support a singular rectangular repeat in the default XY directions with start alignment and no reversal or omission. Count includes the original and remains editable at count one. Preserve independent body patterns, ordinary joins and the established cutting routes. |
| {{< forge-anchor "spec-shape-symbolic-pattern-tool" "Use a symbolically moved cylinder pattern as a material tool" >}} | A separate exclusive unannotated cylinder and its relative move chain may be repeated in an ordinary rectangular grid and joined to or subtracted from one receiving solid. Preserve authored operands, parameter-dependent placement, dimensions, anchor and signed axis. Support the default XY start grid, without reversal or omission, connected join and a single remaining cut solid. Count includes the original and remains editable at count one. |
| {{< forge-anchor "spec-shape-joint-cut" "Cut several separate shapes with one tool" >}} | Select at least two distinct current shapes and one distinct tool in the same owner, with exclusive material dependencies. Remove the tool's overlapping material from every selected shape, preserving the authored order and without joining them or affecting unselected material. Replace the selected roots and tool atomically. Preserve a terminal material result even when no body or only one body remains. Do not select an arbitrary single-body datum or permit further geometry, annotation or configuration on this result. |
| {{< forge-anchor "spec-shape-plane-partition" "Partition material by an oriented owner-local plane" >}} | Consume one exact current material source with a standard or transformed owner-local plane. Preserve all resulting solids, including multiple pieces on one side, without choosing a scalar member. Preserve authored plane expressions, source ownership and independent material. Refuse independent reuse of consumed dependencies and unsupported scalar continuation. |
| {{< forge-anchor "spec-shape-scale" "Scale material about a fixed owner-local point" >}} | Apply a strictly positive finite dimensionless uniform factor or independent XYZ factors to one exact material source. Preserve editable factors and the fixed pivot in owner coordinates. Replace the source with the same scaled material receiver; retain a managed feature even when the initial factor is one. Preserve independent material and reject unverified continuation or reused dependencies. |
| {{< forge-anchor "spec-shape-scale-composition" "Preserve ordered scale and rigid transformations" >}} | Compose fixed-point scale with relative move and owner-axis rotation on one stable material receiver. Transform the authored origin by each affine scale and translate it by each move; rotation about the current authored origin retains that origin. Keep derived length and unitless factor roles, operation order and editable dependencies. Refuse other consumers, annotations and external datums of the chain. |
| {{< forge-anchor "spec-shape-primitive-scale" "Scale stable analytic primitives" >}} | Retain the authored Box, Cylinder, Sphere, Cone or ring Torus and its exact ordered scale, move and rotation history. Preserve dimension expressions, bounds anchors and oriented axes. The affine transform applies to the material rather than replacing the primitive dimensions. Other histories and consumers remain outside this bounded extension. |
| {{< forge-anchor "spec-shape-associative-scale" "Scale about a receiver-relative point" >}} | Retain literal XYZ scaling and add a typed current bounds center or original Box material vertex. Center selection accepts Box, Sphere, Cylinder and ring Torus; vertex selection accepts all eight original Box corners only. Preserve editable dimensions, factors, ordered Scale, Move and Rotate, authored origin and exact ownership. Reject unsupported sources and incomplete corner selectors. |
| {{< forge-anchor "spec-shape-split-retention" "Retain an oriented half-space of a plane partition" >}} | Keep both sides by default or retain exactly the chosen oriented side of supported convex stock. Preserve source ownership, plane expressions and unrelated material. Keep.BOTH remains terminal. |
| {{< forge-anchor "spec-shape-split-move" "Move the explicitly retained side of a partition" >}} | Translate one explicitly retained half-space using ordered relative XYZ displacements in its material owner. Preserve exact partition intent, operation order, parameter expressions and independent material. Zero displacement emits no feature. Refuse independent reuse, scalar datums, other operations and complete partition Move. |
| {{< forge-anchor "spec-shape-split-roles" "Preserve independent oriented roles of one complete partition" >}} | Reference the positive and negative material roles of one exact complete partition without repeating the producer or choosing an engine body name. Allow ordered relative Move on each role while preserving both roles in the same owner. Reject duplicate roles, shared stock, overlapping aggregate roots, incomplete accounting, other consumers and scalar datums. Preserve independent producers even when their authored geometry is equal. |
| {{< forge-anchor "spec-shape-operation-model" "Preserve one common authored operation graph" >}} | A material result identifies its actual producer and exposes an ordered read-only operation collection. Each operation exposes exact ordered operands with their semantic roles. Receiver history excludes the private history of tools, stops at independent material boundaries and preserves one producing operation for all output roles. A source-definition link does not establish a surviving evaluated topology identity. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Qualification: **passed (stale)**

### Transformations

#### on {#transformations-on}

Place the child's local bottom on a target reference. The two outward normals point in opposite directions. The x and y offsets follow the target reference's in-plane axes, in millimeters. The returned body is positioned but not joined to the target.

For example, pin.on(plate.top, x=10, y=5) places the pin on the top of the plate with those face-local offsets. Use + to join it to the plate.

**Supported targets.** Origin and center targets are unsupported. On a combined body, a TOP reference selects the actual top face when SolidCraft evaluates the model. This case supports a Box or Cylinder aligned with the Cartesian axes; the target must be the same receiving body in the same model or component. Other references on combined bodies are not supported by this method.

**Parameter changes.** SolidCraft retains parameter-dependent dimensions and offsets when placing a Box on TOP or BOTTOM of an earlier separate body in the same model or component. Supported placement on a combined body's TOP also retains these dependencies. Other relative placement cases require numeric coordinates.


```python
shape.on(target, *, x=0, y=0)
```

**Usage**

Place, join and drill a stepped block.

```python
from cbpf import Anchor, Box, Hole

base = Box(60, 40, 10, anchor=Anchor.BOTTOM)
upper = Box(20, 20, 8).on(base.top)
joined = base + upper
model = joined + Hole(d=4).on(joined.top)
```

Place the local bottom on a target datum.

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](../../../api/geometry/#geometry-reference) | — | Required | Cardinal reference on the target body.  |
| x | Scalar | mm | 0 | Local X offset.  |
| y | Scalar | mm | 0 | Local Y offset.  |

**Returns:** Shape3D. A positioned body without an implicit Boolean operation.

**Complete examples**

**on top**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

**on side**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.right, x=4, y=1)
```

**Centered on the top face**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/on_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_on_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.on/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.on/3.json)

#### attach {#transformations-attach}

Use attach to make a named reference on the child coincide with a named reference on the target. The two outward normals point in opposite directions and the reference X axes align. Neither input is modified. Use + or - separately to join or cut the resulting body.

**Reference points.** Primitive references include origin, center, top, bottom, left, right, front and back. They follow the body's position and orientation. For example, cylinder.bottom remains the original cylinder end when the cylinder axis changes, unlike Anchor.BOTTOM, which identifies a bounding-box point.

**Example.** cyl.attach(box.right, cyl.bottom) places the bottom end of the cylinder on the right face reference of the box and orients its axis accordingly. A cutter can also be attached by its center to extend on both sides of the target plane.

**Limitations.** Verified cases cover primitives and Box rotations aligned with the X, Y or Z axes. The child reference must belong to the body on which attach is called. General parameter-dependent relative coordinates, attachment of combined bodies, custom references and persistent constraints between saved SolidCraft bodies have not yet been verified.


```python
shape.attach(target, child)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](../../../api/geometry/#geometry-reference) | — | Required | Named reference on the target primitive.  |
| child | [Reference](../../../api/geometry/#geometry-reference) | — | Required | Named reference belonging to this child body.  |

**Returns:** Shape3D. A new oriented and positioned child. No Boolean operation is performed.

**Complete examples**

**Side attachment**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

**Top attachment of an oriented cylinder**

```python
from cbpf import Anchor, Axis, Box, Cylinder

box = Box(60, 40, 10, anchor=Anchor.BOTTOM).at(x=3, y=4)
cyl = Cylinder(d=10, h=20, axis=Axis.X)
model = box + cyl.attach(box.top, cyl.bottom)
```

**Attached cutter**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cutter = Cylinder(d=8, h=30)
model = box - cutter.attach(box.top, cutter.center)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/attach_side/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/attach_side/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/attach_side/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_attach_side/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.attach/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.attach/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.attach/3.json)

### Booleans

#### Union {#booleans-union}

Use &#124; or + between two solid Shapes to combine their material. Neither original operand changes. Only + also accepts placed features, such as a positioned hole; &#124; requires two solids.

**Operation order.** Use parentheses to control which bodies are joined first. For a + b + c, the first two bodies are joined before adding c. For a + (b + c), b and c are joined first. SolidCraft uses that completed right-hand union as the target of the final join, while Forge retains the written operand order. The result can be positioned like a primitive.

**Patterned tool.** An ordinary rectangular pattern of an unshared, unnamed and unannotated cylinder with literal placement or parameter-dependent relative moves may be the right operand. Symbolic placement requires the default XY grid. This case supports start alignment, no reversal or omissions and one connected receiver. Placement expressions, cylinder dimensions, count and pitch remain editable, including count one. Do not separately realize or reuse the seed or pattern as independent geometry, or select the resulting composite Boolean as one feature.

A positive one-sided extrusion of a literal rectangle or two concentric circles on the exact current receiver face can also be patterned and joined as an ordinary tool. Use the default XY grid with start alignment, no reversal or omission. The extrusion height, counts and pitches remain editable. This attached case supports join only, not cut; independent use, taper, sketch patterns, projections and explicit profile selection are excluded.

**Limitations.** Connected unions producing one solid are supported. Joining bodies is different from grouping independent bodies in a component or assembly. Arbitrary disconnected unions have not been established.


```python
a | b
```

**Usage**

Combine two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Join an ordinary rectangular pattern of cylindrical posts.

```python
from cbpf import Anchor, Box, Cylinder

plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
seed = Cylinder(d=4, h=8, anchor=Anchor.BOTTOM).move(x=-20, y=-5, z=4)
posts = seed.rectangular_pattern(count=(3, 1), spacing=(10, 20))
model = plate + posts
```

Join an ordinary grid of attached rectangular posts.

```python
from cbpf import Anchor, Box, Faces, Rectangle2D, Sketch

plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
    Rectangle2D(4, 6).move(-20, -10)
post = sketch.extrude(4)
posts = post.rectangular_pattern(count=(3, 2), spacing=(15, 20))
model = plate + posts
```

Stack two boxes using a relative placement.

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower + upper
```

Chain three shapes.

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid shape.  |
| b | Shape3D | — | Required | Right solid shape.  |

**Returns:** Shape3D. A joined shape retaining the order of the operations.

**Complete examples**

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Overlapping boxes**

```python
from cbpf import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

**Chain three boxes**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

**Right-nested union followed by a body move**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

**round boss**

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.union/5.json)

#### Cut {#booleans-cut}

Use - to remove material from the left solid wherever it overlaps the right solid. Both original operands are unchanged; the returned shape represents the remaining material.

For example, subtract a 20 × 10 × 20 mm box from a centered 60 × 40 × 10 mm box to cut a rectangular opening through the plate. Use parentheses to control the order when combining cuts, joins and intersections.

**Patterned tool.** An ordinary rectangular pattern of an unshared, unnamed and unannotated cylinder with literal placement or parameter-dependent relative moves may be the right operand. Symbolic placement requires the default XY grid. With start alignment, no reversal or omissions, the supported case removes material at each station while retaining one solid. Placement expressions, cylinder dimensions, count and pitch remain editable; count includes the original. The original cut may remove no material. Independent reuse of the seed or pattern and selection of the composite Boolean as one feature are excluded.

**Limitations.** SolidCraft supports cuts leaving one solid and a rectangular through-cut that splits a Box into two solids. Arbitrary later operations on split solids and successful empty results have not been established. Apply positioned Hole features using + instead of -.


```python
a - b
```

**Usage**

Cut a rectangular through-hole.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

Subtract an ordinary rectangular pattern of cylindrical pockets.

```python
from cbpf import Anchor, Box, Cylinder

plate = Box(60, 40, 5, anchor=Anchor.BOTTOM)
seed = Cylinder(d=4, h=5, anchor=Anchor.BOTTOM).move(x=-20, y=-5, z=3)
pockets = seed.rectangular_pattern(count=(3, 1), spacing=(10, 20))
model = plate - pockets
```

Cut a previously joined shape.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid shape.  |
| b | Shape3D | — | Required | Right solid shape.  |

**Returns:** Shape3D. A new shape retaining the order of the operations.

**Complete examples**

**cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

**moved cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

**nested cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

**unchanged cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

**round through hole**

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.cut/5.json)

#### cut {#booleans-joint_cut}

Select two or more distinct shapes and one separate cutting tool. The cut removes overlapping material from every selected shape, without joining them. A shape that is not selected remains unchanged even if the tool intersects it. All selected shapes and the tool must belong to the same owning model or component and must not be used independently elsewhere.

**Supported SolidCraft inputs.** Use independent Boxes or Z-axis Cylinders with supported relative moves, and an unnamed, untransformed positive finite extrusion of a rectangle or circle sketch on Plane.XY. Multiple rectangles or circles, including nested loops, use ordinary default extrusion profile selection. A component definition may be shared by linked occurrences; the cut changes that definition for every placement. Target and tool dimensions and supported placements remain editable.

**Result.** The operation returns one Shape3D representing the remaining material of all selected shapes. A selected body may split, remain unchanged or disappear completely. Subsequent valid saved parameter edits may restore material. The result is terminal, even when only one body remains: it cannot be used for further geometry, single-body references, naming, configuration or presentation. Edit the existing model parameters in the saved SolidCraft model.

**Limitations.** No prior split or pattern target, individual member selection, cross-owner cut, or annotated component is supported. Target material, appearance and feature metadata are excluded. The tool cannot have a name, feature metadata, material, appearance, attached face, through-all extent or taper. Sketch offset, origin, rotation, dimensions, patterns, projected geometry and explicit region selection are excluded. Use ordinary subtraction (-) for a single receiving shape. MitCAD execution is not supported.


```python
cut(*, targets, tool)
```

**Usage**

Remove a 2 mm layer from two separate 5 × 5 × 10 mm blocks.

```python
from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(2))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| targets | tuple&#91;Shape3D, ...&#93; | — | Required | Two or more distinct current shapes in the same owner.  |
| tool | Shape3D | — | Required | Separate finite cutting extrusion.  |

**Returns:** Shape3D. The terminal remaining material of all selected shapes, including an empty result.

**Complete examples**

**Shorten two independent blocks**

```python
from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(2))
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/joint_cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/joint_cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/joint_cut/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.joint_cut/1.json)

### Transformations

#### scale {#transformations-scale}

Scale an analytic primitive uniformly or independently along owner-local X, Y and Z axes. Factors are strictly positive dimensionless numbers or expressions. A fixed XYZ origin is specified in millimeters in the owning coordinate system. ScalePivot.center() keeps the current bounding-box midpoint fixed for Box, Sphere, Cylinder and ring Torus. ScalePivot.vertex(anchor) keeps an original Box material corner fixed, even after rotation or earlier scales. The selector follows the receiver when its dimensions or earlier transforms change. Factor one retains an editable scale feature. The source body is retained, with its geometry transformed. Supports Box, Cylinder, Sphere, Cone and Torus with an ordered chain of Scale, Move and Rotate operations. Rotation uses the transformed authored origin, not the original position or the owner origin. Associated center selection on Cone, other geometry operations and dynamic result sets are not supported. In SolidCraft, a derived rotation origin must fit the 4096-character expression limit.


```python
shape.scale(factor, *, origin=(0, 0, 0))
```

**Usage**

Scale an asymmetric box along independent axes.

```python
from cbpf import Box

model = Box(20, 10, 4).scale((2, 0.5, 1))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| factor | Scalar &#124; tuple&#91;Scalar, Scalar, Scalar&#93; | — | Required | Positive uniform factor or independent XYZ factors.  |
| origin | XYZ &#124; [ScalePivot](../../../api/geometry/#geometry-scalepivot) | — | &#91;0, 0, 0&#93; | Fixed owner-local point in mm or a receiver-relative center or Box corner.  |

**Returns:** Shape3D. The same material receiver with scaled geometry.

**Complete examples**

**Scale a rectangular solid independently along XYZ**

```python
from cbpf import Box

model = Box(20, 10, 4).scale((2, 0.5, 1))
```

**Compose scale, move and rotation**

```python
from cbpf import Box

model = (
    Box(6, 4, 8)
    .move(x=10, y=3)
    .scale((2, 0.5, 1), origin=(2, -1, 0))
    .move(x=4)
    .rotate(z=90)
)
```

**Scale a sphere into an ellipsoid**

```python
from cbpf import Sphere

model = Sphere(6).scale((2, 0.5, 1))
```

**Scale around an original corner and then the current center**

```python
from cbpf import Anchor, Box, ScalePivot

stock = Box(20, 10, 4, anchor=Anchor.FRONT_BOTTOM_LEFT)
scaled = stock.scale(0.5, origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT))
model = scaled.scale((2, 1, 1), origin=ScalePivot.center())
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/material_scale/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/material_scale/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/material_scale/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.scale/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.scale/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.scale/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.scale/4.json)

#### split {#transformations-split}

Keep every material piece by default, or retain one oriented half-space of an exclusive Box with relative Move history. Keep.POSITIVE follows the plane normal; Keep.NEGATIVE retains the opposite side. The source is consumed and the retained result replaces it. With Keep.POSITIVE or Keep.NEGATIVE, the retained piece may be translated by ordered relative move calls. With Keep.BOTH on an exclusive Box and relative Move history, use the positive and negative properties to reference the sides independently. Reading a side does not change the material. The first move preserves the sibling; both sides must remain accounted for in the same contiguous owner-local solid group. Use implicit model roots, rather than assigning a single side or the consumed complete partition to model. The complete result does not support a direct move. Rotation, general concave side membership and other consumers are not supported.


```python
shape.split(plane, *, keep=Keep.BOTH)
```

**Usage**

Partition a centered box across YZ.

```python
from cbpf import Anchor, Box, Plane

model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
```

Retain the positive side of a box cut 2 mm from its center.

```python
from cbpf import Box, Keep, Plane

model = Box(20, 8, 6).split(Plane.YZ.move(x=2), keep=Keep.POSITIVE)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) | — | Required | Standard or transformed plane in the owning coordinate system.  |
| keep | [Keep](../../../api/geometry/#geometry-keep) | — | Keep.BOTH | Retain both sides or one supported oriented side.  |

**Returns:** Shape3D. The retained material partition. A retained side or an explicitly referenced oriented side supports relative moves.

**Complete examples**

**Partition a rectangular solid**

```python
from cbpf import Anchor, Box, Plane

model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
```

**Retain the positive side of a rectangular solid**

```python
from cbpf import Anchor, Box, Keep, Plane

model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ, keep=Keep.POSITIVE)
```

**Move the retained positive side**

```python
from cbpf import Anchor, Box, Keep, Plane

model = (
    Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ, keep=Keep.POSITIVE).move(y=15)
)
```

**Move both oriented sides independently**

```python
from cbpf import Anchor, Box, Plane

parts = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
left = parts.negative.move(x=-15)
right = parts.positive.move(x=15)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/material_split/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/material_split/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/material_split/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.split/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.split/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.split/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/transformations.split/4.json)

### Booleans

#### Intersect {#booleans-intersect}

Use &amp; to retain the volume common to both solid operands. Neither original operand changes. Parentheses control the order when an intersection is combined with joins or cuts.

**Limitations.** SolidCraft supports intersections producing one closed solid. An empty successful result and arbitrary intersections producing several solids have not been established. The verified disjoint intersection reports an error.


```python
a & b
```

**Usage**

Keep the overlap of two boxes.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

Intersect with a composite tool.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid shape.  |
| b | Shape3D | — | Required | Right solid shape.  |

**Returns:** Shape3D. A new shape retaining the order of the operations.

**Complete examples**

**intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**composite intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

**containing intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

**curved intersect**

```python
from cbpf import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/booleans.intersect/4.json)

### Geometry

#### Reference {#geometry-reference}

**Type:** Value object

Use a named point and orientation belonging to a particular body definition. Obtain references from the body, such as box.right or cylinder.bottom, rather than constructing them manually.

**Placement.** References can position or orient another shape relative to the source body. Supported references retain the relationship to the source geometry.

**Sketch support.** A reference can also define the coordinate system of a sketch. The selected reference belongs to the particular body version from which it was obtained. A supported historical reference can therefore remain useful after a later Boolean operation; the examples below distinguish an earlier extrusion reference from a reference on the current combined body.

Not all shapes and resulting surfaces support all reference operations. Use the supported cases described by the receiving operation.

```python
Reference(owner: Shape3DIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)
```

| Field | Type |
| --- | --- |
| `owner` | Shape3DIR |
| `name` | Literal&#91;'origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'&#93; |
| `is_extrusion_datum` | bool |

```python
Reference.extrusion_datum() -> tuple[ScalarXYZ, Frame]
```

Return the extrusion reference, retaining parameter expressions.

```python
Reference.orientation_frame() -> Frame
```

Return the orientation of the named reference.

```python
Reference.primitive_datum() -> tuple[ScalarXYZ, Frame] | None
```

Return the reference coordinates and orientation of a supported primitive.

```python
Reference.frame() -> Frame
```

Return the reference point and its outward-facing coordinate system.

```python
Reference.to_dict() -> dict[str, object]
```

Return the reference name and body definition as a dictionary.

Attach a cylinder using named references on both bodies.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Use an earlier extrusion's face reference for a finite cut after joining another body.

```python
from cbpf import Circle2D, Direction, Plane, Rectangle2D, Sketch

depth_mm = 10
with Sketch("Base", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)
base = sketch.extrude(depth_mm)
with Sketch("Guide", plane=base.back) as sketch:
    Rectangle2D(20, 10)
body = base + sketch.extrude(3)
with Sketch("Marks", plane=base.front) as sketch:
    Circle2D(d=4).move(x=15)
model = body - sketch.extrude(2, dir=Direction.NEGATIVE)
```

Use the current axial cap of a box joined to a two-section loft.

```python
from cbpf import Box, Circle2D, Direction, Loft, Rectangle2D, Sketch

body = Box(60, 40, 5, anchor="bottom")
with Sketch("Lower section", offset=5) as lower:
    Rectangle2D(60, 40)
with Sketch("Upper section", offset=15) as upper:
    Rectangle2D(40, 20)
body = body + Loft([lower, upper])
with Sketch("Current top", plane=body.top) as cut:
    Circle2D(d=4)
model = body - cut.extrude(2, dir=Direction.NEGATIVE)
```


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Cut a rectangular solid into two solids {#bks-sc-shape-split-cut}

SolidCraft supports a rectangular through-cut that separates one Box into two closed solids. Return both measured solids. This does not establish support for arbitrary subsequent operations on multi-solid results. A disjoint intersection is not a qualified successful empty result.

Realizes: [`SPEC-SHAPE-CUT-INTERSECT`](#spec-shape-cut-intersect)

#### solidcraft · Resolve the selected planar support {#bks-sc-shape-top-selection}

Select from observed planar faces of the exact receiving solid. Match the outward normal in the authored local frame and compare the projected plane positions for a local top reference. Reject missing observations or tied highest faces. Do not infer the support plane from the authored bounding box.

Realizes: [`SPEC-SHAPE-COMPOSITE-TOP`](#spec-shape-composite-top), [`SPEC-SHAPE-REFERENCE-OWNER`](#spec-shape-reference-owner)

#### solidcraft · Attach to the exact joined receiver {#bks-sc-shape-top-attachment}

For supported composite top placement, resolve the existing receiving solid in the same model or component. Join the placed child to that solid. Preserve supported symbolic tangent offsets in the saved SolidCraft model. Do not substitute an unrelated solid or fall back to a numeric frame when the required support is unavailable.

Realizes: [`SPEC-SHAPE-PLACE-ON`](#spec-shape-place-on), [`SPEC-SHAPE-TOP-OFFSET-EDIT`](#spec-shape-top-offset-edit)

#### solidcraft · Apply an exact cylinder and repeat its material feature {#bks-sc-shape-pattern-tool}

Resolve the exact unshared unnamed and unannotated tool and seed across authored roots and component definitions before execution. Apply one cylinder to the exact receiver and repeat its observed material feature. Do not freeze tool member names, create independent tool bodies or silently substitute a separate body pattern. Refuse independent uses, unsupported pattern modes and single-feature selection of the composite Boolean. Retain the single-receiver and terminal-pattern checks.

Realizes: [`SPEC-SHAPE-PATTERN-TOOL`](#spec-shape-pattern-tool)

#### solidcraft · Repeat the exact attached extrusion on its current receiver {#bks-sc-shape-attached-pattern-tool}

Reuse the existing face extrusion and feature repeat on one receiver. Preserve the exact sketch face and observed extrusion feature, with no independent tool body or Combine. Reject unsupported profiles, extent, placement, independent use and other source owners before execution. Preserve later face operations on the completed receiver.

Realizes: [`SPEC-SHAPE-ATTACHED-PATTERN-TOOL`](#spec-shape-attached-pattern-tool)

#### solidcraft · Bind the original moved cylinder to its applied repeat {#bks-sc-shape-symbolic-cylinder-repeat}

Check the exclusive use of every relative move and the original cylinder across material roots and component definitions before CAD execution. Compose the authored placement expressions and apply one cylinder to the exact receiver. Repeat its observed feature, without creating a separate tool body or freezing coordinates. Reject other source types, unsupported selectors and independently used tools.

Realizes: [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat)

#### solidcraft · Apply the exact moved cylinder and repeat its material feature {#bks-sc-shape-symbolic-pattern-tool}

Audit the exclusive use of the ordinary pattern and every relative move and original cylinder across roots and component definitions. Compose the authored symbolic center and apply one cylinder join or cut on the exact receiver. Repeat its observed feature, without independent tool bodies or freezing coordinates. Retain the single receiver and existing terminal pattern restrictions. Reject unsupported modes, independent use and single-feature demand on the composite.

Realizes: [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool)

#### solidcraft · Apply one finite extrusion to fixed material participants {#bks-sc-shape-joint-cut}

Support stable independent Boxes and Z-axis Cylinders with supported relative moves, and a positive finite unshifted XY sketch extrusion of rectangle or circle entities using ordinary default profile selection. Use one explicit ordered target list, not a scalar receiver or temporary tool body. Validate the complete inventory and definition ownership before and after the operation, including unchanged bodies and empty definitions. Retain the exact selected participation during supported saved parameter edits, including splitting, removal and restoration, also in linked definitions. Reject unverified input and downstream result families before CAD execution.

Realizes: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut)

#### solidcraft · Execute a managed complete material partition {#bks-sc-shape-plane-partition}

Apply a single managed plane split to an exclusive stable source in its definition frame. Bind a reusable construction plane when transformed. Validate the retained source and all newly produced solids against the complete observed inventory and owner membership. Do not infer the result from a fixed number of pieces. Retain the operation identity and geometry through valid saved parameter edits. Reject unsupported source histories and downstream scalar operations.

Realizes: [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition)

#### solidcraft · Execute managed fixed-point scalar material scaling {#bks-sc-shape-scale}

Apply one managed scale to an exclusive stable box source, using owner axes and a fixed point before occurrence placement. Retain dimensionless expressions, receiver and feature identity and unchanged owner inventory. Validate exact effects, allowing a no-change body response only for an initially identity transform. Refuse unsupported source histories and factors outside the supported open numeric interval before execution.

Realizes: [`SPEC-SHAPE-SCALE`](#spec-shape-scale)

#### solidcraft · Execute an ordered affine and rigid transform chain {#bks-sc-shape-scale-composition}

Plan the stable box-rooted chain of Scale, Move and Rotate in order using the existing scalar receiver. Bind each scale to the exact observed body and owner and preserve the derived rotation pivot expression. Do not approximate anisotropic geometry with a rigid orientation frame. Refuse unverified consumers before execution.

Realizes: [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition)

#### solidcraft · Execute analytic primitive rooted affine transformations {#bks-sc-shape-primitive-scale}

Accept the five stable analytic primitive classes and their ordered Scale, Move and Rotate histories through the existing scalar receiver and exact owner validation. Retain the affine authored origin, independent bodies and managed feature identity on saved edits. Reject unsupported source histories before execution.

Realizes: [`SPEC-SHAPE-PRIMITIVE-SCALE`](#spec-shape-primitive-scale)

#### solidcraft · Execute exact receiver-relative Scale pivots {#bks-sc-shape-associative-scale}

Use the managed center selector or exactly three distinct incident edges of the observed live Box receiver. Refuse ambiguous, missing or foreign topology rather than falling back to XYZ selection. Preserve the derived authored rotation origin as expressions and reject unsupported expression lengths before geometry execution. Preserve exact feature, body and owner effects through saved parameter edits, including definition geometry before occurrence placement.

Realizes: [`SPEC-SHAPE-ASSOCIATIVE-SCALE`](#spec-shape-associative-scale)

#### solidcraft · Execute bounded convex split retention {#bks-sc-shape-split-retention}

Restrict non-BOTH retention to exclusive Box and relative Move. Validate the complete two-piece partition and exact owner, then remove the opposite observed side with a managed feature. Commit only the retained result and preserve both feature identities.

Realizes: [`SPEC-SHAPE-SPLIT-RETENTION`](#spec-shape-split-retention)

#### solidcraft · Execute relative Move after bounded retention {#bks-sc-shape-split-move}

Reuse the validated retained Box side and bind each ordered Move to its exact current material identity before occurrence placement. Refuse complete partition and any other consumer of retained history.

Realizes: [`SPEC-SHAPE-SPLIT-MOVE`](#spec-shape-split-move)

#### solidcraft · Execute two independent oriented partition roles {#bks-sc-shape-split-roles}

Restrict explicitly selected roles to a complete partition of an exclusive Box and relative Move source history. Realize one managed partition and bind the original positive and unique additional negative body through disjoint owner-local result keys. Bind each relative Move to its exact role or current continuation, retaining the sibling and exact feature identities. Reject other uses and invalid effects.

Realizes: [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles)

{{< /forge-details >}}

## Verification evidence

**94 verification obligations** · 21 functional specifications · 16 backend specifications

Snapshot: **step0185** · Qualification: **passed (stale)**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-shape-independent" "Measure separate rectangular solids" "Legacy native" "ok" "2 passed" >}}

Evaluate two independent Boxes, once separated and once overlapping, then reopen each saved model.

**Acceptance criteria**

- Exactly two closed solids with volumes 3000 and 24000 mm³.
- Both sets of bounds and identities agree with their individual dimensions and placements after reopening.

Verification ID: `VER-SHAPE-INDEPENDENT`

Verifies: [`SPEC-SHAPE-INDEPENDENT`](#spec-shape-independent)

Owner: native.legacy

Test: **[TEST-SHAPE-INDEPENDENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/native_legacy/test_independent_bodies.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_independent_bodies.py::test_independent_native_bodies&#91;independent_bodies-40&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/native_legacy/test_independent_bodies.py::test_independent_native_bodies&#91;overlapping_bodies-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-join-intent" "Preserve operands and authored join grouping" "Frontend unit" "ok" "1 passed" >}}

Compose three Boxes with both join operators and two grouping orders.

**Acceptance criteria**

- The original first operand is unchanged.
- The new Shape retains the exact authored order and grouping; the two join operators produce equivalent intent.

Verification ID: `VER-SHAPE-JOIN-INTENT`

Verifies: [`SPEC-SHAPE-JOIN`](#spec-shape-join)

Owner: unit.frontend

Test: **[TEST-SHAPE-JOIN-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_material_authoring.py#L261)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_material_authoring.py::test_composite_preserves_order | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-cut-intersect-intent" "Preserve cut and intersection order" "Frontend unit" "ok" "1 passed" >}}

Construct ordered cut and intersection expressions with three Boxes.

**Acceptance criteria**

- The IR records the respective operators, exact operand order and grouping.
- Non-shape operands are rejected.

Verification ID: `VER-SHAPE-CUT-INTERSECT-INTENT`

Verifies: [`SPEC-SHAPE-CUT-INTERSECT`](#spec-shape-cut-intersect)

Owner: unit.frontend

Test: **[TEST-SHAPE-CUT-INTERSECT-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_material_authoring.py#L294)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_material_authoring.py::test_ordered_cut_and_intersection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-place-on" "Place the child in the target frame" "Frontend unit" "ok" "1 passed" >}}

Place an 8 mm diameter, 20 mm long cylinder on the right reference of a 60 by 40 by 10 mm plate at offsets 4 and 1 mm.

**Acceptance criteria**

- The exact target owner and offsets are retained in the attachment.
- Child bottom and top points are (30, 4, 1) and (50, 4, 1) mm.
- The original child's bottom remains at the origin.

Verification ID: `VER-SHAPE-PLACE-ON`

Verifies: [`SPEC-SHAPE-PLACE-ON`](#spec-shape-place-on)

Owner: unit.frontend

Test: **[TEST-SHAPE-PLACE-ON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_surface_placement.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_surface_placement.py::test_on_uses_local_bottom_and_surface_offsets | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-reference-owner" "Reject unrelated or stale references" "Frontend unit" "ok" "1 passed" >}}

Try foreign, stale, self and repeated attachment references on equal independent Boxes and compare the earlier reference with a moved shape.

**Acceptance criteria**

- Invalid attachments are rejected; the composite top belongs to the exact composite.
- Earlier and moved top reference points remain (0, 0, 5) and (0, 0, 25) mm.

Verification ID: `VER-SHAPE-REFERENCE-OWNER`

Verifies: [`SPEC-SHAPE-REFERENCE-OWNER`](#spec-shape-reference-owner)

Owner: unit.frontend

Test: **[TEST-SHAPE-REFERENCE-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_attachment_intent.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_attachment_intent.py::test_reference_ownership_and_explicit_scope | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-top-projection" "Distinguish local top and explicit directional face" "Source integration" "ok" "1 passed" >}}

Supply a rotated owner's local top with observed matching planes at X 5 and X 12 mm.

**Acceptance criteria**

- Select the plane at X 12, irrespective of its Z coordinate.
- An explicit right-face selector with two matching planes reports AMBIGUOUS_FACE.

Verification ID: `VER-SHAPE-TOP-PROJECTION`

Verifies: [`SPEC-SHAPE-COMPOSITE-TOP`](#spec-shape-composite-top), [`BKS-SC-SHAPE-TOP-SELECTION`](#bks-sc-shape-top-selection)

Owner: integration.source

Test: **[TEST-SHAPE-TOP-PROJECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_shared_backend_references.py#L120)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_shared_backend_references.py::test_local_top_projects_actual_plane_points_and_explicit_face_stays_strict | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-top-ambiguity" "Reject a tied highest top" "Forge native" "ok" "1 passed" >}}

Join two raised regions at equal height to a rectangular plate and request a hole on the composite top.

**Acceptance criteria**

- SolidCraft execution reports AMBIGUOUS_FACE rather than placing the hole on an arbitrary region.

Verification ID: `VER-SHAPE-TOP-AMBIGUITY`

Verifies: [`SPEC-SHAPE-COMPOSITE-TOP`](#spec-shape-composite-top), [`BKS-SC-SHAPE-TOP-SELECTION`](#bks-sc-shape-top-selection)

Owner: integration.forge

Test: **[TEST-SHAPE-TOP-AMBIGUITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_composite_reference_native.py#L109)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_composite_reference_native.py::test_composite_top_equal_height_is_ambiguous | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-top-step" "Place, join and drill a stepped block" "Forge native" "ok" "1 passed" >}}

Place a 20 by 20 by 8 mm Box on a bottom-anchored 60 by 40 by 10 mm Box using on, join, and drill a centered 4 mm through hole on the resulting top.

**Acceptance criteria**

- The placed upper Box has bottom and top points (0, 0, 10) and (0, 0, 18) mm before evaluation.
- The drilled result is one closed solid with bounds (-30, -20, 0) to (30, 20, 18) mm and volume 27200 minus 72 times pi mm³.
- The observed highest planar top is at Z 18 mm with area 400 minus 4 times pi mm².
- The centered cylindrical hole has radius 2 mm and cylindrical wall area 72 times pi mm².

Verification ID: `VER-SHAPE-TOP-STEP`

Verifies: [`SPEC-SHAPE-JOIN`](#spec-shape-join), [`SPEC-SHAPE-PLACE-ON`](#spec-shape-place-on), [`SPEC-SHAPE-COMPOSITE-TOP`](#spec-shape-composite-top)

Owner: integration.forge

Test: **[TEST-SHAPE-TOP-STEP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_composite_reference_native.py#L160)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_composite_reference_native.py::test_relative_stepped_box_with_through_hole | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-top-offset-edit" "Move the attached Box in a saved model" "Forge native" "ok" "1 passed" >}}

Join an 8 by 6 by 4 mm Box to the top of an 18 mm high stepped solid, save, reopen and change its X offset from 2 to -2 mm.

**Acceptance criteria**

- One closed solid retains volume 27392 mm³ and maximum bounds (30, 20, 22) mm.
- The sole upward planar face at Z 22 has area 48 mm² and centroid (offset, 0, 22) mm before and after the edit.

Verification ID: `VER-SHAPE-TOP-OFFSET-EDIT`

Verifies: [`SPEC-SHAPE-TOP-OFFSET-EDIT`](#spec-shape-top-offset-edit), [`BKS-SC-SHAPE-TOP-ATTACHMENT`](#bks-sc-shape-top-attachment)

Owner: integration.forge

Test: **[TEST-SHAPE-TOP-OFFSET-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_composite_reference_native.py#L129)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_composite_reference_native.py::test_composite_top_symbolic_offset_after_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-cut" "Measure both solids after a separating cut" "Legacy native" "ok" "1 passed" >}}

Subtract a centered 10 by 60 by 20 mm Box from a centered 60 by 40 by 10 mm Box.

**Acceptance criteria**

- Two closed solids each have volume 10000 mm³.
- Bounds are (-30, -20, -5) to (-5, 20, 5) and (5, -20, -5) to (30, 20, 5) mm and persist after reopening.

Verification ID: `VER-SHAPE-SPLIT-CUT`

Verifies: [`BKS-SC-SHAPE-SPLIT-CUT`](#bks-sc-shape-split-cut)

Owner: native.legacy

Test: **[TEST-SHAPE-SPLIT-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/native_legacy/test_independent_bodies.py#L139)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_independent_bodies.py::test_split_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-pattern-tool-plan" "Pattern tool plan" "Backend unit" "ok" "5 passed" >}}

Plan ordinary join and cut of direct rectangular cylinder patterns and compare to their explicit applied equivalents.

**Acceptance criteria**

- The exact authored operand identities and serialization are unchanged; one receiver-bound seed and one repeat bind the same feature indices, including initial count one.
- Terminal standalone patterns and later material operations preserve their established result roles.

Verification ID: `VER-SHAPE-PATTERN-TOOL-PLAN`

Verifies: [`SPEC-SHAPE-PATTERN-TOOL`](#spec-shape-pattern-tool), [`BKS-SC-SHAPE-PATTERN-TOOL`](#bks-sc-shape-pattern-tool)

Owner: unit.backend

Test: **[TEST-SHAPE-PATTERN-TOOL-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_exact_plan&#91;1-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_exact_plan&#91;1-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_exact_plan&#91;3-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_exact_plan&#91;3-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-PATTERN-TOOL-TERMINAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py#L87)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_pattern_and_subsequent_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-pattern-tool-scope" "Pattern tool scope" "Backend unit" "ok" "22 passed" >}}

Plan unsupported modes, annotations, feature demands and independent or shared tool uses across material roots, ancestors and owners.

**Acceptance criteria**

- Refuse before executing CAD; equal distinct tools and linked occurrences do not count as shared independent construction.

Verification ID: `VER-SHAPE-PATTERN-TOOL-SCOPE`

Verifies: [`BKS-SC-SHAPE-PATTERN-TOOL`](#bks-sc-shape-pattern-tool)

Owner: unit.backend

Test: **[TEST-SHAPE-PATTERN-TOOL-PREFLIGHT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_execution_owners.py#L488)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_execution_owners.py::test_assembly_preflight_ordinary_pattern_tool&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_execution_owners.py::test_assembly_preflight_ordinary_pattern_tool&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-PATTERN-TOOL-SHARED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py#L109)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;ancestor&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;seed-reuse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;seed-root&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;tool-reuse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_independent_tool_uses_are_refused&#91;tool-root&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-PATTERN-TOOL-OWNERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py#L138)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_pattern_tool_owner_preflight | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-PATTERN-TOOL-LIMITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py#L183)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;intersect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;moved-tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;named-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;named-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;named-tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;painted-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;reverse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;selected-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_ordinary_pattern_tool_plan.py::test_ordinary_pattern_tool_scope&#91;symbolic-other-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-pattern-tool-geometry" "Pattern tool geometry" "SolidCraft native" "ok" "8 passed" >}}

Execute neutral ordinary cylinder pattern joins and cuts, including overlapping rows and an outside original cut, through count, pitch, size edits and reopening.

**Acceptance criteria**

- One closed receiver, exact observed seed feature, independent volumes, bounds and surface positions agree in all tested saved states.

Verification ID: `VER-SHAPE-PATTERN-TOOL-GEOMETRY`

Verifies: [`SPEC-SHAPE-PATTERN-TOOL`](#spec-shape-pattern-tool), [`BKS-SC-SHAPE-PATTERN-TOOL`](#bks-sc-shape-pattern-tool)

Owner: integration.backend.solidcraft

Test: **[TEST-SHAPE-PATTERN-TOOL-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;cut-grid-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;cut-grid-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;cut-outside-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;cut-outside-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;cut-overlap-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;join-grid-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;join-grid-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_ordinary_pattern_tool.py::test_ordinary_pattern_tool&#91;join-overlap-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-pattern-tool-public" "Pattern tool public" "Forge native" "ok" "3 passed" >}}

Use the public ordinary pattern as a Boolean operand in a component, then edit the grid and dimensions after reopening.

**Acceptance criteria**

- The component owns only the measured receiver; the original Boolean and ordinary pattern intent and editable geometry agree with independent expectations.

Verification ID: `VER-SHAPE-PATTERN-TOOL-PUBLIC`

Verifies: [`SPEC-SHAPE-PATTERN-TOOL`](#spec-shape-pattern-tool), [`BKS-SC-SHAPE-PATTERN-TOOL`](#bks-sc-shape-pattern-tool)

Owner: integration.forge

Test: **[TEST-SHAPE-PATTERN-TOOL-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_ordinary_pattern_tool.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_ordinary_pattern_tool.py::test_public_ordinary_pattern_tool&#91;+&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_ordinary_pattern_tool.py::test_public_ordinary_pattern_tool&#91;-&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_ordinary_pattern_tool.py::test_public_ordinary_pattern_tool&#91;&#124;&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-attached-pattern-plan" "Attached pattern plan" "Backend unit" "ok" "21 passed" >}}

Compare ordinary and explicitly applied attached extrusion plans and reject unsupported tools.

**Acceptance criteria**

- Exact original sketch and receiver, one applied extrusion and one repeat with matching feature index; unsupported scope is rejected.

Verification ID: `VER-SHAPE-ATTACHED-PATTERN-PLAN`

Verifies: [`SPEC-SHAPE-ATTACHED-PATTERN-TOOL`](#spec-shape-attached-pattern-tool), [`BKS-SC-SHAPE-ATTACHED-PATTERN-TOOL`](#bks-sc-shape-attached-pattern-tool)

Owner: unit.backend

Test: **[TEST-SHAPE-ATTACHED-PATTERN-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_equivalent_plan&#91;1-annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_equivalent_plan&#91;1-rectangle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_equivalent_plan&#91;2-annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_equivalent_plan&#91;2-rectangle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-ATTACHED-PATTERN-LIMITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py#L108)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;detached&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;different-axes&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;equal-circles&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;foreign&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;interval&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;named-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;offset-circles&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;shared-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;shared-tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;shifted-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;single-circle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;symbolic-profile&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;symmetric&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;taper&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_attached_pattern_tool_plan.py::test_attached_pattern_scope&#91;through-all&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-attached-pattern-geometry" "Attached pattern geometry" "SolidCraft native" "ok" "4 passed" >}}

Measure neutral rectangular and annular tool grids and their edited saved geometry.

**Acceptance criteria**

- One closed receiver, exact feature repeat, independent volume, bounds and surface stations after edits and reopening.

Verification ID: `VER-SHAPE-ATTACHED-PATTERN-GEOMETRY`

Verifies: [`SPEC-SHAPE-ATTACHED-PATTERN-TOOL`](#spec-shape-attached-pattern-tool), [`BKS-SC-SHAPE-ATTACHED-PATTERN-TOOL`](#bks-sc-shape-attached-pattern-tool)

Owner: integration.backend.solidcraft

Test: **[TEST-SHAPE-ATTACHED-PATTERN-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_attached_pattern_tool.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_attached_pattern_tool.py::test_adapter_attached_pattern_tool&#91;1-annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_attached_pattern_tool.py::test_adapter_attached_pattern_tool&#91;1-rectangle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_attached_pattern_tool.py::test_adapter_attached_pattern_tool&#91;2-annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_attached_pattern_tool.py::test_adapter_attached_pattern_tool&#91;2-rectangle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-attached-pattern-public" "Attached pattern public" "Forge native" "ok" "1 passed" >}}

Join an ordinary annular grid to a rounded shell, then cut front ports and edit grid, wall and height.

**Acceptance criteria**

- The exact authored Boolean and sketch owner remain intact; independent volume, post and port stations match throughout saved edits.

Verification ID: `VER-SHAPE-ATTACHED-PATTERN-PUBLIC`

Verifies: [`SPEC-SHAPE-ATTACHED-PATTERN-TOOL`](#spec-shape-attached-pattern-tool), [`BKS-SC-SHAPE-ATTACHED-PATTERN-TOOL`](#bks-sc-shape-attached-pattern-tool)

Owner: integration.forge

Test: **[TEST-SHAPE-ATTACHED-PATTERN-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_attached_pattern_tool.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_attached_pattern_tool.py::test_ordinary_annular_grid_followup_ports | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-cylinder-plan" "Symbolic cylinder plan" "Backend unit" "ok" "18 passed" >}}

Plan a singular immediate moved-cylinder join repeat with signed axes, one or several moves, and independent or unsupported source uses.

**Acceptance criteria**

- Original intent is unchanged; exactly one receiver-bound cylinder preserves the coordinate expression and seed identity.
- Shared chain nodes, unsupported source selection and copies are refused before CAD; linked occurrences and unrelated ordinary joins retain existing behavior.

Verification ID: `VER-SHAPE-SYMBOLIC-CYLINDER-PLAN`

Verifies: [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat), [`BKS-SC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#bks-sc-shape-symbolic-cylinder-repeat)

Owner: unit.backend

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_plan&#91;False-Z&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_plan&#91;False-axis1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_plan&#91;True-Z&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_plan&#91;True-axis1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-SHARED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py#L97)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_shared_member&#91;False-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_shared_member&#91;False-inner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_shared_member&#91;False-outer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_shared_member&#91;True-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_shared_member&#91;True-inner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_shared_member&#91;True-outer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-COPY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py#L117)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_copy_and_link | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-LIMITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py#L150)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_limits&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_limits&#91;group&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_limits&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_limits&#91;other-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_limits&#91;painted-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_symbolic_cylinder_repeat_limits&#91;reverse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-NO-DEMAND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py#L185)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_cylinder_repeat_plan.py::test_unselected_symbolic_cylinder_retains_ordinary_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-cylinder-geometry" "Symbolic cylinder geometry" "SolidCraft native" "ok" "2 passed" >}}

Execute neutral moved-cylinder grids along both signed Z axes and measure saved count, pitch, plate and cylinder edits.

**Acceptance criteria**

- One closed receiver and one observed cylinder feature followed by its repeat; independent bounds, volume and surface stations agree throughout count growth, shrink and reopening.

Verification ID: `VER-SHAPE-SYMBOLIC-CYLINDER-GEOMETRY`

Verifies: [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat), [`BKS-SC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#bks-sc-shape-symbolic-cylinder-repeat)

Owner: integration.backend.solidcraft

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_symbolic_cylinder_repeat.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_symbolic_cylinder_repeat.py::test_symbolic_cylinder_repeat&#91;Z&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_cylinder_repeat.py::test_symbolic_cylinder_repeat&#91;axis1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-cylinder-public" "Symbolic cylinder public" "Forge native" "ok" "1 passed" >}}

Generate a component with successive public spacer patterns and six later through bores; edit PCB length and spacer height and reopen.

**Acceptance criteria**

- Preserve one component-owned receiver and distinct applied pattern sources; measured volume, bounds, station tops and bore walls agree after edits and reopening.

Verification ID: `VER-SHAPE-SYMBOLIC-CYLINDER-PUBLIC`

Verifies: [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat), [`BKS-SC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#bks-sc-shape-symbolic-cylinder-repeat)

Owner: integration.forge

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_symbolic_cylinder_repeat.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_symbolic_cylinder_repeat.py::test_successive_symbolic_cylinder_patterns | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-cylinder-busprint" "Symbolic cylinder busprint" "Forge native" "ok" "1 passed" >}}

Use the pinned catalog BusPrint base and dimensions with only spacer construction replaced by two cylinder joins and their applied rectangular patterns; retain the connector openings, notch, six bores and appearance. Edit PCB length from 64 to 68 and back, saving and reopening each state.

**Acceptance criteria**

- Two cylinder joins and four distinct feature repeats produce one closed receiver with independent catalog volume and bounds; all six cylindrical walls and through-bore rays match the independently derived stations; appearance is preserved.

Verification ID: `VER-SHAPE-SYMBOLIC-CYLINDER-BUSPRINT`

Verifies: [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat), [`BKS-SC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#bks-sc-shape-symbolic-cylinder-repeat)

Owner: integration.forge

Test: **[TEST-SHAPE-SYMBOLIC-CYLINDER-BUSPRINT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_symbolic_cylinder_repeat.py#L266)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_symbolic_cylinder_repeat.py::test_busprint_base_symbolic_spacers | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-pattern-plan" "Symbolic pattern plan" "Backend unit" "ok" "25 passed" >}}

Plan ordinary moved-cylinder pattern joins and cuts, signed axes and multiple moves, independent references and unsupported grids.

**Acceptance criteria**

- Preserve exact authored identities and serialization, symbolic center and receiver-bound seed and repeat; compare the established explicit join.
- Reject independently used tool and move nodes, copies, unsupported grids and composite feature selection; retain independent terminal and linked occurrence behavior.

Verification ID: `VER-SHAPE-SYMBOLIC-PATTERN-PLAN`

Verifies: [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool), [`BKS-SC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#bks-sc-shape-symbolic-pattern-tool)

Owner: unit.backend

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;False-Z-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;False-Z-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;False-axis1-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;False-axis1-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;True-Z-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;True-Z-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;True-axis1-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_ordinary_plan&#91;True-axis1-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-OWNERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py#L102)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;False-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;False-inner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;False-outer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;False-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;True-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;True-inner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;True-outer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_shared_member&#91;True-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-REFERENCES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py#L123)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_references_and_independent_control | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-LIMITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py#L167)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;intersect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;named-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;other-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;painted-inner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;reverse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;selected-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_symbolic_pattern_tool_plan.py::test_symbolic_pattern_scope&#91;shifted-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-pattern-geometry" "Symbolic pattern geometry" "SolidCraft native" "ok" "8 passed" >}}

Execute neutral ordinary cylinder pattern joins and cuts, signed axes, overlap and outside original cuts; measure saved parameter edits.

**Acceptance criteria**

- The exact observed cylinder feature and pattern leave one closed receiver with independently predicted volume, bounds and surface stations through count, pitch, position and dimension edits and reopening.

Verification ID: `VER-SHAPE-SYMBOLIC-PATTERN-GEOMETRY`

Verifies: [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool), [`BKS-SC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#bks-sc-shape-symbolic-pattern-tool)

Owner: integration.backend.solidcraft

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_grid&#91;Z-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_grid&#91;Z-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_grid&#91;axis1-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_grid&#91;axis1-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-OVERLAP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py#L195)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_overlap_outside&#91;cut-outside-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_overlap_outside&#91;cut-outside-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_overlap_outside&#91;cut-overlap-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_symbolic_pattern_tool.py::test_symbolic_cylinder_overlap_outside&#91;join-overlap-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-pattern-public" "Symbolic pattern public" "Forge native" "ok" "3 passed" >}}

Generate a component using ordinary public patterned cylinder operands with symbolic position and edit the saved geometry.

**Acceptance criteria**

- Preserve original Boolean and ordinary pattern intent, component receiver, feature binding, independent volumes and surface stations after edits and reopening.

Verification ID: `VER-SHAPE-SYMBOLIC-PATTERN-PUBLIC`

Verifies: [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool), [`BKS-SC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#bks-sc-shape-symbolic-pattern-tool)

Owner: integration.forge

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_symbolic_pattern_tool.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_symbolic_pattern_tool.py::test_public_symbolic_pattern_tool&#91;+&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_symbolic_pattern_tool.py::test_public_symbolic_pattern_tool&#91;-&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_public_symbolic_pattern_tool.py::test_public_symbolic_pattern_tool&#91;&#124;&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-symbolic-pattern-busprint" "Symbolic pattern busprint" "Forge native" "ok" "1 passed" >}}

Replace only the spacer construction of the pinned BusPrint base with two ordinary cylinder pattern tools. Reuse the independent S160 geometric oracle and preserve the original applied-spacer test separately.

**Acceptance criteria**

- Two cylinder joins and four distinct feature patterns leave the same closed base, six through bores, appearance, volume and bounds at PCB lengths 64 and 68 mm and after reopening.

Verification ID: `VER-SHAPE-SYMBOLIC-PATTERN-BUSPRINT`

Verifies: [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool), [`BKS-SC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#bks-sc-shape-symbolic-pattern-tool)

Owner: integration.forge

Test: **[TEST-SHAPE-SYMBOLIC-PATTERN-BUSPRINT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_symbolic_cylinder_repeat.py#L283)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_symbolic_cylinder_repeat.py::test_busprint_base_ordinary_symbolic_spacers | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-intent" "Joint cut intent" "Frontend unit" "ok" "3 passed" >}}

Construct a joint cut with reverse-authored target order, independent witness and equal-valued distinct targets.

**Acceptance criteria**

- Retain the exact ordered target and tool identities, consume only selected roots, and discover the cutting parameter.
- Equal geometry authored separately retains distinct target identities.

Verification ID: `VER-SHAPE-JOINT-CUT-INTENT`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), `booleans.joint_cut`

Owner: unit.frontend

Test: **[TEST-JOINT-CUT-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_replaces_exact_roots_once | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L48)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_equal_geometry_keeps_distinct_authored_targets&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_equal_geometry_keeps_distinct_authored_targets&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-rejection" "Joint cut rejection" "Frontend unit" "ok" "54 passed" >}}

Attempt invalid selections, stale roots, cross-owner and shared dependencies, metadata, named capture and scalar continuation.

**Acceptance criteria**

- Reject the invalid operation without changing collected roots, existing metadata or named feature capture.
- Reject scalar use of a terminal result without choosing a body or changing its intent.

Verification ID: `VER-SHAPE-JOINT-CUT-REJECTION`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), `booleans.joint_cut`

Owner: unit.frontend

Test: **[TEST-JOINT-CUT-SELECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L79)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;bad-tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;repeat&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;single&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_invalid_joint_selection_keeps_scope&#91;wrong-type&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-STALE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L104)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_requires_current_roots&#91;stale-target&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_requires_current_roots&#91;stale-tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_requires_current_roots&#91;untracked&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L125)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_cross_owner_joint_cut_keeps_both_scopes | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-METADATA](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L145)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_keeps_operand_metadata_on_rejection&#91;False-configured&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_keeps_operand_metadata_on_rejection&#91;False-edited&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_keeps_operand_metadata_on_rejection&#91;True-configured&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_keeps_operand_metadata_on_rejection&#91;True-edited&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-ANCESTRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L180)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_rejects_shared_material_ancestry&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_rejects_shared_material_ancestry&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-CAPTURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L196)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_cannot_capture_named_feature | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-ROLLBACK](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L217)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_cut_rolls_back_failed_registration | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-TERMINAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_joint_cut_authoring.py#L280)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;appearance&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;at&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;back&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;bottom&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;configure&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;draft&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;front&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;intersect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;joint-target&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;joint-tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;material&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;move&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;origin&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;rename&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;rotate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;segments&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;set&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;shell&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;top&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;union&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_joint_cut_authoring.py::test_joint_result_is_not_a_scalar_operand&#91;vertices&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-ir" "Joint cut ir" "Backend unit" "ok" "13 passed" >}}

Construct the neutral joint operation directly and inspect exact ordered dependencies and references.

**Acceptance criteria**

- Preserve all target and tool identities, parameters and neutral serialization without a privileged receiver or scalar datum.
- Reject repeated operands or independent reuse of consumed material dependencies.

Verification ID: `VER-SHAPE-JOINT-CUT-IR`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-IR-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L52)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_has_no_privileged_receiver | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-IR-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L85)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_invalid_authored_dependencies&#91;empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_invalid_authored_dependencies&#91;list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_invalid_authored_dependencies&#91;repeat&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_invalid_authored_dependencies&#91;single&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_invalid_authored_dependencies&#91;tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-IR-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L103)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_equal_distinct_targets_are_not_duplicate_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-IR-REUSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L121)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_independent_reuse&#91;joint&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_independent_reuse&#91;other-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_independent_reuse&#91;other-owner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_independent_reuse&#91;target&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_independent_reuse&#91;tool&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-IR-ANCESTOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L315)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_shared_material_ancestor | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-joint-cut-plan" "Shape joint cut plan" "Backend unit" "ok" "2 passed" >}}

Translate neutral fixed participants and bind an independent witness and actual ordered target names.

**Acceptance criteria**

- Plan a single finite cut with exact fixed indices and the ordinary sketch dependency, no scalar target or temporary tool.
- The same terminal result demand applies inside a component.

Verification ID: `VER-SC-SHAPE-JOINT-CUT-PLAN`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-PLAN-ROOT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L140)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_plan_preserves_exact_order_and_terminal_result | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-PLAN-COMPONENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L346)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_component_local_joint_cut_plan_retains_neutral_dependencies | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-joint-cut-scope" "Shape joint cut scope" "Backend unit" "ok" "19 passed" >}}

Plan unsupported target histories, cutter variants and scalar continuation.

**Acceptance criteria**

- Reject the unsupported operation during translation without changing authored neutral serialization.

Verification ID: `VER-SC-SHAPE-JOINT-CUT-SCOPE`

Verifies: [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-SCOPE-HISTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L214)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_scope_rejects_unproven_histories&#91;annotation&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_scope_rejects_unproven_histories&#91;continuation&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_scope_rejects_unproven_histories&#91;owner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_scope_rejects_unproven_histories&#91;pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_scope_rejects_unproven_histories&#91;prior-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_scope_rejects_unproven_histories&#91;singleton-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-SCOPE-TOOL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L256)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;appearance&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;interval&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;offset&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;other-plane&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;primitive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;rotated-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;selected-profile&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;shifted-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;shifted&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;symmetric&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_unproven_tool_families&#91;taper&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-joint-cut-effect" "Shape joint cut effect" "Backend unit" "ok" "39 passed" >}}

Validate synthetic exact cut responses including removed, unchanged and created bodies, foreign effects and invalid definition membership.

**Acceptance criteria**

- Preserve ordered surviving and created members, unrelated material and historical features; consume both exact old results.
- Refuse malformed inventory and unexpected effects or owner changes, including empty definitions.

Verification ID: `VER-SC-SHAPE-JOINT-CUT-EFFECT`

Verifies: [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-EFFECT-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_fixed_participant_contract.py#L129)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_transition_preserves_exact_order&#91;removed0-created0-changed0-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_transition_preserves_exact_order&#91;removed1-created1-changed1-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_transition_preserves_exact_order&#91;removed2-created2-changed2-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_transition_preserves_exact_order&#91;removed3-created3-changed3-expected3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_transition_preserves_exact_order&#91;removed4-created4-changed4-expected4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_transition_preserves_exact_order&#91;removed5-created5-changed5-expected5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-EFFECT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_fixed_participant_contract.py#L187)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes12&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes13&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes14&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes15&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes16&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_fixed_participant_rejects_inconsistent_effects&#91;changes9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-EFFECT-COMPONENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_fixed_participant_contract.py#L285)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_checks_exact_ownership&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_checks_exact_ownership&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-EFFECT-COMPONENT-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_fixed_participant_contract.py#L319)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_refuses_reparenting&#91;completed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_refuses_reparenting&#91;created&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_refuses_reparenting&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_refuses_reparenting&#91;extra-empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_refuses_reparenting&#91;lost-empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_component_fixed_transition_refuses_reparenting&#91;retained&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-JOINT-CUT-EFFECT-ROOT-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_fixed_participant_contract.py#L371)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;completed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;created&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;extra-empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;lost-empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;missing-after&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;missing-before&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_fixed_participant_contract.py::test_root_fixed_transition_refuses_reparenting&#91;retained&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-joint-cut-replay" "Shape joint cut replay" "SolidCraft native" "ok" "14 passed" >}}

Execute neutral fixed cuts and measure geometry and saved dimension, depth and placement edits across root and component ownership.

**Acceptance criteria**

- Measure independent expected volumes, bounds and selected membership after edits and reopening; preserve unaffected bodies and the exact operation identity.
- Verify the applicable split, removal, restoration, initially missed material, mixed primitives, profile and owner controls in their separate cases.

Verification ID: `VER-SC-SHAPE-JOINT-CUT-REPLAY`

Verifies: [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut)

Owner: integration.backend.solidcraft

Test: **[TEST-JOINT-CUT-REPLAY-ROOT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_adapter_replay&#91;False-10-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_adapter_replay&#91;False-10-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_adapter_replay&#91;True-10-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_adapter_replay&#91;True-2-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-JOINT-CUT-REPLAY-NO-CONTACT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L147)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_adapter_without_initial_contact | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-JOINT-CUT-REPLAY-MIXED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L242)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_mixed_primitive_families&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_mixed_primitive_families&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-JOINT-CUT-REPLAY-THREE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L342)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_three_participants_and_completed_owners | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-JOINT-CUT-REPLAY-LINKED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L471)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_component_local_joint_cut_replays&#91;False-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_component_local_joint_cut_replays&#91;False-5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_component_local_joint_cut_replays&#91;True-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_component_local_joint_cut_replays&#91;True-5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-JOINT-CUT-REPLAY-NESTED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L610)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_nested_joint_cut_uses_actual_owner_local_body_identities | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-JOINT-CUT-REPLAY-PROFILE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py#L727)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_joint_cut_replay.py::test_joint_cut_retains_nested_sketch_material_selection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-source" "Joint cut source" "Source integration" "ok" "4 passed" >}}

Compile public joint-cut models from memory and file with implicit, explicit and linked roots; reject a stale operand.

**Acceptance criteria**

- Preserve the selected owner, root order, exact target order and both editable parameters in equivalent neutral models.
- A rejected source reports the original error and the next model has fresh root collection.

Verification ID: `VER-SHAPE-JOINT-CUT-SOURCE`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), `booleans.joint_cut`

Owner: integration.source

Test: **[TEST-JOINT-CUT-COMPILER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_authoring.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_authoring.py::test_joint_cut_candidate_compiler_preserves_roots&#91;explicit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_authoring.py::test_joint_cut_candidate_compiler_preserves_roots&#91;implicit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_authoring.py::test_joint_cut_candidate_compiler_preserves_roots&#91;linked&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-JOINT-CUT-COMPILER-RESET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_authoring.py#L115)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_authoring.py::test_rejected_joint_cut_does_not_leak_compiler_scope | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-authoring" "Joint cut authoring" "Forge native" "ok" "2 passed" >}}

Execute the public joint cut over two 5 by 5 mm blocks at X -10 and 10 mm, with a 2 mm cube witness, at root and in a linked component. Edit positive depth d and height h and reopen.

**Acceptance criteria**

- For d less than h, each block has volume 25(h-d) mm³ and Z bounds from d to h; for d at least h the selected material is empty. The witness stays at 8 mm³.
- Preserve the exact cut binding, selected owner, occurrence poses, feature identity, restored material and neutral serialization across saved edits.

Verification ID: `VER-SHAPE-JOINT-CUT-AUTHORING`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut), `booleans.joint_cut`

Owner: integration.forge

Test: **[TEST-JOINT-CUT-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_joint_cut_authoring_probe.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_joint_cut_authoring_probe.py::test_joint_cut_authoring_replay&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_joint_cut_authoring_probe.py::test_joint_cut_authoring_replay&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-example" "Joint cut example" "Forge native" "ok" "1 passed" >}}

Execute the exact public joint-cut example in SolidCraft and retain the measured evidence.

**Acceptance criteria**

- Two closed 200 mm³ bodies remain, centered at X -10 and 10 mm, with XY sizes of 5 mm and Z bounds from 2 to 10 mm.
- One explicit finite extrusion cut binds exactly the two bodies; no Combine or independent cutting body is produced.

Verification ID: `VER-SHAPE-JOINT-CUT-EXAMPLE`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut), `booleans.joint_cut`

Owner: integration.forge

Test: **[TEST-JOINT-CUT-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_joint_cut_authoring_probe.py#L161)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_joint_cut_authoring_probe.py::test_joint_cut_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-unsupported-backend" "Joint cut unsupported backend" "Backend unit" "ok" "1 passed" >}}

Plan the valid neutral operation with the MitCAD adapter.

**Acceptance criteria**

- Refuse unsupported operation without selecting a scalar receiver or changing neutral serialization.

Verification ID: `VER-SHAPE-JOINT-CUT-UNSUPPORTED-BACKEND`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-UNSUPPORTED-BACKEND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/mitcad/test_mitcad_plan.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/mitcad/test_mitcad_plan.py::test_other_adapter_refuses_neutral_joint_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-joint-cut-linked-ir" "Joint cut linked ir" "Backend unit" "ok" "1 passed" >}}

Validate a joint-cut definition and two linked occurrences, then request a scalar occurrence datum.

**Acceptance criteria**

- Retain one material definition and exact linked source identities; refuse a single-body datum for the joint result.

Verification ID: `VER-SHAPE-JOINT-CUT-LINKED-IR`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-LINKED-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L296)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_linked_occurrences_do_not_duplicate_neutral_material_definition | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-joint-cut-external-reference" "Shape joint cut external reference" "Backend unit" "ok" "1 passed" >}}

Plan a separate sketch extrusion referencing a face of a consumed joint operand.

**Acceptance criteria**

- Refuse the unresolved external dependency before any CAD commands.

Verification ID: `VER-SC-SHAPE-JOINT-CUT-EXTERNAL-REFERENCE`

Verifies: [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut), [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut)

Owner: unit.backend

Test: **[TEST-JOINT-CUT-EXTERNAL-REFERENCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_joint_cut_plan.py#L331)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_joint_cut_plan.py::test_joint_cut_rejects_external_datum_reference_before_execution | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-plane-partition-intent" "Plane partition intent" "Frontend unit" "ok" "1 passed" >}}

Author an exact partition with an unrelated root and an editable plane.

**Acceptance criteria**

- Consume only the exact source and preserve the plane and its parameter unit.

Verification ID: `VER-SHAPE-PLANE-PARTITION-INTENT`

Verifies: [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition), `transformations.split`

Owner: unit.frontend

Test: **[TEST-SPLIT-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_authoring.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_authoring.py::test_split_preserves_exact_source_and_plane | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-plane-partition-rejection" "Plane partition rejection" "Frontend unit" "ok" "7 passed" >}}

Attempt stale and cross-owner sources, invalid planes and scalar continuation.

**Acceptance criteria**

- Refuse invalid intent without changing authored roots or selecting one result member.

Verification ID: `VER-SHAPE-PLANE-PARTITION-REJECTION`

Verifies: [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition)

Owner: unit.frontend

Test: **[TEST-SPLIT-STALE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_authoring.py#L34)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_authoring.py::test_split_rejects_stale_and_invalid_operands | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_authoring.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_authoring.py::test_split_rejects_foreign_owner | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-TERMINAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_authoring.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_authoring.py::test_partition_is_not_a_scalar_body&#91;boolean&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_authoring.py::test_partition_is_not_a_scalar_body&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_authoring.py::test_partition_is_not_a_scalar_body&#91;move&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_authoring.py::test_partition_is_not_a_scalar_body&#91;reuse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_authoring.py::test_partition_is_not_a_scalar_body&#91;split&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-plane-partition-plan" "Shape plane partition plan" "Backend unit" "ok" "1 passed" >}}

Translate neutral stock and witness with a standard plane.

**Acceptance criteria**

- Emit one exact managed partition command with a terminal complete result.

Verification ID: `VER-SC-SHAPE-PLANE-PARTITION-PLAN`

Verifies: [`BKS-SC-SHAPE-PLANE-PARTITION`](#bks-sc-shape-plane-partition)

Owner: unit.backend

Test: **[TEST-SPLIT-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_contract.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_plan_and_exact_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-plane-partition-unsupported-backend" "Plane partition unsupported backend" "Backend unit" "ok" "1 passed" >}}

Plan the same neutral partition with MitCAD.

**Acceptance criteria**

- Refuse unsupported lowering without altering neutral serialization.

Verification ID: `VER-SHAPE-PLANE-PARTITION-UNSUPPORTED-BACKEND`

Verifies: [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition)

Owner: unit.backend

Test: **[TEST-SPLIT-MITCAD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/mitcad/test_mitcad_plan.py#L53)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/mitcad/test_mitcad_plan.py::test_partition_is_not_lowered_as_scalar_on_mitcad | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-plane-partition-effect" "Shape plane partition effect" "Backend unit" "ok" "9 passed" >}}

Validate retained and created identities, malformed effects and foreign membership.

**Acceptance criteria**

- Preserve all observed pieces and exact feature identity; reject unexpected effects.

Verification ID: `VER-SC-SHAPE-PLANE-PARTITION-EFFECT`

Verifies: [`BKS-SC-SHAPE-PLANE-PARTITION`](#bks-sc-shape-plane-partition)

Owner: unit.backend

Test: **[TEST-SPLIT-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_contract.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_retains_every_observed_piece | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-EFFECT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_contract.py#L106)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_invalid_effects&#91;changes6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-EFFECT-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_contract.py#L118)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_contract.py::test_partition_rejects_foreign_definition_membership | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-plane-partition-replay" "Shape plane partition replay" "SolidCraft native" "ok" "4 passed" >}}

Execute a neutral 20 by 8 by h mm box and split at X x; edit h and x and reopen.

**Acceptance criteria**

- Volumes are 8hx and 8h(20-x) mm³, with exact bounds, unchanged witness and feature identity.

Verification ID: `VER-SC-SHAPE-PLANE-PARTITION-REPLAY`

Verifies: [`BKS-SC-SHAPE-PLANE-PARTITION`](#bks-sc-shape-plane-partition)

Owner: integration.backend.solidcraft

Test: **[TEST-SPLIT-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_replay.py#L26)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_replay.py::test_partition_saved_plane_and_height | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SPLIT-CONCAVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_replay.py#L119)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_replay.py::test_partition_concave_changes_cardinality | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SPLIT-LINKED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_replay.py#L216)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_replay.py::test_partition_linked_definition_before_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SPLIT-OBLIQUE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_replay.py#L318)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_replay.py::test_partition_editable_angle | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-plane-partition-example" "Plane partition example" "Forge native" "ok" "1 passed" >}}

Execute the exact documented public example and retain measured evidence.

**Acceptance criteria**

- Two closed 480 mm³ bodies occupy the expected adjacent bounds, with one managed split.

Verification ID: `VER-SHAPE-PLANE-PARTITION-EXAMPLE`

Verifies: [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition), [`BKS-SC-SHAPE-PLANE-PARTITION`](#bks-sc-shape-plane-partition), `transformations.split`

Owner: integration.forge

Test: **[TEST-SPLIT-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_split.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_split.py::test_split_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-plane-partition-source" "Plane partition source" "Source integration" "ok" "3 passed" >}}

Compile equivalent file and memory sources, select a complete result, and compile a linked component and an invalid stale source.

**Acceptance criteria**

- Preserve exact neutral intent, parameter units, selected roots and shared definition ownership.
- Reject consumed source reuse and keep the next compilation independent.

Verification ID: `VER-SHAPE-PLANE-PARTITION-SOURCE`

Verifies: [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition), `transformations.split`

Owner: integration.source

Test: **[TEST-SPLIT-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_source.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_source.py::test_split_file_memory_and_explicit_selection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-SPLIT-LINKED-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_source.py#L46)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_source.py::test_split_public_linked_owner | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-SPLIT-SOURCE-REJECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_source.py#L71)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_source.py::test_rejected_partition_does_not_leak_roots | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-intent" "Scale intent" "Frontend unit" "ok" "1 passed" >}}

Author anisotropic scale on exact stock with a symbolic factor and witness.

**Acceptance criteria**

- Preserve the same-receiver lineage, source name, fixed pivot and unitless factor.

Verification ID: `VER-SHAPE-SCALE-INTENT`

Verifies: [`SPEC-SHAPE-SCALE`](#spec-shape-scale), `transformations.scale`

Owner: unit.frontend

Test: **[TEST-SCALE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_authoring.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_authoring.py::test_scale_preserves_symbolic_factors_and_source | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-rejection" "Scale rejection" "Frontend unit" "ok" "16 passed" >}}

Supply invalid factors and pivots, wrong units, stale or foreign sources and deferred continuation.

**Acceptance criteria**

- Reject invalid intent and unit roles; preserve the owner collection for rejected authoring operations.

Verification ID: `VER-SHAPE-SCALE-REJECTION`

Verifies: [`SPEC-SHAPE-SCALE`](#spec-shape-scale)

Owner: unit.frontend

Test: **[TEST-SCALE-FACTOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_authoring.py#L40)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;factor5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;factor6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_factors&#91;nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-PIVOT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_authoring.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_pivot&#91;origin0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_pivot&#91;origin1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_invalid_pivot&#91;origin2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-UNIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_authoring.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_length_factor | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_authoring.py#L82)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_authoring.py::test_scale_rejects_foreign_or_stale_source | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-TERMINAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_authoring.py#L103)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_authoring.py::test_initial_scale_refuses_unverified_continuation&#91;at&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_initial_scale_refuses_unverified_continuation&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_initial_scale_refuses_unverified_continuation&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_authoring.py::test_initial_scale_refuses_unverified_continuation&#91;reuse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-scale-plan" "Shape scale plan" "Backend unit" "ok" "5 passed" >}}

Plan exact uniform and XYZ scaling, unsupported source histories and numeric limits.

**Acceptance criteria**

- Emit one managed scale on a stable scalar source with preserved factor expressions; reject unsupported planning.

Verification ID: `VER-SC-SHAPE-SCALE-PLAN`

Verifies: [`BKS-SC-SHAPE-SCALE`](#bks-sc-shape-scale)

Owner: unit.backend

Test: **[TEST-SCALE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_plan_preserves_exact_binding&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_plan_preserves_exact_binding&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-RANGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L46)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_adapter_rejects_numeric_limits&#91;1000000.0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_adapter_rejects_numeric_limits&#91;1e-09&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-SOURCE-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L57)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_adapter_rejects_unverified_source | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-unsupported-backend" "Scale unsupported backend" "Backend unit" "ok" "1 passed" >}}

Request a MitCAD plan of the valid neutral scale.

**Acceptance criteria**

- Refuse unsupported execution without changing neutral intent.

Verification ID: `VER-SHAPE-SCALE-UNSUPPORTED-BACKEND`

Verifies: [`SPEC-SHAPE-SCALE`](#spec-shape-scale)

Owner: unit.backend

Test: **[TEST-SCALE-MITCAD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/mitcad/test_mitcad_plan.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/mitcad/test_mitcad_plan.py::test_scale_is_not_lowered_on_mitcad | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-scale-effect" "Shape scale effect" "Backend unit" "ok" "9 passed" >}}

Validate exact receiver and feature effects, malformed responses and wrong definition membership.

**Acceptance criteria**

- Retain the same receiver and feature; permit unchanged response only for identity and reject unexpected effects.

Verification ID: `VER-SC-SHAPE-SCALE-EFFECT`

Verifies: [`BKS-SC-SHAPE-SCALE`](#bks-sc-shape-scale)

Owner: unit.backend

Test: **[TEST-SCALE-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L138)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_receiver_identity&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_receiver_identity&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-EFFECT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L163)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_unexpected_effects&#91;changes0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_unexpected_effects&#91;changes1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_unexpected_effects&#91;changes2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_unexpected_effects&#91;changes3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_unexpected_effects&#91;changes4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_unexpected_effects&#91;changes5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-EFFECT-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L173)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_rejects_wrong_owner | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-scale-replay" "Shape scale replay" "SolidCraft native" "ok" "5 passed" >}}

Scale asymmetric stock, edit factors, position, dimensions and linked occurrence pose; reopen and recover invalid edits.

**Acceptance criteria**

- Exact affine bounds and determinant-scaled volume, unchanged witness and occurrence ownership, same managed feature.

Verification ID: `VER-SC-SHAPE-SCALE-REPLAY`

Verifies: [`BKS-SC-SHAPE-SCALE`](#bks-sc-shape-scale)

Owner: integration.backend.solidcraft

Test: **[TEST-SCALE-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_scale_replay.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_scale_replay.py::test_scale_fixed_pivot_replay&#91;False-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_replay.py::test_scale_fixed_pivot_replay&#91;False-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_replay.py::test_scale_fixed_pivot_replay&#91;True-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_replay.py::test_scale_fixed_pivot_replay&#91;True-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SCALE-LINKED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_scale_replay.py#L134)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_scale_replay.py::test_scale_shared_definition_before_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-example" "Scale example" "Forge native" "ok" "1 passed" >}}

Execute the documented anisotropic 20 by 10 by 4 mm box example.

**Acceptance criteria**

- One closed 40 by 5 by 4 mm body of 800 mm³, one managed scale and exact neutral intent.

Verification ID: `VER-SHAPE-SCALE-EXAMPLE`

Verifies: [`SPEC-SHAPE-SCALE`](#spec-shape-scale), [`BKS-SC-SHAPE-SCALE`](#bks-sc-shape-scale), `transformations.scale`

Owner: integration.forge

Test: **[TEST-SCALE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_scale.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_scale.py::test_scale_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-source" "Scale source" "Source integration" "ok" "2 passed" >}}

Compile equivalent file and memory source, select the scaled result and reject stale reuse.

**Acceptance criteria**

- Exact neutral serialization and independent length and unitless parameter roles; fresh root collection after rejection.

Verification ID: `VER-SHAPE-SCALE-SOURCE`

Verifies: [`SPEC-SHAPE-SCALE`](#spec-shape-scale), `transformations.scale`

Owner: integration.source

Test: **[TEST-SCALE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_scale_source.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_scale_source.py::test_scale_file_memory_and_explicit_selection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-SCALE-SOURCE-REJECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_scale_source.py#L43)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_scale_source.py::test_scale_stale_source_does_not_leak_roots | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-composition-intent" "Scale composition intent" "Frontend unit" "ok" "2 passed" >}}

Author a symbolic scale, move, repeated scale and rotate chain.

**Acceptance criteria**

- Retain the exact source identities, inferred or explicit units and affine authored origin.

Verification ID: `VER-SHAPE-SCALE-COMPOSITION-INTENT`

Verifies: [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition), `transformations.scale`

Owner: unit.frontend

Test: **[TEST-SCALE-COMPOSITION-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_composition_authoring.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_composition_authoring.py::test_ordered_scale_transforms_affine_origin&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_ordered_scale_transforms_affine_origin&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-composition-rejection" "Scale composition rejection" "Frontend unit" "ok" "8 passed" >}}

Request unverified downstream consumers or datums after a rigid continuation.

**Acceptance criteria**

- Refuse without changing the owner collection or losing the original guard.

Verification ID: `VER-SHAPE-SCALE-COMPOSITION-REJECTION`

Verifies: [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition)

Owner: unit.frontend

Test: **[TEST-SCALE-COMPOSITION-REJECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_scale_composition_authoring.py#L68)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;at&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;datum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;direct_ir&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;material&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_scale_composition_authoring.py::test_scale_transform_chain_does_not_enable_other_consumers&#91;split&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-scale-composition-plan" "Shape scale composition plan" "Backend unit" "ok" "2 passed" >}}

Plan exact affine origin expressions with independently inferred units.

**Acceptance criteria**

- Preserve the ordered receiver and exact pivot, including explicit derived operand roles.

Verification ID: `VER-SC-SHAPE-SCALE-COMPOSITION-PLAN`

Verifies: [`BKS-SC-SHAPE-SCALE-COMPOSITION`](#bks-sc-shape-scale-composition)

Owner: unit.backend

Test: **[TEST-SCALE-COMPOSITION-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_composition.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_composition.py::test_scale_chain_uses_derived_rotation_pivot | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SCALE-DERIVED-ROLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_composition.py#L69)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_composition.py::test_derived_length_product_preserves_unit_roles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-composition-unsupported-backend" "Scale composition unsupported backend" "Backend unit" "ok" "1 passed" >}}

Request the scaled and moved shape on MitCAD.

**Acceptance criteria**

- Refuse unsupported lowering without changing the authored geometry.

Verification ID: `VER-SHAPE-SCALE-COMPOSITION-UNSUPPORTED-BACKEND`

Verifies: [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition)

Owner: unit.backend

Test: **[TEST-SCALE-COMPOSITION-MITCAD](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/mitcad/test_mitcad_plan.py#L70)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/mitcad/test_mitcad_plan.py::test_scale_chain_refused_by_mitcad | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-scale-composition-replay" "Shape scale composition replay" "SolidCraft native" "ok" "7 passed" >}}

Execute and edit scale/move/rotate, repeated scale and rotation before scale.

**Acceptance criteria**

- Independent affine corner bounds and determinant volume, unchanged witness and saved feature identities.

Verification ID: `VER-SC-SHAPE-SCALE-COMPOSITION-REPLAY`

Verifies: [`BKS-SC-SHAPE-SCALE-COMPOSITION`](#bks-sc-shape-scale-composition)

Owner: integration.backend.solidcraft

Test: **[TEST-SCALE-COMPOSITION-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_scale_composition.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_scale_then_move_rotate_replay&#91;False-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_scale_then_move_rotate_replay&#91;False-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_scale_then_move_rotate_replay&#91;True-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_scale_then_move_rotate_replay&#91;True-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-SCALE-ROTATE-FIRST](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_scale_composition.py#L187)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_rotate_before_scale_preserves_affine_geometry&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_rotate_before_scale_preserves_affine_geometry&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-SCALE-COMPOSITION-LINKED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_scale_composition.py#L312)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_scale_composition.py::test_scale_transform_chain_shared_definition | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-composition-example" "Scale composition example" "Forge native" "ok" "1 passed" >}}

Execute the documented scaled, translated and rotated box example.

**Acceptance criteria**

- One closed body with bounds (21,-5,-4) to (23,7,4) mm and volume 192 mm³.

Verification ID: `VER-SHAPE-SCALE-COMPOSITION-EXAMPLE`

Verifies: [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition), [`BKS-SC-SHAPE-SCALE-COMPOSITION`](#bks-sc-shape-scale-composition), `transformations.scale`

Owner: integration.forge

Test: **[TEST-SCALE-COMPOSITION-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_scale.py#L46)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_scale.py::test_public_scale_composition_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-scale-composition-source" "Scale composition source" "Source integration" "ok" "1 passed" >}}

Compile equivalent file and memory source with inferred parameters.

**Acceptance criteria**

- Identical neutral serialization, correct units and exact transformed authored origin.

Verification ID: `VER-SHAPE-SCALE-COMPOSITION-SOURCE`

Verifies: [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition), `transformations.scale`

Owner: integration.source

Test: **[TEST-SCALE-COMPOSITION-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_scale_composition_source.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_scale_composition_source.py::test_scale_composition_file_and_memory | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-primitive-scale-plan" "Shape primitive scale plan" "Backend unit" "ok" "5 passed" >}}

Plan all five supported primitive sources.

**Acceptance criteria**

- Preserve the primitive and exact scalar scale operation.

Verification ID: `VER-SC-SHAPE-PRIMITIVE-SCALE-PLAN`

Verifies: [`BKS-SC-SHAPE-PRIMITIVE-SCALE`](#bks-sc-shape-primitive-scale)

Owner: unit.backend

Test: **[TEST-PRIMITIVE-SCALE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_scale_contract.py#L77)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_analytic_source_operation&#91;primitive0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_analytic_source_operation&#91;primitive1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_analytic_source_operation&#91;primitive2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_analytic_source_operation&#91;primitive3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_scale_contract.py::test_scale_preserves_analytic_source_operation&#91;primitive4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-primitive-scale-replay" "Shape primitive scale replay" "SolidCraft native" "ok" "28 passed" >}}

Execute direct and rotated curved primitive scale and oriented anchored axial primitives with saved edits.

**Acceptance criteria**

- Analytic affine support bounds, determinant volume, unchanged witness and managed feature identity.

Verification ID: `VER-SC-SHAPE-PRIMITIVE-SCALE-REPLAY`

Verifies: [`BKS-SC-SHAPE-PRIMITIVE-SCALE`](#bks-sc-shape-primitive-scale)

Owner: integration.backend.solidcraft

Test: **[TEST-PRIMITIVE-SCALE-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_primitive_scale.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;False-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;False-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;False-sphere&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;False-torus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;True-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;True-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;True-sphere&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_saved_replay&#91;True-torus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-PRIMITIVE-SCALE-ROTATED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_primitive_scale.py#L138)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;False-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;False-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;False-sphere&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;False-torus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;True-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;True-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;True-sphere&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_curved_scale_with_oblique_rotations&#91;True-torus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-PRIMITIVE-SCALE-ANCHOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_primitive_scale.py#L305)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;False-False-cone&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;False-False-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;False-False-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;False-True-cone&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;False-True-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;False-True-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;True-False-cone&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;True-False-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;True-False-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;True-True-cone&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;True-True-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_primitive_scale.py::test_oriented_primitive_scale_preserves_bounds_anchor&#91;True-True-frustum&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-primitive-scale-example" "Primitive scale example" "Forge native" "ok" "1 passed" >}}

Execute the documented scaled sphere.

**Acceptance criteria**

- Closed ellipsoid of dimensions 24 by 6 by 12 mm and volume 288 pi mm³.

Verification ID: `VER-SHAPE-PRIMITIVE-SCALE-EXAMPLE`

Verifies: [`SPEC-SHAPE-PRIMITIVE-SCALE`](#spec-shape-primitive-scale), [`BKS-SC-SHAPE-PRIMITIVE-SCALE`](#bks-sc-shape-primitive-scale), `transformations.scale`

Owner: integration.forge

Test: **[TEST-PRIMITIVE-SCALE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_scale.py#L85)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_scale.py::test_public_primitive_scale_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-primitive-scale-source" "Primitive scale source" "Source integration" "ok" "1 passed" >}}

Compile equivalent file and memory sources with symbolic sphere radius and factor.

**Acceptance criteria**

- Exact neutral primitive and scale serialization, independent length and unitless roles.

Verification ID: `VER-SHAPE-PRIMITIVE-SCALE-SOURCE`

Verifies: [`SPEC-SHAPE-PRIMITIVE-SCALE`](#spec-shape-primitive-scale), `transformations.scale`

Owner: integration.source

Test: **[TEST-PRIMITIVE-SCALE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_primitive_scale_source.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_primitive_scale_source.py::test_primitive_scale_file_memory | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-associative-scale-intent" "Associative scale intent" "Frontend unit" "ok" "7 passed" >}}

Author center and vertex selectors and reject unsupported or incomplete selections.

**Acceptance criteria**

- Retain exact source, point intent, origin expressions and parameter roles without consuming rejected sources.

Verification ID: `VER-SHAPE-ASSOCIATIVE-SCALE-INTENT`

Verifies: [`SPEC-SHAPE-ASSOCIATIVE-SCALE`](#spec-shape-associative-scale), `transformations.scale`, `geometry.scalepivot`

Owner: unit.frontend

Test: **[TEST-ASSOCIATIVE-SCALE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_associative_scale_authoring.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_associative_scale_authoring.py::test_associated_scale_authoring | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-INVALID-CORNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_associative_scale_authoring.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_associative_scale_authoring.py::test_scale_vertex_requires_full_corner&#91;bottom_left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_associative_scale_authoring.py::test_scale_vertex_requires_full_corner&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_associative_scale_authoring.py::test_scale_vertex_requires_full_corner&#91;top&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-SOURCE-REFUSAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_associative_scale_authoring.py#L64)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_associative_scale_authoring.py::test_associated_scale_refuses_unsupported_source&#91;boolean_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_associative_scale_authoring.py::test_associated_scale_refuses_unsupported_source&#91;cone_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_associative_scale_authoring.py::test_associated_scale_refuses_unsupported_source&#91;sphere_vertex&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-associative-scale-plan" "Shape associative scale plan" "Backend unit" "ok" "9 passed" >}}

Plan typed point selectors, validate incident edges and reject overlength rotation expressions.

**Acceptance criteria**

- Preserve exact receiver, refuse invalid topology and emit no unqualified vertex selector.

Verification ID: `VER-SC-SHAPE-ASSOCIATIVE-SCALE-PLAN`

Verifies: [`BKS-SC-SHAPE-ASSOCIATIVE-SCALE`](#bks-sc-shape-associative-scale)

Owner: unit.backend

Test: **[TEST-ASSOCIATIVE-SCALE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_associative_scale_plan.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_associative_scale_plan&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_associative_scale_plan&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-EXACT-EDGES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_associative_scale_plan.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_scale_vertex_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-EDGE-REFUSAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_associative_scale_plan.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_scale_vertex_invalid_observation&#91;ambiguous&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_scale_vertex_invalid_observation&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_scale_vertex_invalid_observation&#91;missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_scale_vertex_invalid_observation&#91;nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_scale_vertex_invalid_observation&#91;owner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-LENGTH-LIMIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_associative_scale_plan.py#L106)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_associative_scale_plan.py::test_associated_origin_expression_preflight | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-associative-scale-replay" "Shape associative scale replay" "SolidCraft native" "ok" "19 passed" >}}

Replay all original Box corners, repeated pivots and anchored symmetric primitives.

**Acceptance criteria**

- Measure independent bounds, volume, exact Box edges, unchanged witness and saved feature identities.

Verification ID: `VER-SC-SHAPE-ASSOCIATIVE-SCALE-REPLAY`

Verifies: [`BKS-SC-SHAPE-ASSOCIATIVE-SCALE`](#bks-sc-shape-associative-scale)

Owner: integration.backend.solidcraft

Test: **[TEST-ASSOCIATIVE-SCALE-CORNERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_corner.py::test_exact_affine_corner_replay&#91;corner7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-LINKED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_associative_scale_linked.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_linked.py::test_associated_scale_shared_definition&#91;False-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_linked.py::test_associated_scale_shared_definition&#91;False-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_linked.py::test_associated_scale_shared_definition&#91;True-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_linked.py::test_associated_scale_shared_definition&#91;True-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-REPEAT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_associative_scale_repeat.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_repeat.py::test_repeated_associated_pivots&#91;False-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_repeat.py::test_repeated_associated_pivots&#91;False-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_repeat.py::test_repeated_associated_pivots&#91;True-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_repeat.py::test_repeated_associated_pivots&#91;True-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-ASSOCIATIVE-SCALE-SYMMETRIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_associative_scale_symmetric.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_symmetric.py::test_associated_centre_anchored_symmetric_primitive&#91;cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_symmetric.py::test_associated_centre_anchored_symmetric_primitive&#91;sphere&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_associative_scale_symmetric.py::test_associated_centre_anchored_symmetric_primitive&#91;torus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-associative-scale-example" "Associative scale example" "Forge native" "ok" "1 passed" >}}

Execute the documented Box corner and center scale example.

**Acceptance criteria**

- One closed body with bounds (5,5,2) to (25,10,4) mm and volume 200 mm³.

Verification ID: `VER-SHAPE-ASSOCIATIVE-SCALE-EXAMPLE`

Verifies: [`SPEC-SHAPE-ASSOCIATIVE-SCALE`](#spec-shape-associative-scale), [`BKS-SC-SHAPE-ASSOCIATIVE-SCALE`](#bks-sc-shape-associative-scale), `transformations.scale`

Owner: integration.forge

Test: **[TEST-ASSOCIATIVE-SCALE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_scale.py#L121)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_scale.py::test_public_associative_scale_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-associative-scale-source" "Associative scale source" "Source integration" "ok" "1 passed" >}}

Compile equivalent file and memory sources with two associated pivots.

**Acceptance criteria**

- Preserve exact neutral selectors, inferred parameter roles and transformed authored origin.

Verification ID: `VER-SHAPE-ASSOCIATIVE-SCALE-SOURCE`

Verifies: [`SPEC-SHAPE-ASSOCIATIVE-SCALE`](#spec-shape-associative-scale), `transformations.scale`

Owner: integration.source

Test: **[TEST-ASSOCIATIVE-SCALE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_associative_scale_source.py#L28)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_associative_scale_source.py::test_associative_scale_file_and_memory | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-retention-intent" "Split retention intent" "Frontend unit" "ok" "5 passed" >}}

Author explicit retention, default BOTH and invalid modes.

**Acceptance criteria**

- Preserve exact source, default serialization and atomic rejection.

Verification ID: `VER-SHAPE-SPLIT-RETENTION-INTENT`

Verifies: [`SPEC-SHAPE-SPLIT-RETENTION`](#spec-shape-split-retention), `transformations.split`

Owner: unit.frontend

Test: **[TEST-KEEP-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_retention_authoring.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_intent&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_intent&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_intent&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-KEEP-TERMINAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_retention_authoring.py#L41)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_stays_terminal&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_stays_terminal&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-retention-effect" "Shape split retention effect" "Backend unit" "ok" "2 passed" >}}

Validate retained and discarded members and exact removal effects.

**Acceptance criteria**

- Reject invalid membership, effects or feature identities.

Verification ID: `VER-SC-SHAPE-SPLIT-RETENTION-EFFECT`

Verifies: [`BKS-SC-SHAPE-SPLIT-RETENTION`](#bks-sc-shape-split-retention)

Owner: unit.backend

Test: **[TEST-KEEP-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L35)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_effect&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_effect&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-retention-replay" "Shape split retention replay" "SolidCraft native" "ok" "8 passed" >}}

Measure both retained sides with editable angle, offset and moved stock.

**Acceptance criteria**

- Preserve independent oriented bounds and volumes, witness and feature identities through reopening.

Verification ID: `VER-SC-SHAPE-SPLIT-RETENTION-REPLAY`

Verifies: [`BKS-SC-SHAPE-SPLIT-RETENTION`](#bks-sc-shape-split-retention)

Owner: integration.backend.solidcraft

Test: **[TEST-KEEP-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_oriented_convex_side&#91;False--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_oriented_convex_side&#91;False-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_oriented_convex_side&#91;True--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_oriented_convex_side&#91;True-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-KEEP-LINKED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py#L162)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_convex_side_in_shared_definition&#91;False--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_convex_side_in_shared_definition&#91;False-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_convex_side_in_shared_definition&#91;True--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_retain_convex_side_in_shared_definition&#91;True-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-retention-plan" "Shape split retention plan" "Backend unit" "ok" "7 passed" >}}

Plan each retention mode and reject unqualified SolidCraft source geometry.

**Acceptance criteria**

- Preserve exact terminal binding, mode and wire command without executing unsupported geometry.

Verification ID: `VER-SC-SHAPE-SPLIT-RETENTION-PLAN`

Verifies: [`BKS-SC-SHAPE-SPLIT-RETENTION`](#bks-sc-shape-split-retention)

Owner: unit.backend

Test: **[TEST-KEEP-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L91)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_plan&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_plan&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_plan&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-KEEP-REJECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L117)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_rejects_unqualified_primitive&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_rejects_unqualified_primitive&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-KEEP-CONCAVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L129)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_rejects_dynamic_side_membership&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retention_rejects_dynamic_side_membership&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-retention-source" "Split retention source" "Source integration" "ok" "3 passed" >}}

Compile equivalent file and memory source for every retention mode.

**Acceptance criteria**

- Preserve exact source, explicit mode, default serialization and parameter units.

Verification ID: `VER-SHAPE-SPLIT-RETENTION-SOURCE`

Verifies: [`SPEC-SHAPE-SPLIT-RETENTION`](#spec-shape-split-retention), `transformations.split`

Owner: integration.source

Test: **[TEST-KEEP-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_source.py#L87)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_source.py::test_retention_file_and_memory&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_split_source.py::test_retention_file_and_memory&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_split_source.py::test_retention_file_and_memory&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-retention-example" "Split retention example" "Forge native" "ok" "1 passed" >}}

Execute the documented positive-side partition of a box.

**Acceptance criteria**

- One closed body with bounds (0,-4,0) to (10,4,6) mm and volume 480 mm³.

Verification ID: `VER-SHAPE-SPLIT-RETENTION-EXAMPLE`

Verifies: [`SPEC-SHAPE-SPLIT-RETENTION`](#spec-shape-split-retention), [`BKS-SC-SHAPE-SPLIT-RETENTION`](#bks-sc-shape-split-retention), `transformations.split`

Owner: integration.forge

Test: **[TEST-KEEP-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_split.py#L45)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_split.py::test_retention_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-move-intent" "Split move intent" "Frontend unit" "ok" "2 passed" >}}

Author retained Move chains and reject stale, foreign or restricted use.

**Acceptance criteria**

- Preserve exact ordered source ownership and reject unsupported operations atomically.

Verification ID: `VER-SHAPE-SPLIT-MOVE-INTENT`

Verifies: [`SPEC-SHAPE-SPLIT-MOVE`](#spec-shape-split-move), `transformations.split`, `transformations.move`

Owner: unit.frontend

Test: **[TEST-KEEP-MOVE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_retention_authoring.py#L65)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_move_chain&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_retention_authoring.py::test_retention_move_chain&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-move-plan" "Shape split move plan" "Backend unit" "ok" "4 passed" >}}

Plan relative Move on both retained modes and reject other consumers.

**Acceptance criteria**

- Bind exact prior result indices and preserve the neutral model.

Verification ID: `VER-SC-SHAPE-SPLIT-MOVE-PLAN`

Verifies: [`BKS-SC-SHAPE-SPLIT-MOVE`](#bks-sc-shape-split-move)

Owner: unit.backend

Test: **[TEST-KEEP-MOVE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L151)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retained_move_plan&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retained_move_plan&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-KEEP-MOVE-BOTH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L189)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_complete_partition_move_is_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-KEEP-MOVE-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_retention_contract.py#L201)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_retention_contract.py::test_retained_move_effect | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-move-source" "Split move source" "Source integration" "ok" "2 passed" >}}

Compile equivalent retained Move source from file and memory.

**Acceptance criteria**

- Preserve both partition and Move dependencies and parameter units.

Verification ID: `VER-SHAPE-SPLIT-MOVE-SOURCE`

Verifies: [`SPEC-SHAPE-SPLIT-MOVE`](#spec-shape-split-move), `transformations.split`, `transformations.move`

Owner: integration.source

Test: **[TEST-KEEP-MOVE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_source.py#L117)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_source.py::test_retained_move_file_and_memory&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_split_source.py::test_retained_move_file_and_memory&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-move-replay" "Shape split move replay" "SolidCraft native" "ok" "2 passed" >}}

Measure both retained sides after successive symbolic and literal moves.

**Acceptance criteria**

- Preserve independent volumes, translated bounds and feature identities through saved edits.

Verification ID: `VER-SC-SHAPE-SPLIT-MOVE-REPLAY`

Verifies: [`BKS-SC-SHAPE-SPLIT-MOVE`](#bks-sc-shape-split-move)

Owner: integration.backend.solidcraft

Test: **[TEST-KEEP-MOVE-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py#L330)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_move_retained_convex_side&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_retention_replay.py::test_move_retained_convex_side&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-move-example" "Split move example" "Forge native" "ok" "1 passed" >}}

Execute the documented relative Move after retaining one side.

**Acceptance criteria**

- One closed 480 mm³ body with bounds (0,11,0) to (10,19,6) mm.

Verification ID: `VER-SHAPE-SPLIT-MOVE-EXAMPLE`

Verifies: [`SPEC-SHAPE-SPLIT-MOVE`](#spec-shape-split-move), [`BKS-SC-SHAPE-SPLIT-MOVE`](#bks-sc-shape-split-move), `transformations.split`, `transformations.move`

Owner: integration.forge

Test: **[TEST-KEEP-MOVE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_split.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_split.py::test_retention_move_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-roles-ir" "Split roles ir" "IR unit" "ok" "4 passed" >}}

Construct exact producer and side references, validate owner accounting and serialize independent partitions.

**Acceptance criteria**

- Preserve one producer declaration per identity and both oriented roles.
- Reject partial, duplicate, foreign, overlapping or unsupported material use.

Verification ID: `VER-SHAPE-SPLIT-ROLES-IR`

Verifies: [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles)

Owner: unit.ir

Test: **[TEST-SPLIT-ROLE-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_split_roles.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_split_roles.py::test_role_identity_and_serialization&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_split_roles.py::test_role_identity_and_serialization&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-ROLE-DEPENDENCIES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_split_roles.py#L55)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_split_roles.py::test_role_parameter_dependencies | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-ROLE-REFUSALS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_split_roles.py#L82)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_split_roles.py::test_invalid_role_ownership | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-roles-intent" "Split roles intent" "Frontend unit" "ok" "3 passed" >}}

Read stable semantic side views and consume them through ordered Move.

**Acceptance criteria**

- Preserve both current roots, refuse stale or foreign use and roll back failed authoring.

Verification ID: `VER-SHAPE-SPLIT-ROLES-INTENT`

Verifies: [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles), `transformations.split`, `transformations.move`

Owner: unit.frontend

Test: **[TEST-SPLIT-ROLE-AUTHOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_roles_authoring.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_roles_authoring.py::test_side_views_and_moves&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_split_roles_authoring.py::test_side_views_and_moves&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-ROLE-ATOMIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_split_roles_authoring.py#L52)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_split_roles_authoring.py::test_side_activation_is_atomic | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-roles-source" "Split roles source" "Source integration" "ok" "4 passed" >}}

Compile equivalent file and memory source and reject incomplete selection.

**Acceptance criteria**

- Preserve deterministic shared producer identity, independent side moves and parameter units.

Verification ID: `VER-SHAPE-SPLIT-ROLES-SOURCE`

Verifies: [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles), `transformations.split`

Owner: integration.source

Test: **[TEST-SPLIT-ROLE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_roles_source.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_roles_source.py::test_role_source_equivalence | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-SPLIT-ROLE-SELECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_split_roles_source.py#L40)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_split_roles_source.py::test_explicit_partial_or_stale_role_selection&#91;left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_split_roles_source.py::test_explicit_partial_or_stale_role_selection&#91;parts&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_split_roles_source.py::test_explicit_partial_or_stale_role_selection&#91;right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-roles-plan" "Shape split roles plan" "Backend unit" "ok" "7 passed" >}}

Plan exact producer roles and ordered Move without issuing CAD commands.

**Acceptance criteria**

- One split per producer; correct target roles and final roots, with no arbitrary body selection.
- Reject malformed role transitions and unsupported source families.

Verification ID: `VER-SC-SHAPE-SPLIT-ROLES-PLAN`

Verifies: [`BKS-SC-SHAPE-SPLIT-ROLES`](#bks-sc-shape-split-roles)

Owner: unit.backend

Test: **[TEST-SPLIT-ROLE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_roles_contract.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_one_split_for_two_independent_moves&#91;False-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_one_split_for_two_independent_moves&#91;False-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_one_split_for_two_independent_moves&#91;True-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_one_split_for_two_independent_moves&#91;True-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-ROLE-SIBLING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_roles_contract.py#L143)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_untouched_sibling_and_ordered_continuation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-ROLE-PRODUCERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_roles_contract.py#L160)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_independent_producers_are_not_deduplicated | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SPLIT-ROLE-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_split_roles_contract.py#L186)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_split_roles_contract.py::test_role_transition_and_scope_refusals | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shape-split-roles-replay" "Shape split roles replay" "SolidCraft native" "ok" "9 passed" >}}

Measure independent side moves with editable plane, source and distances in root and shared definitions.

**Acceptance criteria**

- One split per producer; both sides and unrelated material survive with exact oriented geometry and saved feature identities.

Verification ID: `VER-SC-SHAPE-SPLIT-ROLES-REPLAY`

Verifies: [`BKS-SC-SHAPE-SPLIT-ROLES`](#bks-sc-shape-split-roles)

Owner: integration.backend.solidcraft

Test: **[TEST-SPLIT-ROLES-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;False-order0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;False-order1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;False-order2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;False-order3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;True-order0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;True-order1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;True-order2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_move_independent_roles&#91;True-order3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-SPLIT-ROLES-TWINS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py#L194)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_split_roles_replay.py::test_independent_equal_partitions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-split-roles-example" "Split roles example" "Forge native" "ok" "1 passed" >}}

Execute the documented independent side moves.

**Acceptance criteria**

- Two closed 480 mm³ bodies, one partition and two independent moves without removal.

Verification ID: `VER-SHAPE-SPLIT-ROLES-EXAMPLE`

Verifies: [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles), [`BKS-SC-SHAPE-SPLIT-ROLES`](#bks-sc-shape-split-roles), `transformations.split`, `transformations.move`

Owner: integration.forge

Test: **[TEST-SPLIT-ROLES-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_split.py#L119)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_split.py::test_independent_split_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-operation-objects" "Operation objects" "IR unit" "ok" "1 passed" >}}

Inspect one primitive through cut, Hole, applied repeat, Chamfer and Move.

**Acceptance criteria**

- Original operation identities, receiver order, tool isolation, exact operands and copy boundary agree without serialized duplicate history.

Verification ID: `VER-SHAPE-OPERATION-OBJECTS`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: unit.ir

Test: **[TEST-SHAPE-OPERATION-OBJECTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_receiver_history.py#L579)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_receiver_history.py::test_shape_owns_original_operations_and_operands | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-operation-roles" "Operation roles" "IR unit" "ok" "1 passed" >}}

Inspect an equal-status joint cut and the two roles of a separate partition.

**Acceptance criteria**

- Target identities and order remain distinct; both partition roles reference the same producing operation.

Verification ID: `VER-SHAPE-OPERATION-ROLES`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: unit.ir

Test: **[TEST-SHAPE-OPERATION-ROLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_receiver_history.py#L622)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_receiver_history.py::test_operation_roles_do_not_duplicate_partition_producer | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-profile-origin" "Profile origin" "Frontend unit" "ok" "3 passed" >}}

Inspect Extrude, Revolve and Loft through Hole, applied repeat, named modifier and copy using the common source collection.

**Acceptance criteria**

- Exact ordered profile sources and receiver path survive; definition discovery is separate from binding across the copy boundary.

Verification ID: `VER-SHAPE-PROFILE-ORIGIN`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: unit.frontend

Test: **[TEST-SHAPE-PROFILE-ORIGIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_named_references.py#L133)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_named_references.py::test_generic_profile_origin_and_ordered_sources&#91;extrude&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_named_references.py::test_generic_profile_origin_and_ordered_sources&#91;loft&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_named_references.py::test_generic_profile_origin_and_ordered_sources&#91;revolve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-profile-ambiguity" "Profile ambiguity" "Frontend unit" "ok" "1 passed" >}}

Inspect distinct Loft sections sharing local names and request a bare named modifier.

**Acceptance criteria**

- The exact sections remain separate and the ambiguous name is rejected.

Verification ID: `VER-SHAPE-PROFILE-AMBIGUITY`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: unit.frontend

Test: **[TEST-SHAPE-PROFILE-AMBIGUITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_named_references.py#L173)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_named_references.py::test_loft_does_not_merge_equal_names_from_distinct_sections | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-profile-replay" "Profile replay" "Forge native" "ok" "1 passed" >}}

Chamfer the original vertical edge of a named extrusion after an applied blind-hole repeat, save and edit height, bevel and bore dimensions.

**Acceptance criteria**

- One closed receiver has independently calculated volume and bounds after each edit and reopening.

Verification ID: `VER-SHAPE-PROFILE-REPLAY`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: integration.forge

Test: **[TEST-LINEAR-NAMED-RECEIVER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_public_revolved_edges.py#L159)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_revolved_edges.py::test_extruded_named_edge_after_pattern | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-generic-producer" "Generic producer" "IR unit" "ok" "1 passed" >}}

Construct an otherwise independent producer implementing the common operation contract, inspect its ShapeIR and apply a relative Move.

**Acceptance criteria**

- No list of concrete geometry types is needed for construction, history, inspection or ordered Move; unsupported orientation and non-operation input are rejected.

Verification ID: `VER-SHAPE-GENERIC-PRODUCER`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: unit.ir

Test: **[TEST-SHAPE-GENERIC-PRODUCER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_receiver_history.py#L650)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_receiver_history.py::test_shape_accepts_a_new_operation_without_a_concrete_type_list | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shape-sheet-roles" "Sheet roles" "IR unit" "ok" "1 passed" >}}

Inspect one sheet blank through fold, flange, hem and perforation with the common operation collection.

**Acceptance criteria**

- Exact original profile, sheet rule, receiver and selection identities agree with the authored operations; the collection preserves their order without an independent sheet history.

Verification ID: `VER-SHAPE-SHEET-ROLES`

Verifies: [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model)

Owner: unit.ir

Test: **[TEST-SHAPE-SHEET-ROLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_sheet_metal_ir.py#L271)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sheet_metal_ir.py::test_sheet_origin_uses_common_operation_collection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SHAPE-INDEPENDENT`](#spec-shape-independent) | Separate shapes remain separate | — |
| [`SPEC-SHAPE-JOIN`](#spec-shape-join) | Join shapes explicitly | — |
| [`SPEC-SHAPE-CUT-INTERSECT`](#spec-shape-cut-intersect) | Remove or retain shared material | — |
| [`SPEC-SHAPE-PLACE-ON`](#spec-shape-place-on) | Place a shape on another shape | — |
| [`SPEC-SHAPE-REFERENCE-OWNER`](#spec-shape-reference-owner) | References identify their owning shape | — |
| [`SPEC-SHAPE-COMPOSITE-TOP`](#spec-shape-composite-top) | Continue modeling on the top of a joined solid | — |
| [`SPEC-SHAPE-TOP-OFFSET-EDIT`](#spec-shape-top-offset-edit) | Change an attached child's offset | — |
| [`SPEC-SHAPE-PATTERN-TOOL`](#spec-shape-pattern-tool) | Use a rectangular cylinder pattern as a material tool | — |
| [`SPEC-SHAPE-ATTACHED-PATTERN-TOOL`](#spec-shape-attached-pattern-tool) | Join an ordinary pattern of face-attached extrusions | — |
| [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat) | Repeat an applied cylinder with a parameter-dependent position | — |
| [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool) | Use a symbolically moved cylinder pattern as a material tool | — |
| [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut) | Cut several separate shapes with one tool | — |
| [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition) | Partition material by an oriented owner-local plane | — |
| [`SPEC-SHAPE-SCALE`](#spec-shape-scale) | Scale material about a fixed owner-local point | — |
| [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition) | Preserve ordered scale and rigid transformations | — |
| [`SPEC-SHAPE-PRIMITIVE-SCALE`](#spec-shape-primitive-scale) | Scale stable analytic primitives | — |
| [`SPEC-SHAPE-ASSOCIATIVE-SCALE`](#spec-shape-associative-scale) | Scale about a receiver-relative point | — |
| [`SPEC-SHAPE-SPLIT-RETENTION`](#spec-shape-split-retention) | Retain an oriented half-space of a plane partition | — |
| [`SPEC-SHAPE-SPLIT-MOVE`](#spec-shape-split-move) | Move the explicitly retained side of a partition | — |
| [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles) | Preserve independent oriented roles of one complete partition | — |
| [`SPEC-SHAPE-OPERATION-MODEL`](#spec-shape-operation-model) | Preserve one common authored operation graph | — |
| [`BKS-SC-SHAPE-SPLIT-CUT`](#bks-sc-shape-split-cut) | Cut a rectangular solid into two solids | [`SPEC-SHAPE-CUT-INTERSECT`](#spec-shape-cut-intersect) |
| [`BKS-SC-SHAPE-TOP-SELECTION`](#bks-sc-shape-top-selection) | Resolve the selected planar support | [`SPEC-SHAPE-COMPOSITE-TOP`](#spec-shape-composite-top), [`SPEC-SHAPE-REFERENCE-OWNER`](#spec-shape-reference-owner) |
| [`BKS-SC-SHAPE-TOP-ATTACHMENT`](#bks-sc-shape-top-attachment) | Attach to the exact joined receiver | [`SPEC-SHAPE-PLACE-ON`](#spec-shape-place-on), [`SPEC-SHAPE-TOP-OFFSET-EDIT`](#spec-shape-top-offset-edit) |
| [`BKS-SC-SHAPE-PATTERN-TOOL`](#bks-sc-shape-pattern-tool) | Apply an exact cylinder and repeat its material feature | [`SPEC-SHAPE-PATTERN-TOOL`](#spec-shape-pattern-tool) |
| [`BKS-SC-SHAPE-ATTACHED-PATTERN-TOOL`](#bks-sc-shape-attached-pattern-tool) | Repeat the exact attached extrusion on its current receiver | [`SPEC-SHAPE-ATTACHED-PATTERN-TOOL`](#spec-shape-attached-pattern-tool) |
| [`BKS-SC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#bks-sc-shape-symbolic-cylinder-repeat) | Bind the original moved cylinder to its applied repeat | [`SPEC-SHAPE-SYMBOLIC-CYLINDER-REPEAT`](#spec-shape-symbolic-cylinder-repeat) |
| [`BKS-SC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#bks-sc-shape-symbolic-pattern-tool) | Apply the exact moved cylinder and repeat its material feature | [`SPEC-SHAPE-SYMBOLIC-PATTERN-TOOL`](#spec-shape-symbolic-pattern-tool) |
| [`BKS-SC-SHAPE-JOINT-CUT`](#bks-sc-shape-joint-cut) | Apply one finite extrusion to fixed material participants | [`SPEC-SHAPE-JOINT-CUT`](#spec-shape-joint-cut) |
| [`BKS-SC-SHAPE-PLANE-PARTITION`](#bks-sc-shape-plane-partition) | Execute a managed complete material partition | [`SPEC-SHAPE-PLANE-PARTITION`](#spec-shape-plane-partition) |
| [`BKS-SC-SHAPE-SCALE`](#bks-sc-shape-scale) | Execute managed fixed-point scalar material scaling | [`SPEC-SHAPE-SCALE`](#spec-shape-scale) |
| [`BKS-SC-SHAPE-SCALE-COMPOSITION`](#bks-sc-shape-scale-composition) | Execute an ordered affine and rigid transform chain | [`SPEC-SHAPE-SCALE-COMPOSITION`](#spec-shape-scale-composition) |
| [`BKS-SC-SHAPE-PRIMITIVE-SCALE`](#bks-sc-shape-primitive-scale) | Execute analytic primitive rooted affine transformations | [`SPEC-SHAPE-PRIMITIVE-SCALE`](#spec-shape-primitive-scale) |
| [`BKS-SC-SHAPE-ASSOCIATIVE-SCALE`](#bks-sc-shape-associative-scale) | Execute exact receiver-relative Scale pivots | [`SPEC-SHAPE-ASSOCIATIVE-SCALE`](#spec-shape-associative-scale) |
| [`BKS-SC-SHAPE-SPLIT-RETENTION`](#bks-sc-shape-split-retention) | Execute bounded convex split retention | [`SPEC-SHAPE-SPLIT-RETENTION`](#spec-shape-split-retention) |
| [`BKS-SC-SHAPE-SPLIT-MOVE`](#bks-sc-shape-split-move) | Execute relative Move after bounded retention | [`SPEC-SHAPE-SPLIT-MOVE`](#spec-shape-split-move) |
| [`BKS-SC-SHAPE-SPLIT-ROLES`](#bks-sc-shape-split-roles) | Execute two independent oriented partition roles | [`SPEC-SHAPE-SPLIT-ROLES`](#spec-shape-split-roles) |

{{< /forge-details >}}

