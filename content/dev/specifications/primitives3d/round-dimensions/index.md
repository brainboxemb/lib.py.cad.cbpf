---
title: "Round primitive size conventions"
sidebar:
  exclude: true
excludeSearch: true
---

Create a circle centered at the local origin.

Snapshot **step0185** · passed (stale)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Plate sketch

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-round-aliases" "Aliases" >}} | Equivalent radius and diameter inputs represent identical geometry. Circle2D, Cylinder and Cone accept exactly one base size convention. Sphere preserves positional or keyword radius as well as r and d.  |
| {{< forge-anchor "spec-round-cone-tip" "Cone tip" >}} | Cone accepts either top_d or top_r, with either base convention. Omission of both top measures or an explicit zero produces an apex. Base size is positive; top size is nonnegative.  |
| {{< forge-anchor "spec-round-validation" "Validation" >}} | Reject missing or conflicting size alternatives and invalid dimensions, including boolean sizes, before backend execution.  |
| {{< forge-anchor "spec-round-symbolic" "Symbolic" >}} | Normalize alternate size conventions while retaining symbolic dependencies and a single authored parameter identity.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Qualification: **passed (stale)**

### Primitives 2D

#### Circle2D {#primitives2d-circle}

Create a circle with its center initially at (0, 0). Specify either the diameter d or the radius r, but not both. The dimension must be positive and is measured in millimeters. For example, d=8 and r=4 describe the same circle.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

Dimensions and position coordinates can be numbers or parameter expressions. Use move to position the circle within the sketch.


```python
Circle2D(*, d=None, r=None)
```

**Usage**

Draw a rectangular plate with two circular holes.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |

**Returns:** Circle2D. A closed planar profile.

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

**Plate sketch with radius and diameter circles**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(r=4).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives2d.circle/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives2d.circle/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives2d.circle/3.json)

### Primitives 3D

#### Cylinder {#primitives3d-cylinder}

Create a circular cylinder. Specify its height h and either its diameter d or radius r, but not both. All dimensions are in millimeters.

**Axis.** The height is measured along the cylinder axis. The default axis is Axis.Z. Use Axis.X, Axis.Y or Axis.Z for a principal direction, or Vector(x, y, z) for another direction. The uppercase strings X, Y and Z are also accepted.

A Vector specifies Cartesian direction components, not angles. Its length does not affect the cylinder height, and it must not be zero. An axis specified by angles is not supported by this constructor.

**Origin.** By default, the origin is the center of the cylinder. Anchor selects a point on the XYZ bounding box after the axis direction has been applied.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected bounding-box point remains fixed when dimensions change and placement remains unchanged. The position retains its dependency on the dimension parameters.


```python
Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to d.  |
| h | Scalar | mm | Required | Height along the axis, finite and positive.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; str | — | Axis.Z | Principal axis or nonzero Cartesian direction.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box after applying the axis direction.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cylinder_diagonal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cylinder_diagonal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cylinder_diagonal/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_cylinder_diagonal/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/8.json)
- [Example 9 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cylinder/9.json)

#### Sphere {#primitives3d-sphere}

Create a sphere. Specify exactly one of radius, r or d. The radius or diameter must be finite and greater than zero, in millimeters.

Sphere(10), Sphere(radius=10), Sphere(r=10) and Sphere(d=20) all describe a sphere with a radius of 10 mm.

**Origin.** By default, the origin is at the center of the sphere. Anchor selects a point on the XYZ bounding box, which may lie outside the spherical surface. A sphere does not have a preferred axis.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected bounding-box point remains fixed when dimensions change and placement remains unchanged. The position retains its dependency on the dimension parameters.


```python
Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a sphere with radius 10 mm.

```python
from cbpf import Sphere

model = Sphere(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar &#124; None | mm | None | Radius, supplied positionally or by keyword; finite and positive.  |
| r | Scalar &#124; None | mm | None | Positive radius; alternative to radius and d.  |
| d | Scalar &#124; None | mm | None | Positive diameter; alternative to radius and r.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sphere/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sphere/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sphere/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/stub_sphere/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.sphere/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.sphere/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.sphere/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.sphere/4.json)

#### Cone {#primitives3d-cone}

Create a cone with a circular base, or a truncated cone with a circular top face. Either end may be wider, and equal end diameters produce a cylinder.

**Dimensions.** Specify exactly one of d and r for the base and at most one of top_d and top_r for the top. Base diameter and height must be greater than zero. Omitting both top dimensions, or specifying zero, creates a pointed end. Radius and diameter can be mixed between the two ends.

**Axis and origin.** The axis points from the base toward the top. Anchor selects a point on the oriented XYZ bounding box, not the midpoint of the cone axis.

**Resizing.** Dimensions can be numbers or parameter expressions. The selected anchor remains fixed during dimension changes. A radius-to-diameter conversion retains its parameter dependencies.

**Limitations.** Parameter changes that turn a pointed end into a planar top face have not yet been verified. Attachment to another body using a relative datum has not yet been verified for this shape.


```python
Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | mm | None | Positive base diameter; alternative to r.  |
| r | Scalar &#124; None | mm | None | Positive base radius; alternative to d.  |
| h | Scalar | mm | Required | Positive axial height.  |
| top_d | Scalar &#124; None | mm | None | Nonnegative top diameter; alternative to top_r; omitted top defaults to zero.  |
| top_r | Scalar &#124; None | mm | None | Nonnegative top radius; alternative to top_d.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; str | — | Axis.Z | Direction from base to top.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape3D. A solid Shape3D. Geometry is generated when the model is evaluated.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cone/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cone/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/cone/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cone/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/primitives3d.cone/2.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Saved edit {#bks-sc-round-saved-edit}

