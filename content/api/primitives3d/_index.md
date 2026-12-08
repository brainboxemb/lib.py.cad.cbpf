---
title: "Primitives 3D"
---

Create geometry here. For methods on existing objects, see [Shape operations](../shape/).


## Reference {#modeling-api}

Snapshot: **step0125**

Qualified source: `33d2667656c3085e1ab69216c385e9b27f75246b`

Qualification: **passed**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Primitives 3D — Standalone calls

#### Box {#primitives3d-box}

**Constructor** — Create a rectangular solid with a selectable local origin.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

**Behavior and limitations**

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The default origin is the center; Anchor selects min/mid/max on each axis. Dimensions must be finite and strictly positive. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.

**Complete examples**

**Simple box**

```python
from cbpf import Box

model = Box(60, 40, 10)
```

{{< forge-example-link "main" "examples/model.py" >}}

**Box with corner origin**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

{{< forge-example-link "main" "examples/anchor_corner/model.py" >}}

**Parametric bottom anchor (consumer regression)**

```python
from cbpf import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

{{< forge-example-link "main" "examples/parametric_bottom_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.box/3.json)

#### Cone {#primitives3d-cone}

**Constructor** — Create a native cone with a selectable origin.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

**Behavior and limitations**

A native cone or frustum. Equal base and top diameters are allowed; either may be wider. The anchor selects the oriented Cartesian bounds, not the axial midpoint. The base diameter and height must be positive. Parameter edits that change an apex into a planar face are not yet qualified. Literal and symbolic dimensions retain the anchor during parameter edits. Relative datum attachment is not yet qualified for this primitive. Supply exactly one of d and r for the base; supply at most one of top_d and top_r for the top. Either top measure may be mixed with either base measure. Omission of both top measures gives an apex. Explicit zero is valid, including top_r=0. Radius-to-diameter conversion retains symbolic dependencies.

**Complete examples**

**Cone**

```python
from cbpf import Cone

Cone(d=40, h=30, top_d=20)
```

{{< forge-example-link "main" "examples/cone/model.py" >}}

**Mixed diameter and radius frustum**

```python
from cbpf import Cone

Cone(d=40, top_r=10, h=30)
```

{{< forge-example-link "main" "examples/cone_mixed_radius/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/cone/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/cone/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/cone/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cone/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cone/2.json)

#### CounterboreHole {#primitives3d-counterbore-hole}

**Constructor** — Create a cylindrical head recess above the drill.

**Usage**

Drill the named plate.

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| counterbore_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to counterbore_r.  |
| counterbore_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to counterbore_d.  |
| counterbore_depth | Scalar | — | Required | Recess depth in mm.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Behavior and limitations**

Create a cylindrical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.

**Complete examples**

**hole_counterbore**

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

{{< forge-example-link "main" "examples/hole_counterbore/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_counterbore/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_counterbore/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_counterbore/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.counterbore-hole/1.json)

#### CountersinkHole {#primitives3d-countersink-hole}

**Constructor** — Create a conical head recess above the drill.

**Usage**

Drill the named plate.

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| countersink_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to countersink_r.  |
| countersink_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to countersink_d.  |
| countersink_angle | Scalar | — | 90 | Included angle in degrees.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Behavior and limitations**

Create a conical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.

**Complete examples**

**hole_countersink**

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

{{< forge-example-link "main" "examples/hole_countersink/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_countersink/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_countersink/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_countersink/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.countersink-hole/1.json)

#### Cylinder {#primitives3d-cylinder}

**Constructor** — Create an oriented cylindrical solid with a selectable origin.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum after applying the axis direction.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

**Behavior and limitations**

Create a cylinder centered on its local XYZ origin. The height is along its axis, not necessarily Z. Supply exactly one of d (diameter) or r (radius); both are equivalent size specifications. Axis.X, Axis.Y and Axis.Z select principal directions; Vector(x, y, z) selects an arbitrary direction.

A Vector contains Cartesian components, not angles. Its magnitude does not affect the cylinder height; a zero vector is not a valid axis. Uppercase string tokens X, Y and Z retain production Forge compatibility. Anchor selects the oriented XYZ bounds datum. Angle constructors are deferred. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.

**Complete examples**

**Cylinder Z**

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

{{< forge-example-link "main" "examples/cylinder_z/model.py" >}}

**Cylinder X**

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

{{< forge-example-link "main" "examples/cylinder_x/model.py" >}}

**Cylinder Y**

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

{{< forge-example-link "main" "examples/cylinder_y/model.py" >}}

**Diagonal cylinder**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

{{< forge-example-link "main" "examples/cylinder_diagonal/model.py" >}}

**Scaled vector**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

{{< forge-example-link "main" "examples/cylinder_scaled/model.py" >}}

**Arbitrary direction**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

{{< forge-example-link "main" "examples/cylinder_arbitrary/model.py" >}}

**Negative direction**

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

{{< forge-example-link "main" "examples/cylinder_negative/model.py" >}}

**Horizontal cylinder resting on Z zero**

```python
from cbpf import Anchor, Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
```

{{< forge-example-link "main" "examples/anchored_cylinder/model.py" >}}

**Cylinder by radius**

```python
from cbpf import Cylinder

