---
title: "Transformations"
---


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed**

Source revision: `65940a99031c01b5792153838997848739eaa6a1`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Operations {#transformations}

#### Shape3D.align {#transformations-align}

**Method** — Translate a body until two parallel reference planes coincide.

**Usage**

Make two parallel datum planes coincide.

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
| child | [Reference](../geometry/#geometry-reference) | — | Required | Cardinal reference belonging to this child body.  |

**Returns:** Shape3D. A positioned body without joining or cutting.

**Behavior and limitations**

Use align to place a reference plane of one body at the same position along the normal as a reference plane of another body. Only translation perpendicular to the target plane is performed. The body's orientation and position along the plane remain unchanged.

For example, b.align(a.top, b.top) places the two top planes at the same height without changing the horizontal position of b. It does not join the bodies.

**Requirements.** The references must be cardinal references of the respective primitives, and the two normals must be parallel or opposite. The child reference must belong to the body on which align is called. The target need not be created as a separate solid. Relative positions driven by parameters have not yet been verified for this method.

{{< forge-details "Complete examples" >}}

**align top**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

{{< /forge-details >}}

**align top:** {{< forge-example-link "main" "examples/align_top/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/align_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/align_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/align_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_align_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.align/1.json)

{{< /forge-details >}}

#### Shape3D.at {#transformations-at}

**Method** — Position a body at absolute coordinates.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str &#124; None | — | None | Primitive bounding-box point; None uses the local origin.  |

**Returns:** Shape3D. A positioned body retaining its local origin.

**Behavior and limitations**

Place the body's local origin at the specified X, Y and Z coordinates in millimeters in the owning coordinate system. Unlike move, at specifies the final position, not a displacement from the current position. Unspecified coordinates are zero.

**Alternative anchor.** For a primitive, an explicit anchor selects another point on its bounding box to place at the given coordinates. This does not redefine the body's local origin. For example, at(z=20, anchor=Anchor.BOTTOM) places the bottom bounding-box point at Z=20.

**Combined bodies.** A Boolean result retains the local origin of its left operand, even if SolidCraft chooses a different body internally. Positioning a combined body translates it from that inherited origin. Explicit alternate anchors are not supported for combined bodies.

Coordinates may contain parameter expressions. Primitive placement and ordered translations and rotations preserve the chosen origin and its parameter dependencies. For relative placement against another body, use the separately documented reference methods; their support for parameter-dependent positions is more limited.

{{< forge-details "Complete examples" >}}

**Absolute box**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

**Explicit sphere datum**

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

**Absolute placement of a right-nested union**

```python
from cbpf import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

{{< /forge-details >}}

**Absolute box:** {{< forge-example-link "main" "examples/absolute_box/model.py" >}}

**Explicit sphere datum:** {{< forge-example-link "main" "examples/absolute_sphere/model.py" >}}

**Absolute placement of a right-nested union:** {{< forge-example-link "main" "examples/absolute_composite/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/absolute_composite/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/absolute_composite/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/absolute_composite/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_absolute_composite/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.at/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.at/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.at/3.json)

{{< /forge-details >}}

#### Shape3D.attach {#transformations-attach}

**Method** — Position and orient a body using two named references.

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
| child | [Reference](../geometry/#geometry-reference) | — | Required | Named reference belonging to this child body.  |

**Returns:** Shape3D. A new oriented and positioned child. No Boolean operation is performed.

**Behavior and limitations**

Use attach to make a named reference on the child coincide with a named reference on the target. The two outward normals point in opposite directions and the reference X axes align. Neither input is modified. Use + or - separately to join or cut the resulting body.

**Reference points.** Primitive references include origin, center, top, bottom, left, right, front and back. They follow the body's position and orientation. For example, cylinder.bottom remains the original cylinder end when the cylinder axis changes, unlike Anchor.BOTTOM, which identifies a bounding-box point.

**Example.** cyl.attach(box.right, cyl.bottom) places the bottom end of the cylinder on the right face reference of the box and orients its axis accordingly. A cutter can also be attached by its center to extend on both sides of the target plane.

**Limitations.** Verified cases cover primitives and Box rotations aligned with the X, Y or Z axes. The child reference must belong to the body on which attach is called. General parameter-dependent relative coordinates, attachment of combined bodies, custom references and persistent constraints between saved SolidCraft bodies have not yet been verified.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Side attachment:** {{< forge-example-link "main" "examples/attach_side/model.py" >}}

**Top attachment of an oriented cylinder:** {{< forge-example-link "main" "examples/attach_top/model.py" >}}

**Attached cutter:** {{< forge-example-link "main" "examples/attach_cut/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/attach_side/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/attach_side/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/attach_side/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_attach_side/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.attach/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.attach/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.attach/3.json)

{{< /forge-details >}}

#### ConstructionPlane.move {#transformations-construction-plane-move}

**Method** — Translate a plane along the owning X, Y and Z axes.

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
| x | PlaneArgument | mm | 0 | Translation along the owning X axis.  |
| y | PlaneArgument | mm | 0 | Translation along the owning Y axis.  |
| z | PlaneArgument | mm | 0 | Translation along the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Behavior and limitations**

Translate the plane by the specified X, Y and Z distances in millimeters, measured in the owning coordinate system. These are not the axes of a rotated plane. Translation does not change the plane's orientation. Each omitted distance is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive translations are added, and the plane can be reused for several sketches.

{{< forge-details "Complete examples" >}}

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< /forge-details >}}

**Reusable angled sketch support:** {{< forge-example-link "main" "examples/reusable_construction_plane/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.construction-plane-move/1.json)

{{< /forge-details >}}

#### ConstructionPlane.rotate {#transformations-construction-plane-rotate}

**Method** — Rotate a plane around its own origin.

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
| x | PlaneArgument | deg | 0 | Rotation about the owning X axis.  |
| y | PlaneArgument | deg | 0 | Rotation about the owning Y axis.  |
| z | PlaneArgument | deg | 0 | Rotation about the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Behavior and limitations**

Rotate the plane about its current origin using the owning coordinate system's X, Y and Z axes, in that order. Angles are in degrees. The origin remains at the same position; each omitted angle is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive rotation calls retain their order.

{{< forge-details "Complete examples" >}}

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< /forge-details >}}

**Reusable angled sketch support:** {{< forge-example-link "main" "examples/reusable_construction_plane/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.construction-plane-rotate/1.json)

{{< /forge-details >}}

#### Shape3D.mirror {#transformations-mirror}

**Method** — Reflect a body or selected applied features across a plane.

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

Reflect an applied hole and its upper chamfer while retaining the original.

```python
from cbpf import Box, Hole, Plane

plate = Box(120, 100, 10)
hole = Hole(d=8).on(plate.top, x=20, y=15)
cut = plate + hole
beveled = cut.chamfer(1, edges=[(24, 15, 5)])
model = beveled.mirror(Plane.YZ, source=[hole, beveled])
```

Reflect an applied drafted cut and its linear row across YZ.

```python
from cbpf import Axis, Box, Faces, Plane

stock = Box(44, 60, 12).move(z=6)
cutter = Box(20, 8, 6).move(x=12, y=-15, z=7)
cutter = cutter.draft(
    3, faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=2), pull=Axis.X,
)
stock = stock - cutter
stock = stock.linear_pattern(cutter, count=3, spacing=15, direction=Axis.Y)
model = stock.mirror(Plane.YZ, source=[cutter, stock])
```

**Syntax**

```python
shape.mirror(plane, *, source=None, feature=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) | — | Required | Reflection plane in the owning coordinate system. Standard or transformed Plane. |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied source or sequence of distinct operation sources; omit for whole-body reflection.  |
| feature | Feature &#124; None | — | None | Completed named feature handle; mutually exclusive with source.  |

**Returns:** Shape3D. Reflected body or the same receiver with reflected applied features; source history is preserved.

**Behavior and limitations**

**Whole-body mirror.** Without a source or feature selector, reflect one solid across a standard Plane or a ConstructionPlane. The reflection plane is defined in the body's owning component coordinate system. For example, Plane.YZ reflects the X coordinate while leaving Y and Z unchanged.

The reflected solid replaces the source in the final model. The source remains in the SolidCraft feature history. To retain both solids, copy the source before reflecting it.

**Applied feature mirror.** Supply the exact applied Hole, cut or modifier result, or a sequence of distinct sources. The original and reflected features remain on the same body. Use the completed named Feature handle instead of source if desired; do not combine both selectors. The selected operations are reflected in their original order.

**Limitations.** The supported feature mirror cases are applied cuts and associated fillets or chamfers. An earlier applied pattern or feature mirror can be selected as one source, referring only to its generated members. Include the original operations explicitly to mirror them as well. An explicitly selected unnamed cylinder/cone cutter union retains its complete cut span. A complete cylinder join followed by cut(s) and optional modifiers can also be reflected. A direct drafted cut and its own immediately following start-aligned, unreversed linear row without omissions can be reflected together across YZ. Other additive groups, arbitrary composite tools and independent copied body histories are not supported. The operation reflects geometry, not component or occurrence placement.

{{< forge-details "Complete examples" >}}

**Mirror an asymmetric body**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

**Mirror an applied cutter on the same body**

```python
from cbpf import Box, Cylinder, Plane

plate = Box(60, 40, 10)
cutter = Cylinder(d=8, h=20).move(x=15, y=8)
cut = plate - cutter
model = cut.mirror(Plane.YZ, source=cutter)
```

{{< /forge-details >}}

**Mirror an asymmetric body:** {{< forge-example-link "main" "examples/mirror_shape/model.py" >}}

**Mirror an applied cutter on the same body:** {{< forge-example-link "main" "examples/feature_mirror/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.mirror/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.mirror/2.json)

{{< /forge-details >}}

#### Shape3D.move {#transformations-move}

**Method** — Translate a body by relative XYZ distances.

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

**Returns:** Shape3D. A translated body with the original geometry.

**Behavior and limitations**

Move a primitive or combined body by the specified X, Y and Z displacements in millimeters. The displacements are measured in the owning coordinate system, and omitted values are zero. The original shape is unchanged.

For example, move(x=3, y=-2, z=6.5) moves the shape 3 mm along X, 2 mm in the negative Y direction and 6.5 mm along Z.

**Operation order.** A nonzero move of a combined body creates a SolidCraft Move feature after the existing operations. For an independently constructed primitive, SolidCraft can create the body directly at the calculated position. Repeated relative moves add their displacements; the original shape is unchanged. A zero move has no effect.

A retained side of an exclusive Box partition may be moved with relative XYZ distances. With Keep.BOTH, select the positive or negative side before moving it; the other side remains in the model. The complete partition itself does not support direct Move. Other operations on partition sides are not supported.

Displacements may contain parameter expressions. Primitive positioning and ordered moves and rotations preserve the local origin and its dependencies. The separate reference-based placement methods have more limited support for parameter-dependent positions.

{{< forge-details "Complete examples" >}}

**Move a box**

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

**Move the result of a nested union**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

**Move, cut, then move again**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
body = (a + b).move(x=10)
cutter = Box(10, 10, 30).at(x=10)
model = (body - cutter).move(y=4)
```

**Move a composite Boolean tool**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c).move(x=5)
```

**Move the retained side of a partition**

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

{{< /forge-details >}}

**Move a box:** {{< forge-example-link "main" "examples/move/model.py" >}}

**Move the result of a nested union:** {{< forge-example-link "main" "examples/moved_join/model.py" >}}

**Move, cut, then move again:** {{< forge-example-link "main" "examples/move_cut_move/model.py" >}}

**Move a composite Boolean tool:** {{< forge-example-link "main" "examples/moved_composite_tool/model.py" >}}

**Move the retained side of a partition:** {{< forge-example-link "main" "examples/material_split_move/model.py" >}}

**Move both oriented sides independently:** {{< forge-example-link "main" "examples/material_split_roles/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/moved_join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/moved_join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/moved_join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_moved_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move/6.json)

{{< /forge-details >}}

#### Shape2D.move {#transformations-move2d}

**Method** — Translate a planar profile within its sketch plane.

**Usage**

Draw two holes in a rectangular plate sketch.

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

**Returns:** Shape2D. A new independent profile or the same entity in the active sketch.

**Behavior and limitations**

Move a planar profile by the specified local X and Y distances in millimeters. These distances follow the sketch plane's axes, not the owning component's global axes. Unspecified offsets are zero.

**Independent profile.** The operation returns a new profile and leaves the original unchanged.

**Profile inside a sketch.** The operation changes that entity and returns the same entity handle. The entity can be changed only while its sketch is active. Leaving the sketch completes its definition.

Offsets may contain parameter expressions. Moving a profile does not create a solid.

{{< forge-details "Complete examples" >}}

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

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

{{< /forge-details >}}

**Plate sketch:** {{< forge-example-link "main" "examples/sketch_plate/model.py" >}}

**Editable plate with movable hole:** {{< forge-example-link "main" "examples/parameter_plate/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move2d/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.move2d/2.json)

{{< /forge-details >}}

#### Shape3D.on {#transformations-on}

**Method** — Place the bottom of a body on a target reference.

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

**Syntax**

```python
shape.on(target, *, x=0, y=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | [Reference](../geometry/#geometry-reference) | — | Required | Cardinal reference on the target body.  |
| x | Scalar | mm | 0 | Local X offset.  |
| y | Scalar | mm | 0 | Local Y offset.  |

**Returns:** Shape3D. A positioned body without an implicit Boolean operation.

**Behavior and limitations**

Place the child's local bottom on a target reference. The two outward normals point in opposite directions. The x and y offsets follow the target reference's in-plane axes, in millimeters. The returned body is positioned but not joined to the target.

For example, pin.on(plate.top, x=10, y=5) places the pin on the top of the plate with those face-local offsets. Use + to join it to the plate.

**Supported targets.** Origin and center targets are unsupported. On a combined body, a TOP reference selects the actual top face when SolidCraft evaluates the model. This case supports a Box or Cylinder aligned with the Cartesian axes; the target must be the same receiving body in the same model or component. Other references on combined bodies are not supported by this method.

**Parameter changes.** SolidCraft retains parameter-dependent dimensions and offsets when placing a Box on TOP or BOTTOM of an earlier separate body in the same model or component. Supported placement on a combined body's TOP also retains these dependencies. Other relative placement cases require numeric coordinates.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**on top:** {{< forge-example-link "main" "examples/on_top/model.py" >}}

**on side:** {{< forge-example-link "main" "examples/on_side/model.py" >}}

**Centered on the top face:** {{< forge-example-link "main" "examples/on_center/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/on_top/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/on_top/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/on_top/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_on_top/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.on/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.on/3.json)

{{< /forge-details >}}

#### Plane.move {#transformations-plane-move}

**Method** — Translate a plane along the owning X, Y and Z axes.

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
| x | PlaneArgument | mm | 0 | Translation along the owning X axis.  |
| y | PlaneArgument | mm | 0 | Translation along the owning Y axis.  |
| z | PlaneArgument | mm | 0 | Translation along the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Behavior and limitations**

Translate the plane by the specified X, Y and Z distances in millimeters, measured in the owning coordinate system. These are not the axes of a rotated plane. Translation does not change the plane's orientation. Each omitted distance is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive translations are added, and the plane can be reused for several sketches.

{{< forge-details "Complete examples" >}}

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< /forge-details >}}

**Reusable angled sketch support:** {{< forge-example-link "main" "examples/reusable_construction_plane/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.plane-move/1.json)

{{< /forge-details >}}

#### Plane.rotate {#transformations-plane-rotate}

**Method** — Rotate a plane around its own origin.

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
| x | PlaneArgument | deg | 0 | Rotation about the owning X axis.  |
| y | PlaneArgument | deg | 0 | Rotation about the owning Y axis.  |
| z | PlaneArgument | deg | 0 | Rotation about the owning Z axis.  |

**Returns:** ConstructionPlane. A new reusable construction plane.

**Behavior and limitations**

Rotate the plane about its current origin using the owning coordinate system's X, Y and Z axes, in that order. Angles are in degrees. The origin remains at the same position; each omitted angle is zero.

The result is a new construction plane; the original is unchanged. Use numbers or parameter expressions. Successive rotation calls retain their order.

{{< forge-details "Complete examples" >}}

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

{{< /forge-details >}}

**Reusable angled sketch support:** {{< forge-example-link "main" "examples/reusable_construction_plane/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.plane-rotate/1.json)

{{< /forge-details >}}

#### Shape3D.rotate {#transformations-rotate}

**Method** — Rotate a body about its local origin.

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

**Returns:** Shape3D. The rotated body with its local origin unchanged.

**Behavior and limitations**

Rotate the body around its own origin, including its constructor anchor and previous placement. The pivot stays fixed. Rotation uses the owning coordinate system's X, Y and Z axes, not axes that rotate with the body.

**Angles.** Supply one Axis and its angle, or supply X, Y and Z angles as keyword arguments. All angles are in degrees. The two forms must not be mixed. Multiple angles are applied in X, Y and Z order; successive rotate calls retain their order. Zero angles have no effect.

For example, Box(60, 40, 10).move(x=100).rotate(z=90) rotates the box around its moved origin, not around the component origin.

**Result.** The shape keeps its name, body identity and existing SolidCraft feature history. In a model-building context, the rotated shape replaces the source among final bodies. This operation rotates geometry, whereas Component.rotate and Occurrence.rotate change component or occurrence placement.

Angles may contain parameter expressions. Primitive placement and ordered moves and rotations preserve the origin and its dependencies. An arbitrary explicit pivot and rotated face references are not yet established. Relative reference placement has separate restrictions on parameter-dependent positions.

{{< forge-details "Complete examples" >}}

**Rotate an asymmetric body**

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

**Rotate the same body using axis and angle**

```python
from cbpf import Axis, Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(Axis.Z, 90)
```

{{< /forge-details >}}

**Rotate an asymmetric body:** {{< forge-example-link "main" "examples/rotate_shape/model.py" >}}

**Rotate the same body using axis and angle:** {{< forge-example-link "main" "examples/rotate_axis_angle/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/rotate_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/rotate_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/rotate_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_rotate_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.rotate/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.rotate/2.json)

{{< /forge-details >}}

#### Shape3D.scale {#transformations-scale}

**Method** — Scale material about a fixed or associative point.

**Usage**

Scale an asymmetric box along independent axes.

```python
from cbpf import Box

model = Box(20, 10, 4).scale((2, 0.5, 1))
```

**Syntax**

```python
shape.scale(factor, *, origin=(0, 0, 0))
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| factor | Scalar &#124; tuple&#91;Scalar, Scalar, Scalar&#93; | — | Required | Positive uniform factor or independent XYZ factors.  |
| origin | XYZ &#124; [ScalePivot](../geometry/#geometry-scalepivot) | — | &#91;0, 0, 0&#93; | Fixed owner-local point in mm or a receiver-relative center or Box corner.  |

**Returns:** Shape3D. The same material receiver with scaled geometry.

**Behavior and limitations**

Scale an analytic primitive uniformly or independently along owner-local X, Y and Z axes. Factors are strictly positive dimensionless numbers or expressions. A fixed XYZ origin is specified in millimeters in the owning coordinate system. ScalePivot.center() keeps the current bounding-box midpoint fixed for Box, Sphere, Cylinder and ring Torus. ScalePivot.vertex(anchor) keeps an original Box material corner fixed, even after rotation or earlier scales. The selector follows the receiver when its dimensions or earlier transforms change. Factor one retains an editable scale feature. The source body is retained, with its geometry transformed. Supports Box, Cylinder, Sphere, Cone and Torus with an ordered chain of Scale, Move and Rotate operations. Rotation uses the transformed authored origin, not the original position or the owner origin. Associated center selection on Cone, other geometry operations and dynamic result sets are not supported. In SolidCraft, a derived rotation origin must fit the 4096-character expression limit.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Scale a rectangular solid independently along XYZ:** {{< forge-example-link "main" "examples/material_scale/model.py" >}}

**Compose scale, move and rotation:** {{< forge-example-link "main" "examples/material_scale_composition/model.py" >}}

**Scale a sphere into an ellipsoid:** {{< forge-example-link "main" "examples/material_primitive_scale/model.py" >}}

**Scale around an original corner and then the current center:** {{< forge-example-link "main" "examples/material_associative_scale/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/material_scale/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/material_scale/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/material_scale/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.scale/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.scale/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.scale/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.scale/4.json)

{{< /forge-details >}}

#### Shape3D.split {#transformations-split}

**Method** — Partition a solid with an owner-local plane.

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

**Syntax**

```python
shape.split(plane, *, keep=Keep.BOTH)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) | — | Required | Standard or transformed plane in the owning coordinate system.  |
| keep | [Keep](../geometry/#geometry-keep) | — | Keep.BOTH | Retain both sides or one supported oriented side.  |

**Returns:** Shape3D. The retained material partition. A retained side or an explicitly referenced oriented side supports relative moves.

**Behavior and limitations**

Keep every material piece by default, or retain one oriented half-space of an exclusive Box with relative Move history. Keep.POSITIVE follows the plane normal; Keep.NEGATIVE retains the opposite side. The source is consumed and the retained result replaces it. With Keep.POSITIVE or Keep.NEGATIVE, the retained piece may be translated by ordered relative move calls. With Keep.BOTH on an exclusive Box and relative Move history, use the positive and negative properties to reference the sides independently. Reading a side does not change the material. The first move preserves the sibling; both sides must remain accounted for in the same contiguous owner-local solid group. Use implicit model roots, rather than assigning a single side or the consumed complete partition to model. The complete result does not support a direct move. Rotation, general concave side membership and other consumers are not supported.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Partition a rectangular solid:** {{< forge-example-link "main" "examples/material_split/model.py" >}}

**Retain the positive side of a rectangular solid:** {{< forge-example-link "main" "examples/material_split_retention/model.py" >}}

**Move the retained positive side:** {{< forge-example-link "main" "examples/material_split_move/model.py" >}}

**Move both oriented sides independently:** {{< forge-example-link "main" "examples/material_split_roles/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/material_split/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/material_split/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/material_split/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.split/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.split/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.split/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/transformations.split/4.json)

{{< /forge-details >}}

