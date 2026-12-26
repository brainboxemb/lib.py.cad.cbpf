---
title: "Primitives 3D"
---

Create geometry here. For methods on existing objects, see [Shape3D operations](../shape3d/).


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed**

Source revision: `b2411b5fe5d6088bc716c7a2d14ead891e1748a9`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#primitives-3d--standalone-calls}

#### Box {#primitives3d-box}

**Constructor** — Create a rectangular solid with a selectable origin.

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from cbpf import Box

model = Box(60, 40, 10)
```

**Syntax**

```python
Box(length, width, height, *, anchor=Anchor.CENTER, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Dimension along X. Finite and positive. |
| width | Scalar | mm | Required | Dimension along Y. Finite and positive. |
| height | Scalar | mm | Required | Dimension along Z. Finite and positive. |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Behavior and limitations**

Create a rectangular solid with length along the local X axis, width along Y and height along Z. All three dimensions must be finite and greater than zero. Dimensions are specified in millimeters.

**Origin.** The default origin is the center of the solid. Use Anchor to place the origin at a face center, edge midpoint or corner instead. For example, Anchor.BOTTOM places the origin at the center of the bottom face.

**Resizing.** Each dimension can be a number or a parameter expression. When dimensions change and the placement remains unchanged, the selected point on the bounding box stays at the same position in the owning coordinate system.

{{< forge-details "Complete examples" >}}

**Simple box**

```python
from cbpf import Box

model = Box(60, 40, 10)
```

**Box with corner origin**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

**Resize a box from its bottom face**

```python
from cbpf import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

{{< /forge-details >}}

**Simple box:** {{< forge-example-link "main" "examples/model.py" >}}

**Box with corner origin:** {{< forge-example-link "main" "examples/anchor_corner/model.py" >}}

**Resize a box from its bottom face:** {{< forge-example-link "main" "examples/parametric_bottom_box/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.box/3.json)

{{< /forge-details >}}

#### Cone {#primitives3d-cone}

**Constructor** — Create a cone or truncated cone with a selectable origin.

**Usage**

Create a cone.

```python
from cbpf import Cone

model = Cone(d=40, h=30, top_d=20)
```

Specify base diameter and top radius.

```python
from cbpf import Cone

model = Cone(d=40, top_r=10, h=30)
```

**Syntax**

```python
Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive base diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive base radius; alternative to d.  |
| h | Scalar | mm | Required | Positive axial height.  |
| top_d | Scalar &#124; None | mm | None | Nonnegative top diameter; alternative to top_r; omitted top defaults to zero.  |
| top_r | Scalar &#124; None | mm | None | Nonnegative top radius; alternative to top_d.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; str | — | Axis.Z | Direction from base to top.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Behavior and limitations**

Create a cone with a circular base, or a truncated cone with a circular top face. Either end may be wider, and equal end diameters produce a cylinder.

**Dimensions.** Specify exactly one of d and r for the base and at most one of top_d and top_r for the top. Base diameter and height must be greater than zero. Omitting both top dimensions, or specifying zero, creates a pointed end. Radius and diameter can be mixed between the two ends.

**Axis and origin.** The axis points from the base toward the top. Anchor selects a point on the oriented XYZ bounding box, not the midpoint of the cone axis.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected anchor remains fixed during dimension changes. A radius-to-diameter conversion retains its parameter dependencies.

**Limitations.** Parameter changes that turn a pointed end into a planar top face have not yet been verified. Attachment to another body using a relative datum has not yet been verified for this shape.

{{< forge-details "Complete examples" >}}

**Cone**

```python
from cbpf import Cone

Cone(d=40, h=30, top_d=20)
```

**Mixed diameter and radius frustum**

```python
from cbpf import Cone

Cone(d=40, top_r=10, h=30)
```

{{< /forge-details >}}

**Cone:** {{< forge-example-link "main" "examples/cone/model.py" >}}

**Mixed diameter and radius frustum:** {{< forge-example-link "main" "examples/cone_mixed_radius/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/cone/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/cone/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/cone/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cone/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cone/2.json)

{{< /forge-details >}}

#### CounterboreHole {#primitives3d-counterbore-hole}

**Constructor** — Create a drilled hole with a larger cylindrical head recess.

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None, tip_angle_deg=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| counterbore_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to counterbore_r.  |
| counterbore_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to counterbore_d.  |
| counterbore_depth | Scalar | — | Required | Recess depth in mm.  |
| depth | Scalar &#124; None | — | None | Positive blind cylindrical depth in mm, excluding the drill point.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |
| tip_angle_deg | Scalar &#124; None | — | None | Included drill point angle in degrees; requires blind depth. None retains a flat bottom.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Behavior and limitations**

Create a drilled hole with a flat-bottomed cylindrical recess for a fastener head.

**Dimensions.** Specify exactly one of d and r for the drill and exactly one of counterbore_d and counterbore_r for the recess. The recess diameter must exceed the drill diameter. The recess depth must be positive and, for a blind hole, less than the drill depth.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth measured to the end of the full-diameter bore. Optional tip_angle_deg adds a conical drill point below that depth; omit it for the existing flat bottom. The included angle must be greater than 0.115 and at most 180 degrees (180 is flat). A drill point requires a blind depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.

{{< forge-details "Complete examples" >}}

**Counterbored hole**

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

{{< /forge-details >}}

**Counterbored hole:** {{< forge-example-link "main" "examples/hole_counterbore/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_counterbore/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_counterbore/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_counterbore/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.counterbore-hole/1.json)

{{< /forge-details >}}

#### CountersinkHole {#primitives3d-countersink-hole}

**Constructor** — Create a drilled hole with a conical head recess.

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None, tip_angle_deg=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| countersink_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to countersink_r.  |
| countersink_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to countersink_d.  |
| countersink_angle | Scalar | — | 90 | Included angle in degrees.  |
| depth | Scalar &#124; None | — | None | Positive blind cylindrical depth in mm, excluding the drill point.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |
| tip_angle_deg | Scalar &#124; None | — | None | Included drill point angle in degrees; requires blind depth. None retains a flat bottom.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Behavior and limitations**

Create a drilled hole with a conical recess at its entry, for example to accommodate a countersunk screw.

**Dimensions.** Specify exactly one of d and r for the drill and exactly one of countersink_d and countersink_r for the recess. The recess diameter must exceed the drill diameter. The included angle of the cone must be greater than zero and less than 180 degrees; the default is 90 degrees.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth measured to the end of the full-diameter bore. Optional tip_angle_deg adds a conical drill point below that depth; omit it for the existing flat bottom. The included angle must be greater than 0.115 and at most 180 degrees (180 is flat). A drill point requires a blind depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.

{{< forge-details "Complete examples" >}}

**Countersunk hole**

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

{{< /forge-details >}}

**Countersunk hole:** {{< forge-example-link "main" "examples/hole_countersink/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_countersink/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_countersink/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_countersink/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.countersink-hole/1.json)

{{< /forge-details >}}

#### Cylinder {#primitives3d-cylinder}

**Constructor** — Create a circular cylinder with a selectable axis and origin.

**Usage**

Create a 10 mm diameter, 20 mm high cylinder along Z.

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

Create a diagonal cylinder in the XY plane.

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

**Syntax**

```python
Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |
| h | Scalar | mm | Required | Height along the axis, finite and positive.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box after applying the axis direction.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Behavior and limitations**

Create a circular cylinder. Specify its height h and either its diameter d or radius r, but not both. All dimensions are in millimeters.

**Axis.** The height is measured along the cylinder axis. The default axis is Axis.Z. Use Axis.X, Axis.Y or Axis.Z for a principal direction, or Vector(x, y, z) for another direction. The uppercase strings X, Y and Z are also accepted.

A Vector specifies Cartesian direction components, not angles. Its length does not affect the cylinder height, and it must not be zero. An axis specified by angles is not supported by this constructor.

**Origin.** By default, the origin is the center of the cylinder. Anchor selects a point on the XYZ bounding box after the axis direction has been applied.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected bounding-box point remains fixed when dimensions change and placement remains unchanged. The position retains its dependency on the dimension parameters.

{{< forge-details "Complete examples" >}}

**Cylinder Z**

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

**Cylinder X**

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

**Cylinder Y**

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

**Diagonal cylinder**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

**Scaled vector**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

**Arbitrary direction**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

**Negative direction**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

**Horizontal cylinder resting on Z zero**

```python
from cbpf import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

**Cylinder by radius**

```python
from cbpf import Cylinder

Cylinder(r=5, h=20)
```

{{< /forge-details >}}

**Cylinder Z:** {{< forge-example-link "main" "examples/cylinder_z/model.py" >}}

**Cylinder X:** {{< forge-example-link "main" "examples/cylinder_x/model.py" >}}

**Cylinder Y:** {{< forge-example-link "main" "examples/cylinder_y/model.py" >}}

**Diagonal cylinder:** {{< forge-example-link "main" "examples/cylinder_diagonal/model.py" >}}

**Scaled vector:** {{< forge-example-link "main" "examples/cylinder_scaled/model.py" >}}

**Arbitrary direction:** {{< forge-example-link "main" "examples/cylinder_arbitrary/model.py" >}}

**Negative direction:** {{< forge-example-link "main" "examples/cylinder_negative/model.py" >}}

**Horizontal cylinder resting on Z zero:** {{< forge-example-link "main" "examples/anchored_cylinder/model.py" >}}

**Cylinder by radius:** {{< forge-example-link "main" "examples/cylinder_radius/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/8.json)
- [Example 9 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.cylinder/9.json)

{{< /forge-details >}}

#### Hole {#primitives3d-hole}

**Constructor** — Create a drilled through-hole or blind hole.

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
Hole(*, d=None, r=None, depth=None, through_all=None, direction=None, tip_angle_deg=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind cylindrical depth in mm, excluding the drill point.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, SolidCraft resolves the inward direction; specify an axis when the direction must be explicit.  |
| tip_angle_deg | Scalar &#124; None | — | None | Included drill point angle in degrees; requires blind depth. None retains a flat bottom.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Behavior and limitations**

Define a cylindrical drilled hole. Specify exactly one of diameter d or radius r. The chosen dimension must be positive.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth measured to the end of the full-diameter bore. Optional tip_angle_deg adds a conical drill point below that depth; omit it for the existing flat bottom. The included angle must be greater than 0.115 and at most 180 degrees (180 is flat). A drill point requires a blind depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. Use an absolute entry on the actual receiving surface. If direction is omitted, SolidCraft resolves the drilling direction and geometry; supported edge, corner and curved-surface entries are allowed. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.

{{< forge-details "Complete examples" >}}

**Drilled hole**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

{{< /forge-details >}}

**Drilled hole:** {{< forge-example-link "main" "examples/hole_simple/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole/1.json)

{{< /forge-details >}}

#### OvalTube {#primitives3d-oval-tube}

**Function** — Create an elliptical tube with constant wall thickness.

**Usage**

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

**Syntax**

```python
OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | mm | Required | Outer X dimension.  |
| depth | Scalar | mm | Required | Outer Y dimension.  |
| wall | Scalar | mm | Required | Positive wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape3D. One hollow solid with editable dimensions.

**Behavior and limitations**

Create a hollow section with an elliptical outer cross-section and a constant inward wall thickness. Both ends are open along Z.

**Dimensions.** Width and depth are the full outer dimensions along X and Y. Width must exceed depth; use Tube for a circular section. All dimensions must be positive.

The wall thickness must be less than the smallest radius of curvature of the outer ellipse, calculated as depth² / (2 × width). This prevents the inward offset from collapsing at the ends of the major axis. The inner boundary is an inward offset of the ellipse, not a smaller ellipse.

**Origin.** Anchor selects a point on the outer bounding box as the local origin.

{{< forge-details "Complete examples" >}}

**Elliptical tube**

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

{{< /forge-details >}}

**Elliptical tube:** {{< forge-example-link "main" "examples/tube_oval/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.oval-tube/1.json)

{{< /forge-details >}}

#### RectTube {#primitives3d-rect-tube}

**Function** — Create a rectangular tube with both ends open.

**Usage**

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

**Syntax**

```python
RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | mm | Required | Outer X dimension.  |
| depth | Scalar | mm | Required | Outer Y dimension.  |
| wall | Scalar | mm | Required | Positive wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape3D. One hollow solid with editable dimensions.

**Behavior and limitations**

Create a hollow rectangular section with sharp corners, constant wall thickness and openings at both ends.

**Dimensions.** Width and depth are the outer dimensions along X and Y. The length h is measured along Z. All dimensions must be positive, and the wall thickness must be less than half the smaller outer dimension.

For an 80 × 50 mm section with a 2 mm wall, the opening measures 76 × 46 mm. The outside dimensions are unchanged by forming the wall inward.

**Origin.** Anchor selects a point on the outer bounding box as the local origin.

{{< forge-details "Complete examples" >}}

**Rectangular tube**

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

{{< /forge-details >}}

**Rectangular tube:** {{< forge-example-link "main" "examples/tube_rect/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.rect-tube/1.json)

{{< /forge-details >}}

#### Sphere {#primitives3d-sphere}

**Constructor** — Create a sphere with a selectable origin.

**Usage**

Create a sphere with radius 10 mm.

```python
from cbpf import Sphere

model = Sphere(10)
```

**Syntax**

```python
Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | mm | None | Radius, supplied positionally or by keyword; finite and positive.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to radius and d.  |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to radius and r.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Behavior and limitations**

Create a sphere. Specify exactly one of radius, r or d. The radius or diameter must be finite and greater than zero, in millimeters.

Sphere(10), Sphere(radius=10), Sphere(r=10) and Sphere(d=20) all describe a sphere with a radius of 10 mm.

**Origin.** By default, the origin is at the center of the sphere. Anchor selects a point on the XYZ bounding box, which may lie outside the spherical surface. A sphere does not have a preferred axis.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected bounding-box point remains fixed when dimensions change and placement remains unchanged. The position retains its dependency on the dimension parameters.

{{< forge-details "Complete examples" >}}

**Sphere**

```python
from cbpf import Sphere

model = Sphere(10)
```

**Moved sphere**

```python
from cbpf import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

**Absolute sphere with explicit anchor**

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

**Sphere by diameter**

```python
from cbpf import Sphere

Sphere(d=20)
```

{{< /forge-details >}}

**Sphere:** {{< forge-example-link "main" "examples/sphere/model.py" >}}

**Moved sphere:** {{< forge-example-link "main" "examples/moved_sphere/model.py" >}}

**Absolute sphere with explicit anchor:** {{< forge-example-link "main" "examples/absolute_sphere/model.py" >}}

**Sphere by diameter:** {{< forge-example-link "main" "examples/sphere_diameter/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.sphere/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.sphere/4.json)

{{< /forge-details >}}

#### TaperedBox {#primitives3d-tapered-box}

**Function** — Create a rectangular solid with a straight base and inward-sloping upper sides.

**Usage**

Create a bottom-anchored tapered box.

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

**Syntax**

```python
TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Outer X dimension.  |
| width | Scalar | mm | Required | Outer Y dimension.  |
| height | Scalar | mm | Required | Total height.  |
| from_z | Scalar | mm | Required | Transition height from the bottom.  |
| inset | Scalar | mm | Required | Top inset per side.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One solid with editable dimensions.

**Behavior and limitations**

Create a rectangular solid with a constant cross-section at the bottom and four inward-sloping sides above a specified height.

**Dimensions.** Length and width describe the lower section along X and Y. Height is the total dimension along Z. The transition from_z is measured upward from the bottom, regardless of the selected anchor. It must lie strictly between zero and height.

Inset is the inward offset of each side at the top. It must be positive and less than half the smaller of length and width. The top dimensions are length − 2 × inset and width − 2 × inset.

For a 60 × 40 × 10 mm solid with from_z=5 and inset=5, the lower 5 mm retain the full cross-section, and the top measures 50 × 30 mm.

**Origin.** Anchor selects a point on the outer bounding box as the local origin. The two sections form one solid.

{{< forge-details "Complete examples" >}}

**Rectangular solid with tapered top**

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

{{< /forge-details >}}

**Rectangular solid with tapered top:** {{< forge-example-link "main" "examples/tapered_box/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/tapered_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/tapered_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/tapered_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.tapered-box/1.json)

{{< /forge-details >}}

#### ThreadedHole {#primitives3d-threaded-hole}

**Constructor** — Create a drilled hole with an internal thread.

**Usage**

Create the hole in a 10 mm thick plate.

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, tip_angle_deg=None, hand='right', thread_depth=None, modeled=False, ease_out=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thread | str | — | Required | Thread designation, for example M6.  |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind cylindrical depth in mm, excluding the drill point.  |
| through_all | bool &#124; None | — | None | True drills through the body. Omit both extent arguments for a through-hole. False requires a positive depth; True must not be combined with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Drilling direction. If omitted, the receiving surface determines the inward direction.  |
| tip_angle_deg | Scalar &#124; None | — | None | Included drill point angle in degrees; requires blind depth. None retains a flat bottom.  |
| hand | Literal&#91;'right', 'left'&#93; | — | right | Right-handed or left-handed thread.  |
| thread_depth | Scalar &#124; None | — | None | Optional independent thread depth in mm.  |
| modeled | bool | — | False | Cut a physical thread groove.  |
| ease_out | Scalar &#124; Literal&#91;'standard', 'short'&#93; &#124; None | — | None | Positive groove runout length in mm, or the standard or short option; requires modeled=True.  |

**Returns:** Hole. A hole definition that must be positioned before it is applied to a body.

**Behavior and limitations**

Define a tapped hole using a thread designation such as M6. The standard drill diameter is selected from the thread designation when neither d nor r is supplied. To specify a different drill diameter, supply exactly one of d and r.

**Thread.** The default thread is right-handed. Specify thread_depth to set a separate positive thread length; for a blind hole it must not exceed the drill depth. By default the thread is represented as a cosmetic thread rather than a physical helical groove. Set modeled=True to request the groove. The ease_out option controls its runout and requires modeled=True; specify a positive length or the supported standard or short option.

**Depth.** Omit depth and through_all, or set through_all=True, to drill through the body. For a blind hole, specify a positive depth measured to the end of the full-diameter bore. Optional tip_angle_deg adds a conical drill point below that depth; omit it for the existing flat bottom. The included angle must be greater than 0.115 and at most 180 degrees (180 is flat). A drill point requires a blind depth. Do not combine through_all=True with a depth. If through_all=False, a depth is required.

**Placement.** Use on to position the hole on a face of the body, or at to specify its entry point in the owning coordinate system. An absolute entry must lie on the actual surface. If direction is omitted, the receiving surface determines the inward drilling direction. Apply the placed hole to the body with +. The hole removes material; it is not a separate solid.

{{< forge-details "Complete examples" >}}

**Tapped hole**

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

{{< /forge-details >}}

**Tapped hole:** {{< forge-example-link "main" "examples/hole_threaded/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_threaded/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_threaded/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_threaded/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.threaded-hole/1.json)

{{< /forge-details >}}

#### Torus {#primitives3d-torus}

**Constructor** — Create a ring-shaped solid with a circular cross-section.

**Usage**

Create a torus.

```python
from cbpf import Torus

model = Torus(major=30, minor=5)
```

**Syntax**

```python
Torus(*, major, minor, anchor=Anchor.CENTER, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| major | Scalar | mm | Required | Radius from axis to tube center.  |
| minor | Scalar | mm | Required | Positive tube radius smaller than major.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Behavior and limitations**

Create a ring-shaped solid with a circular cross-section around the Z axis.

**Dimensions.** The major radius is the distance from the axis to the center of the circular cross-section. The minor radius is the radius of that cross-section. Both are in millimeters, and the minor radius must be greater than zero and smaller than the major radius.

**Orientation and origin.** Use rotate to change the orientation. Anchor selects the origin from the XYZ bounding box.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected anchor remains fixed during dimension changes.

**Limitations.** Attachment to another body using a relative datum has not yet been verified for this shape.

{{< forge-details "Complete examples" >}}

**Torus**

```python
from cbpf import Torus

Torus(major=30, minor=5)
```

{{< /forge-details >}}

**Torus:** {{< forge-example-link "main" "examples/torus/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/torus/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/torus/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/torus/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.torus/1.json)

{{< /forge-details >}}

#### Tube {#primitives3d-tube}

**Function** — Create a circular tube with both ends open.

**Usage**

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

**Syntax**

```python
Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | mm | Required | Outer diameter.  |
| wall | Scalar | mm | Required | Radial wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| axis | [Axis](../geometry/#geometry-axis) | — | Axis.Z | Principal cylinder axis.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape3D. One hollow solid with editable dimensions.

**Behavior and limitations**

Create a round hollow section with a constant wall thickness and both ends open. The outer diameter and axial length define the outside of the tube; the wall thickness is measured radially inward.

**Dimensions.** All dimensions are in millimeters and must be positive. The wall thickness must be less than half the outer diameter. For example, an outer diameter of 40 mm and a wall thickness of 2 mm give an inner diameter of 36 mm.

**Axis and origin.** Select Axis.X, Axis.Y or Axis.Z to orient the tube. Anchor selects a point on the outer bounding box as the local origin. The wall is formed inward without changing the outside dimensions or the selected origin.

{{< forge-details "Complete examples" >}}

**Circular tube**

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

{{< /forge-details >}}

**Circular tube:** {{< forge-example-link "main" "examples/tube_round/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.tube/1.json)

{{< /forge-details >}}

### Methods and operators {#primitives-3d--methods-and-operators}

#### Hole.at {#primitives3d-hole-at}

**Method** — Position a hole using an absolute surface entry point.

**Usage**

Drill a centered plate.

```python
from cbpf import Box, Hole

model = Box(60, 40, 10) + Hole(d=6, through_all=True).at(0, 0, 5)
```

Drill a half hole at a plate edge.

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10)
model = plate + Hole(d=6).at(30, 0, 5)
```

**Syntax**

```python
hole.at(x, y, z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute entry X in mm.  |
| y | Scalar | — | Required | Absolute entry Y in mm.  |
| z | Scalar | — | Required | Absolute entry Z in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Behavior and limitations**

Set the hole entry point at coordinates x, y and z in the coordinate system owning the receiving body. The point should lie on the actual surface of that body.

**Direction.** If the drilling direction is omitted, SolidCraft determines the inward drilling direction and whether the operation is possible. Supported entries include planar faces, edges, corners and curved surfaces. A hole at an edge may remove only part of its cylindrical volume. Specify direction when a particular drilling axis is required. SolidCraft reports entries or operations it cannot resolve.

**Parameter changes.** The saved SolidCraft model retains the original coordinate expressions.

Apply the placed hole to the body using +.

{{< forge-details "Complete examples" >}}

**Absolute entry**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

{{< /forge-details >}}

**Absolute entry:** {{< forge-example-link "main" "examples/hole_simple/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-at/1.json)

{{< /forge-details >}}

#### Composition {#primitives3d-hole-compose}

**Operator** — Combine placed holes into an ordered group for reuse.

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Syntax**

```python
a + b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | PlacedHole | — | Required | First placed operation; determines pivot.  |
| b | PlacedHole | — | Required | Next placed operation or composition.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Behavior and limitations**

Use + between two freely placed holes or groups to form one reusable group. Holes retain their order, and the first entry is the reference point for subsequent positioning and rotation. The original operands are unchanged.

Use the resulting group with + on a body to drill the holes in order. The group itself does not create material or remove material before application.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.

{{< forge-details "Complete examples" >}}

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< /forge-details >}}

**Copy, rotate and place a hole composition:** {{< forge-example-link "main" "examples/hole_composition/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-compose/1.json)

{{< /forge-details >}}

#### PlacedHole.copy {#primitives3d-hole-copy}

**Method** — Copy a placed hole or group of holes.

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Syntax**

```python
placed_hole.copy()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Behavior and limitations**

Create an independent copy of a freely placed hole or ordered group of holes. Entry positions, drilling directions and parameter dependencies are retained. The original remains unchanged and each copied hole has its own operation identity.

Apply the copy to a body using + when it is positioned correctly.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.

{{< forge-details "Complete examples" >}}

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< /forge-details >}}

**Copy, rotate and place a hole composition:** {{< forge-example-link "main" "examples/hole_composition/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-copy/1.json)

{{< /forge-details >}}

#### PlacedHole.move {#primitives3d-hole-move}

**Method** — Translate hole entry points without changing drilling directions.

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Syntax**

```python
placed_hole.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | 0 | Relative X displacement in mm.  |
| y | Scalar | — | 0 | Relative Y displacement in mm.  |
| z | Scalar | — | 0 | Relative Z displacement in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Behavior and limitations**

Move all entries of a freely placed hole or group by the specified X, Y and Z displacements in the owning coordinate system. Relative spacing and drilling directions remain unchanged. The original hole or group is unchanged.

Apply the moved hole or group to a body using +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.

{{< forge-details "Complete examples" >}}

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< /forge-details >}}

**Copy, rotate and place a hole composition:** {{< forge-example-link "main" "examples/hole_composition/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-move/1.json)

{{< /forge-details >}}

#### Hole.on {#primitives3d-hole-on}

**Method** — Position a hole on a planar face.

**Usage**

Drill a plate using a face-relative entry.

```python
from cbpf import Box, Hole
plate = Box(60, 40, 10)
hole = Hole(d=6).on(plate.top, x=10, y=5)
plate = plate + hole
```

Countersink the underside of an independent extruded plate.

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5)
plate = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

**Syntax**

```python
hole.on(target, *, x=0, y=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face &#124; [Reference](../geometry/#geometry-reference) | — | Required | Planar face or supported reference of the body being drilled.  |
| x | Scalar | — | 0 | X offset in the face coordinate system in mm.  |
| y | Scalar | — | 0 | Y offset in the face coordinate system in mm.  |

**Returns:** PlacedHole. A positioned hole to apply with + to the body from which the face was selected.

**Behavior and limitations**

Position a hole on a planar face of the body, using a Face or a supported reference such as plate.top. Use x and y to specify offsets in the coordinate system of that face. The default drilling direction is into the face; an explicit direction can be supplied to the hole constructor.

**Parameter changes.** The hole position follows changes to the supporting face and its position parameters.

**Face selection.** On a combined body, a local top reference selects the unique highest outward-facing planar surface in the body's local top direction. A Face selector requires a unique face matching its normal. Missing faces, equal-height highest faces and references to a different body version are rejected.

**Extruded plates.** For independent sketches in Plane.XY, both the top and bottom faces of positive and negative extrusions can be used. The selected face determines the drilling direction. On the bottom face, the local Y direction is reversed relative to the XY plane. For an unshifted extrusion, a hole at XY coordinates (10, 5) therefore uses x=10 and y=-5 on its bottom face.

Other extrusion planes and general rotated local references have not yet been verified.

**Repeated holes.** Keep the placed hole in a variable if it will be used as the source of a feature pattern. Apply the hole using + to the same body from which the face was selected.

{{< forge-details "Complete examples" >}}

**Face hole**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

**Countersink on negative extrusion bottom**

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5, name="Plate")
model = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

{{< /forge-details >}}

**Face hole:** {{< forge-example-link "main" "examples/hole_face/model.py" >}}

**Countersink on negative extrusion bottom:** {{< forge-example-link "main" "examples/extrusion_hole_bottom/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_face/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_face/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_face/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-on/2.json)

{{< /forge-details >}}

#### PlacedHole.at {#primitives3d-hole-placed-at}

**Method** — Move the first hole entry to an absolute position.

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Syntax**

```python
placed_hole.at(x, y, z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute X coordinate in mm.  |
| y | Scalar | — | Required | Absolute Y coordinate in mm.  |
| z | Scalar | — | Required | Absolute Z coordinate in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Behavior and limitations**

Set the first entry of a freely placed hole or group of holes to the specified XYZ coordinates in the owning coordinate system. Other entries retain their positions relative to the first. The original hole or group is unchanged.

The new hole or group does not remove material until it is added to a receiving body with +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.

{{< forge-details "Complete examples" >}}

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< /forge-details >}}

**Copy, rotate and place a hole composition:** {{< forge-example-link "main" "examples/hole_composition/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-placed-at/1.json)

{{< /forge-details >}}

#### PlacedHole.rotate {#primitives3d-hole-rotate}

**Method** — Rotate hole entries and drilling directions around the first entry.

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Syntax**

```python
placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) &#124; None | — | None | Principal axis in the owning coordinate system.  |
| angle | float &#124; None | — | None | Fixed rotation angle in degrees about axis.  |
| x | float &#124; None | — | None | Fixed rotation angle in degrees about the owning X axis.  |
| y | float &#124; None | — | None | Fixed rotation angle in degrees about the owning Y axis.  |
| z | float &#124; None | — | None | Fixed rotation angle in degrees about the owning Z axis.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Behavior and limitations**

Rotate a freely placed hole or group about its first entry. The first entry stays fixed, and other entries and all drilling directions rotate with it. When multiple angles are supplied, the rotations are applied in X, Y and Z order in the owning coordinate system. The original hole or group is unchanged.

Specify either a principal axis and angle or the individual axis angles in degrees. Apply the resulting hole or group to a body using +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.

{{< forge-details "Complete examples" >}}

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< /forge-details >}}

**Copy, rotate and place a hole composition:** {{< forge-example-link "main" "examples/hole_composition/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79a86513ecb5e568815bbbbad1d17412d5d3253b/current/step0185/api-examples/primitives3d.hole-rotate/1.json)

{{< /forge-details >}}