Cylinder(r=5, h=20)
```

{{< forge-example-link "main" "examples/cylinder_radius/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/8.json)
- [Example 9 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.cylinder/9.json)

#### Hole {#primitives3d-hole}

**Constructor** — Create a simple blind or through-all hole.

**Usage**

Drill the named plate.

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Behavior and limitations**

Create a simple blind or through-all hole. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.

**Complete examples**

**hole_simple**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

{{< forge-example-link "main" "examples/hole_simple/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole/1.json)

#### OvalTube {#primitives3d-oval-tube}

**Function** — Create a native elliptical hollow section.

**Usage**

Create a hollow section.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Behavior and limitations**

Compose an exact ellipse extrusion with an inward native shell. Width must exceed depth, and wall must be below the minimum radius of curvature. Use Tube for equal diameters.

**Complete examples**

**OvalTube example**

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

{{< forge-example-link "main" "examples/tube_oval/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.oval-tube/1.json)

#### RectTube {#primitives3d-rect-tube}

**Function** — Create a native rectangular hollow section.

**Usage**

Create a hollow section.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Behavior and limitations**

Compose one existing solid primitive with a native inward shell, opening both axial ends. Keep the original bounds datum.

**Complete examples**

**RectTube example**

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

{{< forge-example-link "main" "examples/tube_rect/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.rect-tube/1.json)

#### Sphere {#primitives3d-sphere}

**Constructor** — Create a spherical solid with a selectable origin.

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
| radius | Scalar &#124; None | mm | None | Legacy positional or keyword radius, finite and positive.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to radius and d.  |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to radius and r.  |
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

**Behavior and limitations**

Create a sphere centered on the local XYZ origin with a finite positive radius in millimeters. Supply exactly one of legacy radius (positional or keyword), r or d. Sphere(10), Sphere(radius=10), Sphere(r=10) and Sphere(d=20) are equivalent. No change to positional semantics. Anchor selects a bounds datum, which may be outside the curved surface. The sphere has no orientation axis. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.

**Complete examples**

**Sphere**

```python
from cbpf import Sphere

model = Sphere(10)
```

{{< forge-example-link "main" "examples/sphere/model.py" >}}

**Moved sphere**

```python
from cbpf import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

{{< forge-example-link "main" "examples/moved_sphere/model.py" >}}

**Absolute sphere with explicit anchor**

```python
from cbpf import Anchor, Sphere

model = Sphere(10, anchor=Anchor.BOTTOM).at(5, 6, 20, anchor=Anchor.TOP)
```

{{< forge-example-link "main" "examples/absolute_sphere/model.py" >}}

**Sphere by diameter**

```python
from cbpf import Sphere

Sphere(d=20)
```