Retain the single authored size parameter in the native user table. In supported saved edits of a bottom-anchored cylinder, sphere or frustum, or a circle extruded upward, measured closed material geometry follows the converted dimensions without moving the bottom datum. 

Realizes: [`SPEC-ROUND-ALIASES`](#spec-round-aliases), [`SPEC-ROUND-SYMBOLIC`](#spec-round-symbolic)

{{< /forge-details >}}

## Verification evidence

**5 verification obligations** · 4 functional specifications · 1 backend specifications

Snapshot: **step0185** · Qualification: **passed (stale)**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-round-sphere-alias" "Sphere alias" "Frontend unit" "ok" "1 passed" >}}

Construct a sphere using each of the four equivalent public forms.

**Acceptance criteria**

- Positional radius 10 serializes radius 10.
- Keyword radius, r and d produce the same neutral dictionary.

Verification ID: `VER-ROUND-SPHERE-ALIAS`

Verifies: [`SPEC-ROUND-ALIASES`](#spec-round-aliases), `primitives3d.sphere`

Owner: unit.frontend

Test: **[TEST-ROUND-SPHERE-ALIAS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_round_dimensions.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_round_dimensions.py::test_sphere_retains_legacy_positional_radius | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-round-equivalent" "Equivalent" "Frontend unit" "ok" "1 passed" >}}

Compare neutral Circle2D, Cylinder and Cone size alternatives.

**Acceptance criteria**

- Circle and cylinder radius and diameter alternatives produce equal IR.
- All four positive base and top convention combinations produce equal Cone IR.
- Explicit zero top radius or diameter is equivalent to an omitted top.

Verification ID: `VER-ROUND-EQUIVALENT`

Verifies: [`SPEC-ROUND-ALIASES`](#spec-round-aliases), [`SPEC-ROUND-CONE-TIP`](#spec-round-cone-tip)

Owner: unit.frontend

Test: **[TEST-ROUND-EQUIVALENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_round_dimensions.py#L26)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_round_dimensions.py::test_radius_diameter_equivalent_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-round-invalid" "Invalid" "Frontend unit" "ok" "18 passed" >}}

Exercise existing invalid size selections across the four constructors.

**Acceptance criteria**

- All 18 missing, conflicting, boolean or invalid size cases raise INVALID_DIMENSION in model_definition.

Verification ID: `VER-ROUND-INVALID`

Verifies: [`SPEC-ROUND-VALIDATION`](#spec-round-validation), [`SPEC-ROUND-CONE-TIP`](#spec-round-cone-tip)

Owner: unit.frontend

Test: **[TEST-ROUND-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_round_dimensions.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Circle2D-kwargs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Circle2D-kwargs7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Circle2D-kwargs8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Circle2D-kwargs9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cone-kwargs13&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cone-kwargs14&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cone-kwargs15&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cone-kwargs16&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cone-kwargs17&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cylinder-kwargs10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cylinder-kwargs11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Cylinder-kwargs12&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Sphere-kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Sphere-kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Sphere-kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Sphere-kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Sphere-kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_round_dimensions.py::test_invalid_round_size_selection&#91;Sphere-kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-round-symbolic" "Symbolic" "Frontend unit" "ok" "1 passed" >}}

Construct four round primitives using one named size parameter.

**Acceptance criteria**

- The neutral model publishes exactly one parameter name.
- Evaluated sphere radius and cylinder and cone diameters match independent values.
- Sphere and cylinder converted dimensions retain binary expression IR.

Verification ID: `VER-ROUND-SYMBOLIC`

Verifies: [`SPEC-ROUND-SYMBOLIC`](#spec-round-symbolic)

Owner: unit.frontend

Test: **[TEST-ROUND-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_round_dimensions.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_round_dimensions.py::test_symbolic_size_conversion_retains_parameter_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-round-saved-edit" "Round saved edit" "Forge native" "ok" "5 passed" >}}

Save and reopen five round-size models and set the one parameter to 10 then 14.

**Acceptance criteria**

- The native user parameter table contains only size_mm and reports no cycles before and after edits.
- Native edits report no errors and return exactly one closed body.
- Independent analytic circle-extrusion, cylinder, sphere and frustum volumes and bounds agree at both sizes.
- The bottom remains at Z zero and the edited native document is saved.

Verification ID: `VER-SC-ROUND-SAVED-EDIT`

Verifies: [`BKS-SC-ROUND-SAVED-EDIT`](#bks-sc-round-saved-edit)

Owner: integration.forge

Test: **[TEST-SC-ROUND-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_round_dimensions_native.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_round_dimensions_native.py::test_round_size_saved_parameter_edit&#91;circle_r&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_round_dimensions_native.py::test_round_size_saved_parameter_edit&#91;cone_r&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_round_dimensions_native.py::test_round_size_saved_parameter_edit&#91;cone_top_r&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_round_dimensions_native.py::test_round_size_saved_parameter_edit&#91;cylinder_r&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_round_dimensions_native.py::test_round_size_saved_parameter_edit&#91;sphere_d&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-ROUND-ALIASES`](#spec-round-aliases) | Aliases | — |
| [`SPEC-ROUND-CONE-TIP`](#spec-round-cone-tip) | Cone tip | — |
| [`SPEC-ROUND-VALIDATION`](#spec-round-validation) | Validation | — |
| [`SPEC-ROUND-SYMBOLIC`](#spec-round-symbolic) | Symbolic | — |
| [`BKS-SC-ROUND-SAVED-EDIT`](#bks-sc-round-saved-edit) | Saved edit | [`SPEC-ROUND-ALIASES`](#spec-round-aliases), [`SPEC-ROUND-SYMBOLIC`](#spec-round-symbolic) |

{{< /forge-details >}}