{{< forge-example-link "main" "examples/sphere_diameter/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.sphere/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.sphere/4.json)

#### TaperedBox {#primitives3d-tapered-box}

**Function** — Create a straight rectangular base and inward drafted top.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape. One editable native solid.

**Behavior and limitations**

The transition is measured from the bottom. The inset is the inward offset of each side at the top. Compose a straight extrusion and a native tapered extrusion joined to the exact lower body.

**Complete examples**

**TaperedBox example**

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

{{< forge-example-link "main" "examples/tapered_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/tapered_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/tapered_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/tapered_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.tapered-box/1.json)

#### ThreadedHole {#primitives3d-threaded-hole}

**Constructor** — Create a native tapped hole; cosmetic unless modeled.

**Usage**

Drill the named plate.

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Syntax**

```python
ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thread | str | — | Required | Native standard designation.  |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |
| hand | Literal&#91;'right', 'left'&#93; | — | right | Thread handedness.  |
| thread_depth | Scalar &#124; None | — | None | Optional independent thread depth in mm.  |
| modeled | bool | — | False | Cut a physical thread groove.  |
| ease_out | Scalar &#124; Literal&#91;'standard', 'short'&#93; &#124; None | — | None | Modeled groove runout length or standard option.  |

**Returns:** Hole. A hole operation awaiting placement.

**Behavior and limitations**

Create a native tapped hole; cosmetic unless modeled. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair, or omit both for the standard drill. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.

**Complete examples**

**hole_threaded**

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

{{< forge-example-link "main" "examples/hole_threaded/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_threaded/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_threaded/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_threaded/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.threaded-hole/1.json)

#### Torus {#primitives3d-torus}

**Constructor** — Create a native torus with a selectable origin.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape without backend execution.

**Behavior and limitations**

A native ring torus around Z. Both dimensions are radii, with 0 &lt; minor &lt; major. Use rotate to change orientation. The anchor selects the Cartesian bounds. Literal and symbolic dimensions retain the anchor during parameter edits. Relative datum attachment is not yet qualified for this primitive.

**Complete examples**

**Torus**

```python
from cbpf import Torus

Torus(major=30, minor=5)
```

{{< forge-example-link "main" "examples/torus/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/torus/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/torus/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/torus/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.torus/1.json)

#### Tube {#primitives3d-tube}

**Function** — Create a native round hollow section.

**Usage**

Create a hollow section.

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
| anchor | [Anchor](../geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Behavior and limitations**

Compose one existing solid primitive with a native inward shell, opening both axial ends. Keep the original bounds datum.

**Complete examples**

**Tube example**

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

{{< forge-example-link "main" "examples/tube_round/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.tube/1.json)

### Primitives 3D — Methods and operators

#### Hole.at {#primitives3d-hole-at}

**Method** — Place a hole at an absolute surface entry.

**Usage**

Drill a centered plate.

```python
from cbpf import Box, Hole

model = Box(60, 40, 10) + Hole(d=6, through_all=True).at(0, 0, 5)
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

**Returns:** PlacedHole. Placed operation; apply it using + to a Shape.

**Behavior and limitations**

Return a placed hole operation at the XYZ point in receiver-owner coordinates. The point must lie on the actual receiving surface. When direction is omitted, the CAD backend resolves the inward surface normal. Native through-all depth starts at this entry. Initial inferred-direction execution requires one actual planar face interior. Missing or ambiguous edge/corner entries fail explicitly. Native saved-design edits retain original coordinate expressions; Forge's initial query guard is not rerun by independent CAD edits.

**Complete examples**

**Absolute entry**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

{{< forge-example-link "main" "examples/hole_simple/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-at/1.json)

#### Composition {#primitives3d-hole-compose}

**Operator** — Compose two placed holes into an ordered, reusable drilling intent.

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Behavior and limitations**

Compose two placed holes into an ordered, reusable drilling intent. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< forge-example-link "main" "examples/hole_composition/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-compose/1.json)

#### PlacedHole.copy {#primitives3d-hole-copy}

**Method** — Copy the complete ordered drilling intent with independent operation identities.

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Behavior and limitations**

Copy the complete ordered drilling intent with independent operation identities. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< forge-example-link "main" "examples/hole_composition/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-copy/1.json)

#### PlacedHole.move {#primitives3d-hole-move}

**Method** — Translate all entry points relatively without changing drill directions.

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Behavior and limitations**

Translate all entry points relatively without changing drill directions. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< forge-example-link "main" "examples/hole_composition/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-move/1.json)

#### Hole.on {#primitives3d-hole-on}

**Method** — Place a native hole on an actual planar face.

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
| target | Face &#124; [Reference](../geometry/#geometry-reference) | — | Required | Exact receiver face or cardinal datum.  |
| x | Scalar | — | 0 | Face-local X offset in mm.  |
| y | Scalar | — | 0 | Face-local Y offset in mm.  |

**Returns:** PlacedHole. Placed operation; apply it using + to the exact receiver.

**Behavior and limitations**

Select the exact receiver's Face, or its unambiguous cardinal datum. Offsets x and y are local to the attached native face sketch. By default drill into the face; an explicit direction is passed to the native single hole. The sketch point follows upstream face and parameter changes. A local TOP datum on a composed receiver selects the unique highest outward planar support in its authored local direction, as observed by the backend. Explicit Face selection still requires a unique normal match. Equal-height highest faces, missing support and different receiver snapshots are rejected. Independent sketches on Plane.XY support local top and bottom after positive or negative extrusion. The selected outward cap determines the inward drilling direction, not the sign of the extrusion. A bottom face has reversed local Y relative to XY; use y=-world_y for a matching point on an unshifted XY extrusion. Other extrusion planes and general rotated local references remain unqualified. Keep the placed Hole in a variable to use it directly as a pattern source.

**Complete examples**

**Face hole**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

{{< forge-example-link "main" "examples/hole_face/model.py" >}}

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

{{< forge-example-link "main" "examples/extrusion_hole_bottom/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_face/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_face/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_face/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-on/2.json)

#### PlacedHole.at {#primitives3d-hole-placed-at}

**Method** — Place the first entry at an absolute owner-coordinate point.

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Behavior and limitations**

Place the first entry at an absolute owner-coordinate point. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< forge-example-link "main" "examples/hole_composition/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-placed-at/1.json)

#### PlacedHole.rotate {#primitives3d-hole-rotate}

**Method** — Rotate all entries and drill directions about the first entry in XYZ order.

**Usage**

Author one reusable pair.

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
| axis | [Axis](../geometry/#geometry-axis) &#124; None | — | None | Principal owner axis.  |
| angle | float &#124; None | — | None | Fixed degrees with axis.  |
| x | float &#124; None | — | None | Fixed degrees around owner X.  |
| y | float &#124; None | — | None | Fixed degrees around owner Y.  |
| z | float &#124; None | — | None | Fixed degrees around owner Z.  |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Behavior and limitations**

Rotate all entries and drill directions about the first entry in XYZ order. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

{{< forge-example-link "main" "examples/hole_composition/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/643bca83fdb5c87b3be971570d7ea6c61b7e74e5/current/step0125/api-examples/primitives3d.hole-rotate/1.json)

