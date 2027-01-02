---
title: "Features"
---


## Reference {#modeling-api}

Step: **step0200** · Qualification: **passed**

Source revision: `6d2b76301be9a7c050006934770d679d36d46f5e`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#features--standalone-calls}

#### Coil {#features-coil}

**Function** — Wind round wire about Z.

**Usage**

```python
from cbpf import Coil

model = Coil(d=40, section_d=2, pitch=8, turns=3)
```

**Syntax**

```python
Coil(*, d, section_d, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Helix centerline diameter in mm.  |
| section_d | Scalar | — | Required | Circular wire diameter in mm.  |
| axis | [Axis](../geometry/#geometry-axis) | — | Axis.Z | Axis.Z is the supported helix axis.  |
| pitch | Scalar &#124; None | — | None | Axial rise per turn in mm.  |
| height | Scalar &#124; None | — | None | Total helix rise in mm excluding the axial extent of the section.  |
| turns | Scalar &#124; None | — | None | Positive number of revolutions. Fractions are allowed.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Behavior and limitations**

Supply exactly two of pitch, height and turns. Height equals pitch times turns. Three turns at 8 mm pitch give a 24 mm rise and a 26 mm overall height with 2 mm wire.

{{< forge-details "Complete examples" >}}

**Wind round wire about Z**

```python
from cbpf import Coil

model = Coil(d=40, section_d=2, pitch=8, turns=3)
```

{{< /forge-details >}}

**Wind round wire about Z:** {{< forge-example-link "dev" "examples/profile_coil/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_coil/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_coil/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_coil/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.coil/1.json)

{{< /forge-details >}}

#### feature {#features-feature}

**Function** — Name one modeling operation for later reference.

**Usage**

Give one applied cut a stable authored history label.

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

**Syntax**

```python
feature(name, *, suppressed=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |
| suppressed | bool | — | False | Initial suppression state for cuts.  |

**Returns:** Feature. A reference to the named modeling operation.

**Behavior and limitations**

Use feature as a context manager to assign a name to exactly one supported operation, such as a Box, cut or revolve join. It returns a Feature reference, not a separate body. Contexts cannot be nested or reused.

**Configurations.** Use the completed Feature as a configuration column. A named Box may be used when it is the component's sole direct body. A completed component also exposes its named features through feature(name).

**Initial state.** Set suppressed=True for a cut that should initially be inactive. Its operation remains in the model so it can be restored. Initial suppression is available only for cuts.

For feature patterns, prefer passing the original applied hole or cutter directly rather than introducing a name solely for repetition.

{{< forge-details "Complete examples" >}}

**Legacy named cut pattern**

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

{{< /forge-details >}}

**Legacy named cut pattern:** {{< forge-example-link "dev" "examples/shape_pattern_feature/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.feature/1.json)

{{< /forge-details >}}

#### Loft {#features-loft}

**Function** — Create a solid between two closed sketch sections.

**Usage**

Create a circular frustum.

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

**Syntax**

```python
Loft(sections, *, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sections | list&#91;Sketch&#93; | — | Required | Exactly two ordered completed standalone sketches.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape3D. The solid between the sections.

**Behavior and limitations**

Create a solid connecting two closed cross-sections. Pass exactly two distinct completed standalone sketches, in section order, belonging to the same owning context.

The sketches must lie on parallel principal planes with different signed normal offsets. Each must define one closed region. Parameter-dependent section offsets remain editable.

Use an optional name for a standalone body. An unnamed loft without additional transformations can also be added to or subtracted from the receiving body using + or -. Guide rails, open sections and approximations using sampled extrusions are not supported by this operation.

{{< forge-details "Complete examples" >}}

**Circular frustum**

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

{{< /forge-details >}}

**Circular frustum:** {{< forge-example-link "dev" "examples/loft_frustum/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.loft/1.json)

{{< /forge-details >}}

### Methods and operators {#features--methods-and-operators}

#### Shape3D.chamfer {#features-chamfer}

**Method** — Bevel selected edges with equal or unequal setbacks.

**Usage**

Bevel all vertical edges.

```python
from cbpf import Box, Edges
model = Box(80, 50, 15).chamfer(1, edges=Edges.VERTICAL)
```

Specify asymmetric setbacks for one cardinal edge.

```python
from cbpf import Box, FRONT, LEFT
model = Box(80, 50, 15).chamfer(2, distance2=4, edges=FRONT + LEFT)
```

**Syntax**

```python
shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive setback in mm.  |
| distance2 | Scalar &#124; None | — | None | Optional second positive setback in mm.  |
| flip | bool | — | False | Request reversed setback order; unsupported in the qualified SolidCraft implementation.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include tangent continuations of the selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape3D. One beveled body.

**Behavior and limitations**

Remove material along selected edges to create a bevel. Distance is a positive setback measured in millimeters on the adjacent faces. Supply distance2 for a second, unequal setback. The flip argument requests the opposite ordering of the two setbacks, but flip=True is not supported by the qualified SolidCraft implementation.

**Edge selection.** Use Edges to select groups of edges by direction, face boundary or original profile names. Two cardinal directions can identify a shared edge. A list of XYZ points in the owning component's coordinates selects fixed locations. Curved edges qualify as horizontal only when their actual geometry confirms that they lie in a horizontal plane.

By default, only the selected edges are modified. Set tangent_chain=True to include their tangent continuations. The optional name labels the operation for later edge selection; it does not rename the body.

{{< forge-details "Complete examples" >}}

**Vertical edges**

```python
from cbpf import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

**Asymmetric chamfer**

```python
from cbpf import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, distance2=distance2_mm, edges=FRONT + LEFT)
```

{{< /forge-details >}}

**Vertical edges:** {{< forge-example-link "dev" "examples/chamfer_vertical/model.py" >}}

**Asymmetric chamfer:** {{< forge-example-link "dev" "examples/chamfer_asymmetric/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.chamfer/2.json)

{{< /forge-details >}}

#### Shape3D.draft {#features-draft}

**Method** — Tilt selected planar faces around a neutral plane.

**Usage**

Narrow the two side faces of a rectangular block.

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

Widen only the inclined flanks of a trapezoid toward negative X.

```python
from cbpf import Axis, Direction, Plane, Polygon2D, Sketch

with Sketch("Section", plane=Plane.YZ, offset=24) as section:
    Polygon2D(
        [
            ("bottom", (-6, 0)),
            ("right_flank", (6, 0)),
            ("top", (3, 6)),
            ("left_flank", (-3, 6)),
        ]
    )
body = section.extrude(12, dir=Direction.NEGATIVE, name="Slide")
model = body.draft(
    angle_deg=-5,
    faces=(body.segments["left_flank"], body.segments["right_flank"]),
    neutral_plane=Plane.YZ.move(x=24),
    pull=-Axis.X,
)
```

**Syntax**

```python
shape.draft(angle_deg, *, faces, neutral_plane, pull=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| angle_deg | Scalar | — | Required | Signed draft angle in degrees.  |
| faces | [Faces](../geometry/#geometry-faces) &#124; SegmentReference &#124; list&#91;[Faces](../geometry/#geometry-faces) &#124; SegmentReference&#93; &#124; tuple&#91;[Faces](../geometry/#geometry-faces) &#124; SegmentReference, ...&#93; | — | Required | Distinct cardinal faces or original straight profile segment references.  |
| neutral_plane | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) | — | Required | Standard or translated standard plane retaining its section.  |
| pull | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) &#124; None | — | None | Direction parallel or opposite to the neutral plane normal; defaults to that normal.  |

**Returns:** Shape3D. The same solid with its selected faces drafted.

**Behavior and limitations**

Apply a signed draft angle to selected planar faces of a solid. The neutral plane fixes the section where the original dimensions are retained. The selected faces lean inward for a positive angle and outward for a negative angle along the pull direction.

Select distinct cardinal faces in the owning component's coordinates, or use body.segments&#91;"name"&#93; to select the side face made by a straight profile segment. The latter is supported on a direct one-sided extrusion of one straight, unrounded contour on a standard or offset sketch plane. A segment reference must belong to that original contour. Each selection must identify one actual planar face; selecting the same face twice is rejected.

Use a standard or translated standard neutral plane; the plane position may depend on parameters. The pull direction defaults to the plane normal, or may be reversed. Angles must be finite, nonzero and strictly between -90 and 90 degrees. SolidCraft may refuse geometry that cannot be built. Named segment selection after other body operations, curved or rounded contours, multiple regions, patterned or constrained sketches, raw points, rotated neutral planes and applied Draft repetition are not supported.

{{< forge-details "Complete examples" >}}

**Selected side draft**

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

**Inclined profile flank Draft**

```python
from cbpf import Axis, Direction, Plane, Polygon2D, Sketch

with Sketch("Section", plane=Plane.YZ, offset=24) as section:
    Polygon2D(
        [
            ("bottom", (-6, 0)),
            ("right_flank", (6, 0)),
            ("top", (3, 6)),
            ("left_flank", (-3, 6)),
        ]
    )
body = section.extrude(12, dir=Direction.NEGATIVE, name="Slide")
model = body.draft(
    angle_deg=-5,
    faces=(body.segments["left_flank"], body.segments["right_flank"]),
    neutral_plane=Plane.YZ.move(x=24),
    pull=-Axis.X,
)
```

{{< /forge-details >}}

**Selected side draft:** {{< forge-example-link "dev" "examples/draft_box/model.py" >}}

**Inclined profile flank Draft:** {{< forge-example-link "dev" "examples/draft_profile/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/draft_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/draft_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/draft_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.draft/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.draft/2.json)

{{< /forge-details >}}

#### Shape2D.extrude {#features-extrude}

**Method** — Extrude a planar profile to create a solid.

**Usage**

Extrude a 60 × 40 mm rectangle by 40 mm.

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**Syntax**

```python
profile.extrude(distance, *, dir=None, name=None, taper_deg=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape3D. A new solid preserving the original planar source and extent.

**Behavior and limitations**

Create a solid directly from an independent planar profile.

**Distance and direction.** Measure the extrusion along the positive normal of the XY plane. The distance is in millimeters and must be finite and nonzero. A positive value extends along +Z; a negative value extends along -Z. If you specify dir, the distance must be positive.

For example, extrude(10) extends from Z=0 to Z=10, extrude(-10) from Z=-10 to Z=0, and extrude(10, dir=Direction.BOTH) from Z=-5 to Z=5. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) extends from Z=-2 to Z=8. Do not combine a tuple with dir. The scalar distance may contain parameter expressions, including independently editable tuple bounds. A zero-initial expression remains editable; at least one initial side must extend beyond the sketch plane.

**Plane and profile selection.** Independent profiles use Plane.XY. Use Sketch.extrude for a sketch on another plane or when selecting particular closed regions by points inside them.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

**Taper.** Use taper_deg on a finite one-sided extrusion of a closed profile or selected sketch region, independently of its drawing entities. Positive angles expand away from the sketch plane; negative angles contract. Literal zero produces a straight extrusion; a parameter initially equal to zero remains editable. Ordinary region selection and result restrictions still apply. The CAD system must be able to construct the offset geometry; an invalid offset fails. Taper excludes through-all, symmetric, interval and shifted/reference extents. A parameter-driven signed distance must initially be positive. Verified examples cover straight-sided contours, curved boundaries, selected annular regions and joined or cut material. Other combinations depend on the existing extrusion support and CAD geometry validity.

{{< forge-details "Complete examples" >}}

**Extrusion in the positive direction**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**Extrusion in the negative direction**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

**Symmetric extrusion about the sketch plane**

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

**Extrusion between two signed extent bounds**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

**Remove material with an extruded profile**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

**Join an extruded profile to a body**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

**Retain the overlapping volume of two solids**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

**Editable path width and corner radius**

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

{{< /forge-details >}}

**Extrusion in the positive direction:** {{< forge-example-link "dev" "examples/extrude_positive/model.py" >}}

**Extrusion in the negative direction:** {{< forge-example-link "dev" "examples/extrude_negative/model.py" >}}

**Symmetric extrusion about the sketch plane:** {{< forge-example-link "dev" "examples/extrude_symmetric/model.py" >}}

**Extrusion between two signed extent bounds:** {{< forge-example-link "dev" "examples/extrude_interval/model.py" >}}

**Remove material with an extruded profile:** {{< forge-example-link "dev" "examples/extrude_cut/model.py" >}}

**Join an extruded profile to a body:** {{< forge-example-link "dev" "examples/extrude_union/model.py" >}}

**Retain the overlapping volume of two solids:** {{< forge-example-link "dev" "examples/extrude_intersection/model.py" >}}

**Editable path width and corner radius:** {{< forge-example-link "dev" "examples/parameter_path_radius/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude/8.json)

{{< /forge-details >}}

#### Sketch.extrude {#features-extrude-sketch}

**Method** — Extrude a sketch to create a solid or a cutting tool.

**Usage**

Extrude an annular sketch into a 40 mm long tube.

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

Plate with a hole

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

Only the circular disk

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

Entire rectangle without a hole

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

Terminate at an independently editable plane.

```python
from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

reach_mm = Parameter("reach_mm", 30)
upper = Plane.XY.move(z=reach_mm)
with Sketch("Profile") as sketch:
    Circle2D(d=10)
model = sketch.extrude((0, ToObject(upper)))
```

**Syntax**

```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0, start_offset=0, from_object=None, to_next=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;ExtentSide, ExtentSide&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Cut through the entire support body. Use only in subtraction; omit distance, dir and name.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; ProfileSelection &#124; None | — | None | Points in the sketch XY plane identifying closed regions, or a selection from a pattern in the same sketch.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |
| start_offset | Scalar | mm | 0 | Signed start offset along the sketch normal.  |
| from_object | [Plane](../geometry/#geometry-plane) &#124; [ConstructionPlane](../geometry/#geometry-constructionplane) &#124; None | — | None | Reusable parallel reference plane defining the finite extrusion start.  |
| to_next | bool | — | False | One-sided termination at the next body; omit distance and do not use BOTH.  |

**Returns:** Shape3D. A Shape3D representing a solid, independent text solids or a cutting tool.

**Behavior and limitations**

Extrude a completed sketch along its plane normal. Use the resulting solid on its own, add it to another body with +, or subtract it with -. A through-all extrusion is a cutting tool, not a standalone solid.

**Distance and direction.** Measure the extrusion along the positive normal of the sketch plane. The distance is in millimeters and must be finite and nonzero. A positive value follows the normal; a negative value reverses it. If you specify dir, the distance must be positive.

Measured along the sketch normal, extrude(10) spans 0 to 10 mm, extrude(-10) spans -10 to 0 mm, and extrude(10, dir=Direction.BOTH) spans -5 to 5 mm. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) spans -2 to 8 mm along the normal. Do not combine a tuple with dir. The scalar distance may contain parameter expressions, including independent signed tuple bounds.

**Open and reference bounds.** None inside a tuple is an unbounded side; a zero value is a finite endpoint. Open bounds require subtraction from the exact support body and cannot be named. For a finite reference end use ToObject(plane, offset=0) in the corresponding tuple position. Use a reusable parallel construction plane; offset follows that side's travel direction. A body-face end reference is not included in this initial contract. For example, extrude((0, ToObject(upper))) extends from the sketch to upper.

**Start and next body.** start_offset shifts the start along the sketch normal, independent of extrusion direction. from_object selects a reusable parallel plane as the start of a finite extrusion. The start controls do not combine with open/reference ends or To Next. to_next=True stops at the next body in the chosen direction. Use it without distance or BOTH; it uses earlier material in declaration order. It creates a separate solid or cuts an exact receiver, not an automatic join. These modes do not add support for arbitrary faces, occurrences, taper, independent text or sheet-specific operations.

**Repeating a finite applied extrusion.** An ordinary unnamed finite sketch extrusion selected as an applied feature can use a positioned standard sketch or a scalar start_offset. Its join or cut is applied directly to the exact receiver. Retain the tool variable and use it as the feature mirror source. No construction plane is needed for a scalar start offset. The independent tool and sheet restrictions remain.

**Profile selection.** Use local XY points to select the closed material regions to extrude. Each point identifies a region, not a radius or selection area. Nested boundaries form distinct regions.

For a centered 60 x 40 mm rectangle containing a centered circle of diameter 8 mm, select (-20, 0) for the plate with a hole, (0, 0) for the circular disk, or both points for the entire rectangle.

To extrude only selected members of a sketch pattern, pass a selection from that pattern. The selection refers to positions in the original grid. It does not suppress or remove curves from the sketch.

**Through-all cuts.** Define the sketch on an actual Face or a supported cardinal body reference such as plate.top, not the origin or center reference. Set through_all=True and subtract the resulting tool from that same support body. This creates a through cut, not an independent infinite solid. To repeat the cut with a body pattern, retain the extrusion in a variable and pass that exact variable as the pattern source after subtraction. Omit distance, dir and name when using through_all=True.

**Sketch plane and attached geometry.** An explicit Sketch retains its defined plane. A sketch defined on a Face remains attached to that face. A sketch on a supported top, bottom, front, back, left or right datum retains the coordinate system of that datum. SolidCraft uses the corresponding face or a construction plane linked to the source geometry, where supported.

A finite extrusion used to add or remove material from a body can refer to a supported datum of an earlier extrusion. Its position and orientation follow that datum, while the Boolean operation acts on the current body. This is separate from through-all cutting.

See the Sketch definition for supported side datums on simple profiles, fixed rotations and datums on joined bodies. Forge does not derive arbitrary contour-side datums or general extreme points of a cut or intersection from the initial SolidCraft geometry.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

A finite cut or join may use several separate closed regions in a sketch on a standard plane that is not attached to another body. The extrusion tool must be unnamed, must not be moved or copied, and the sketch may contain supported sketch patterns and mirrors. This does not establish support for standalone extrusion into multiple bodies, named or copied tools with multiple regions, or operations that produce multiple receiver bodies.

**Independent lettering.** A sketch containing one Text2D entity on a standard plane can be extruded into separate closed bodies, one for each disconnected material region. Letter openings remain empty. Use a finite one-sided distance and position the text with its sketch coordinates. The result cannot be given one body name or used as a single-body operand. Existing face-attached raised and engraved lettering remains supported.

**Taper.** Use taper_deg on a finite one-sided extrusion of a closed profile or selected sketch region, independently of its drawing entities. Positive angles expand away from the sketch plane; negative angles contract. Literal zero produces a straight extrusion; a parameter initially equal to zero remains editable. Ordinary region selection and result restrictions still apply. The CAD system must be able to construct the offset geometry; an invalid offset fails. Taper excludes through-all, symmetric, interval and shifted/reference extents. A parameter-driven signed distance must initially be positive. Verified examples cover straight-sided contours, curved boundaries, selected annular regions and joined or cut material. Other combinations depend on the existing extrusion support and CAD geometry validity.

{{< forge-details "Complete examples" >}}

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Tube extruded from two concentric circles**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**Extrusion from the XZ sketch plane**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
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

**Plate with a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

**Only the circular disk**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

**Entire rectangle without a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

{{< /forge-details >}}

**Face-attached through cut:** {{< forge-example-link "dev" "examples/face_through/model.py" >}}

**Tube extruded from two concentric circles:** {{< forge-example-link "dev" "examples/extrude_tube/model.py" >}}

**Extrusion from the XZ sketch plane:** {{< forge-example-link "dev" "examples/extrude_xz/model.py" >}}

**Editable plate with movable hole:** {{< forge-example-link "dev" "examples/parameter_plate/model.py" >}}

**Plate with a hole:** {{< forge-example-link "dev" "examples/profile_points_outside/model.py" >}}

**Only the circular disk:** {{< forge-example-link "dev" "examples/profile_points_inside/model.py" >}}

**Entire rectangle without a hole:** {{< forge-example-link "dev" "examples/profile_points_both/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.extrude-sketch/7.json)

{{< /forge-details >}}

#### Shape3D.fillet {#features-fillet}

**Method** — Round selected edges with a constant radius.

**Usage**

Round the four vertical edges of a rectangular block.

```python
from cbpf import Box, Edges
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
```

Round the upper circular rim of a drilled plate.

```python
from cbpf import Box, Cylinder
plate = Box(80, 50, 15) - Cylinder(d=12, h=30)
model = plate.fillet(2, edges=[(6, 0, 7.5)])
```

**Syntax**

```python
shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar | — | Required | Positive radius in mm.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic edge selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include tangent continuations of the selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape3D. One rounded body.

**Behavior and limitations**

Replace sharp edges with rounded surfaces of the specified positive radius in millimeters.

**Edge selection.** Use Edges to select groups of edges by direction, face boundary or original profile names. Two cardinal directions can identify a shared edge. A list of XYZ points in the owning component's coordinates selects fixed locations. Curved edges qualify as horizontal only when their actual geometry confirms that they lie in a horizontal plane.

By default, only the selected edges are modified. Set tangent_chain=True to include their tangent continuations. The optional name labels the operation for later edge selection; it does not rename the body.

{{< forge-details "Complete examples" >}}

**Vertical edges**

```python
from cbpf import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

**Top face edges**

```python
from cbpf import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

**Hole rim**

```python
from cbpf import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
```

{{< /forge-details >}}

**Vertical edges:** {{< forge-example-link "dev" "examples/fillet_vertical/model.py" >}}

**Top face edges:** {{< forge-example-link "dev" "examples/fillet_top/model.py" >}}

**Hole rim:** {{< forge-example-link "dev" "examples/fillet_hole/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.fillet/3.json)

{{< /forge-details >}}

#### Sketch.pipe {#features-pipe}

**Method** — Form a hollow tube or a solid rod.

**Usage**

```python
from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = guide.pipe(d=10, wall=2)
```

**Syntax**

```python
sketch.pipe(*, d, wall=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Outside diameter in mm.  |
| wall | Scalar &#124; None | — | None | Inward wall thickness in mm below half the diameter. Omit for a solid rod.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Behavior and limitations**

Use a completed sketch containing a straight line or a line followed by a tangent arc. A 10 mm diameter with a 2 mm inward wall leaves a 6 mm bore.

{{< forge-details "Complete examples" >}}

**Form a hollow tube or a solid rod**

```python
from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = guide.pipe(d=10, wall=2)
```

{{< /forge-details >}}

**Form a hollow tube or a solid rod:** {{< forge-example-link "dev" "examples/profile_pipe/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_pipe/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_pipe/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_pipe/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.pipe/1.json)

{{< /forge-details >}}

#### Sketch.revolve {#features-revolve}

**Method** — Revolve one closed sketch profile around a coplanar axis.

**Usage**

Turn a cylinder around X.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=Axis.X, name="Turned")
```

Revolve a profile on a positioned and rotated plane.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
with Sketch("Radial", plane=plane) as profile:
    Rectangle2D(4, 10).move(x=2, y=5)
model = profile.revolve(axis=Axis.X, name="Turned")
```

**Syntax**

```python
sketch.revolve(*, axis, angle=360, sym=False, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) &#124; [AxisLine](../geometry/#geometry-axisline) | — | Required | Coplanar owner-local direction through the positioned sketch origin or explicit axis line.  |
| angle | Scalar | deg | 360 | Positive total sweep.  |
| sym | bool | — | False | Sweep equally to both sides.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape3D. The revolved solid.

**Behavior and limitations**

Rotate the region of a completed standalone sketch around an axis lying in its plane. The sketch must contain one closed profile.

**Axis placement.** On a positioned or rotated construction plane, Axis.X, Axis.Y and Axis.Z select a direction in the owning coordinate system through the sketch origin. The same applies to a Sketch with explicit origin or rotation. The origin may depend on parameters; the rotation must be fixed. The axis must lie in the sketch plane.

For a standard-plane Sketch using offset, specify an AxisLine whose normal coordinate matches the sketch offset, including its parameter relationship.

Use AxisLine for an intentionally different coplanar axis. The axis position must remain provably coplanar when parameters change.

**Sweep.** Angle is the total positive rotation in degrees, up to 360. With sym=True, half the requested angle is swept in each direction.

An unnamed and untransformed revolve can be applied directly to a body with + to add material or - to remove it. The original applied revolve can subsequently be selected as a feature pattern source within the supported histories.

{{< forge-details "Complete examples" >}}

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

**Positioned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
with Sketch("Radial", plane=plane) as profile:
    Rectangle2D(4, 10).move(x=2, y=5)

model = profile.revolve(axis=Axis.X, name="Turned")
```

{{< /forge-details >}}

**Turned cylinder:** {{< forge-example-link "dev" "examples/revolve_cylinder/model.py" >}}

**Positioned cylinder:** {{< forge-example-link "dev" "examples/positioned_revolve/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.revolve/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.revolve/2.json)

{{< /forge-details >}}

#### Sketch.coil {#features-section_coil}

**Method** — Wind a custom radial section about Z.

**Usage**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Section", plane=Plane.YZ) as section:
    Rectangle2D(1, 1).move(x=10.5)
model = section.coil(axis=Axis.Z, pitch=8, height=20)
```

**Syntax**

```python
sketch.coil(*, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) | — | Axis.Z | Axis.Z is the supported helix axis.  |
| pitch | Scalar &#124; None | — | None | Axial rise per turn in mm.  |
| height | Scalar &#124; None | — | None | Total helix rise in mm excluding the axial extent of the section.  |
| turns | Scalar &#124; None | — | None | Positive number of revolutions. Fractions are allowed.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Behavior and limitations**

Position a closed section in a radial plane clear of the axis. Choose two of pitch, turns and height. A 20 mm rise at 8 mm pitch gives 2.5 turns. The section adds its axial span to the overall height.

{{< forge-details "Complete examples" >}}

**Wind a custom radial section about Z**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Section", plane=Plane.YZ) as section:
    Rectangle2D(1, 1).move(x=10.5)
model = section.coil(axis=Axis.Z, pitch=8, height=20)
```

{{< /forge-details >}}

**Wind a custom radial section about Z:** {{< forge-example-link "dev" "examples/profile_section_coil/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_section_coil/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_section_coil/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_section_coil/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.section_coil/1.json)

{{< /forge-details >}}

#### Shape3D.circular_pattern {#features-shape-circular-pattern}

**Method** — Repeat a body or applied feature around an axis.

**Usage**

Repeat a hole around an axis, leaving one empty position.

```python
from cbpf import Box, Hole

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top, x=25)
plate = plate + hole
model = plate.circular_pattern(hole, count=4, suppress=[2])
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

Repeat a rectangular body set as a whole.

```python
from cbpf import Box

seed = Box(6, 6, 6).move(x=20, y=5)
grid = seed.rectangular_pattern(count=(2, 2), spacing=(10, 10))
model = grid.circular_pattern(count=2, angle=360)
```

**Syntax**

```python
shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None, suppress=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body or a supported complete body set.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;int&#93; &#124; None | — | None | Initial zero-based feature positions to omit.  |

**Returns:** Shape3D. Pattern result.

**Behavior and limitations**

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and angle.** Count includes the original and must evaluate to an integer from 2 to 500. Angle is a nonzero signed angular extent with magnitude at most 360 degrees. The axis passes through the origin of the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Applied modifiers and groups.** Repeat an immediate fillet or chamfer on corresponding existing edges. Supply a sequence of distinct applied sources to repeat selected operations together in their original timeline order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command.

**Omitting instances.** Use suppress to omit zero-based initial positions in ascending signed angular order, without wrapping angles at 360 degrees. A negative angle or reversal changes the order. The angular pitch is angle/count for a full circle and angle/(count-1) for a partial circle. The original cannot be omitted. Excluded steps remain excluded when restored after a saved count reduction. Pitch or angle edits can move the corresponding position. Duplicate and out-of-range indices are invalid.

**Complete body sets.** An ordinary rectangular pattern result can be repeated as a whole by omitting source. The supported SolidCraft combination is a root-level rectangular set followed by a circular repeat about Axis.Z with start alignment and no reversal or omission. The outer count and signed angle may be literal or parameter-driven. The two pattern results must be unnamed and unannotated, and the producer and seed cannot also be used independently. All original and generated grid bodies participate, even when the initial grid count is one. The source grid counts, pitches, seed dimensions, outer count and angle remain editable after saving. Other set operations are not supported.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded as applied-feature sources.

**Applied joins.** Select the tool immediately after joining it to the receiver. A direct cylinder join has been verified in this mode, including saved count and angle edits. Other direct join geometries are not yet measured in this mode. Separate-tool consuming joins remain limited to the supported linear row.

**Limitations.** Arbitrary histories, copied bodies, unsupported composite tool types, body or sheet omission, earlier or grouped additive joins and Boss patterns are not qualified.

{{< forge-details "Complete examples" >}}

**circular pattern**

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

{{< /forge-details >}}

**circular pattern:** {{< forge-example-link "dev" "examples/shape_pattern_circular/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-circular-pattern/1.json)

{{< /forge-details >}}

#### Shape3D.linear_pattern {#features-shape-linear-pattern}

**Method** — Repeat a body or applied feature along a straight line.

**Usage**

Repeat a hole along a row, leaving two empty positions.

```python
from cbpf import Box, Hole

plate = Box(100, 80, 10)
hole = Hole(d=8).on(plate.top)
plate = plate + hole
model = plate.linear_pattern(
    hole, count=5, spacing=18, alignment="center", suppress=[0, 4]
)
```

Repeat a previously applied cutter directly.

```python
from cbpf import Box, Cylinder

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
plate = plate - cutter
plate = plate.linear_pattern(cutter, count=4, spacing=30)
```

Repeat a drafted additive tool on the same stock.

```python
from cbpf import Axis, Box, Faces, Plane

stock = Box(44, 60, 12).move(z=6)
key = Box(20, 8, 6).move(x=12, y=-15, z=14)
key = key.draft(
    3, faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=2), pull=Axis.X,
)
stock = stock + key
model = stock.linear_pattern(key, count=3, spacing=15, direction=Axis.Y)
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

Distribute four bodies over a fixed span of 90 mm.

```python
from cbpf import Box

model = Box(10, 6, 4).linear_pattern(count=4, extent=90)
```

Repeat five bodies with a cyclic list of gaps.

```python
from cbpf import Box

model = Box(4, 3, 2).linear_pattern(count=5, spacing_list=[10, 20, 30])
```

Fit copies in 80 mm, including a final copy at 80 mm.

```python
from cbpf import Box

model = Box(4, 3, 2).linear_pattern(
    spacing=30, extent=80, copy_at_end=True
)
```

**Syntax**

```python
shape.linear_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, feature=None, suppress=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body.  |
| count | Scalar &#124; None | — | None | Number including the original; omit only with spacing and extent.  |
| spacing | Scalar &#124; None | — | None | Signed nonzero pitch with count; positive pitch with extent, in mm.  |
| extent | Scalar &#124; None | — | None | Positive total first-to-last distance in mm.  |
| spacing_list | list&#91;Scalar&#93; &#124; None | — | None | Positive cyclic gaps in mm with count.  |
| copy_at_end | bool | — | False | Add the exact end position with spacing and extent.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Direction in the owning component.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;int&#93; &#124; None | — | None | Initial zero-based feature positions to omit.  |

**Returns:** Shape3D. Pattern result.

**Behavior and limitations**

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Distance choices.** Count includes the original and must evaluate to an integer from 1 to 500. A count of one keeps the editable original. Choose one of these forms:

- count and spacing: a signed nonzero center-to-center pitch. - count and extent: a positive total first-to-last distance. - count and spacing_list: a cyclic list of positive gaps, starting again from the original on each side. - spacing and extent: a positive pitch and positive total span, with the count derived from them. Set copy_at_end=True to add the exact end position when the span is not divisible by the pitch.

Distances are in millimeters and may be parameter expressions. Negative spacing is supported only with ordinary count and spacing. In centered alignment, derived spacing uses half the total span on each side. The pitch must fit within the available span; the resulting count includes any end copies.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Applied modifiers and groups.** Repeat an immediate fillet or chamfer on corresponding existing edges, or supply a sequence of distinct applied sources to repeat selected operations together in their original order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command.

**Omitting instances.** Use suppress to omit zero-based initial positions in ascending order along the authored direction. Alignment, reversal and the initial spacing sign determine the original's index. For a centered five-instance row, suppress=&#91;0, 4&#93; leaves the middle three positions. The original cannot be omitted. Excluded steps remain excluded when restored after a saved count reduction. Distance edits can move the omitted logical position; a newly created endpoint is not automatically omitted. Duplicate and out-of-range indices are invalid.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded.

**Applied joins.** Immediately after joining a tool, supply that tool as source. SolidCraft has been verified with direct box and cylinder joins, finite straight or rounded closed Path2D sketch extrusions, and centered rows of direct two-section Loft joins and cuts. Center alignment keeps the original fixed; the extra instance in an even row is on the positive side unless reversed. For a separately realized tool, including a supported drafted tool or moved extrusion, repeat the consuming join on the receiver, not the independent tool. Separate-tool joins support a start-aligned, unreversed row without omissions.

**Limitations.** Arbitrary histories, copied bodies, unsupported composite tool types and body or sheet omission are not supported. Earlier additive joins across an uninterrupted material-application history are admitted by exact native feature identity; intervening body transforms remain excluded. Boss patterns and unmeasured combinations are not qualified. Other source and option combinations require verification.

{{< forge-details "Complete examples" >}}

**linear pattern**

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

**Named cut pattern**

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

**Linear pattern with fixed extent**

```python
from cbpf import Axis, Box

count_count = 4
extent_mm = 90

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, extent=extent_mm, direction=Axis.X)
```

{{< /forge-details >}}

**linear pattern:** {{< forge-example-link "dev" "examples/shape_pattern_linear/model.py" >}}

**Named cut pattern:** {{< forge-example-link "dev" "examples/shape_pattern_feature/model.py" >}}

**Linear pattern with fixed extent:** {{< forge-example-link "dev" "examples/shape_pattern_extent/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-linear-pattern/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-linear-pattern/3.json)

{{< /forge-details >}}

#### Shape3D.path_pattern {#features-shape-path-pattern}

**Method** — Repeat a body or applied feature along a closed sketch path.

**Usage**

Repeat a hole along a turning path, leaving one empty position.

```python
from cbpf import Box, Hole, Polygon2D, Sketch

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top)
plate = plate + hole
with Sketch("Guide") as path:
    Polygon2D([(0, 0), (20, 0), (20, 30), (0, 30)])
model = plate.path_pattern(hole, path=path, count=4, spacing=20, suppress=[1])
```

Repeat a body along a closed path.

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
seed = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

**Syntax**

```python
shape.path_pattern(source=None, *, path, count, spacing, feature=None, suppress=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;int&#93; &#124; None | — | None | Initial zero-based feature positions to omit.  |

**Returns:** Shape3D. The repeated bodies or features.

**Behavior and limitations**

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Path.** Supply a completed sketch on a principal plane containing exactly one closed Polygon2D or Path2D contour without corner rounding, explicit origin, rotation or sketch patterns. Its curves are followed in definition order. All copies retain the original orientation.

**Count and pitch.** Count includes the original and must evaluate to an integer from 2 to 500. Spacing is a positive distance in millimeters measured along the path.

**Applied modifiers and groups.** Repeat an immediate fillet or chamfer on corresponding existing edges, or supply a sequence of distinct applied sources to repeat selected operations together in their original order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command.

**Omitting instances.** Use suppress to omit zero-based positions in increasing travel distance from the original station. For a closed path, distances continue in the same order when the path returns to its starting point. The original cannot be omitted. Excluded steps remain excluded when restored after a saved count reduction. Pitch or angle edits can move the corresponding position. Duplicate and out-of-range indices are invalid.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded.

**Applied joins.** Select the tool immediately after joining it to the receiver. A direct cylinder join has been verified in this mode, including saved count and pitch edits. Other direct join geometries are not yet measured in this mode. Separate-tool consuming joins remain limited to the supported linear row.

**Limitations.** Open paths and other orientation modes are not supported. Arbitrary histories, unsupported composite tool types, body or sheet omission, earlier or grouped additive joins and Boss patterns are not qualified.

{{< forge-details "Complete examples" >}}

**Closed contour pattern**

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

{{< /forge-details >}}

**Closed contour pattern:** {{< forge-example-link "dev" "examples/shape_pattern_path/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-path-pattern/1.json)

{{< /forge-details >}}

#### Shape3D.rectangular_pattern {#features-shape-rectangular-pattern}

**Method** — Repeat a body or applied feature in a rectangular grid.

**Usage**

Repeat an applied hole directly without a feature context.

```python
from cbpf import Box, Hole

plate = Box(100, 60, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
```

Repeat a hole and its entry bevel together, omitting one grid position.

```python
from cbpf import Box, Edges, Faces, Hole, feature

plate = Box(100, 80, 10)
hole = Hole(d=8).on(plate.top)
with feature("Bore"):
    plate = plate + hole
beveled = plate.chamfer(
    0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
)
model = beveled.rectangular_pattern(
    [hole, beveled], count=(3, 3), spacing=20,
    alignment="center", suppress=[(0, 0)],
)
```

Repeat a reusable composed tapered blind cutter.

```python
from cbpf import Anchor, Axis, Box, Cone, Cylinder, Plane

plate = Box(100, 10, 40)
hole = Cylinder(d=3, h=1.5, axis=Axis.Y, anchor=Anchor.FRONT) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=1.5)
bore = hole.move(x=-30, y=-5, z=-10)
plate = plate - bore
plate = plate.rectangular_pattern(
    bore, count=(3, 2), spacing=20, plane=Plane.XZ
)
```

Repeat a joined annular sketch extrusion.

```python
from cbpf import Anchor, Box, Circle2D, Faces, Sketch

plate = Box(100, 60, 2, anchor=Anchor.BOTTOM)
with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=6).move(x=-20, y=-10)
    Circle2D(d=2.5).move(x=-20, y=-10)
post = sketch.extrude(4)
plate = plate + post
plate = plate.rectangular_pattern(post, count=(2, 2), spacing=(40, 20))
```

Pattern a body.

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

Use different distance choices in two directions.

```python
from cbpf import Box

model = Box(4, 3, 2).rectangular_pattern(
    count=(5, None), spacing=(None, 30),
    spacing_list=([10, 20, 30], None),
    extent=(None, 80), copy_at_end=(False, True),
)
```

**Syntax**

```python
shape.rectangular_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, plane=Plane.XY, alignment='start', reversed=False, feature=None, suppress=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body.  |
| count | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Original-inclusive counts; None for a derived-count direction.  |
| spacing | Scalar &#124; tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Shared pitch or independent pitches in mm.  |
| extent | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Independent total spans in mm.  |
| spacing_list | tuple&#91;list&#91;Scalar&#93; &#124; None, list&#91;Scalar&#93; &#124; None&#93; &#124; None | — | None | Independent cyclic gap lists in mm.  |
| copy_at_end | bool &#124; tuple&#91;bool, bool&#93; | — | False | Add exact endpoints to spacing and extent directions.  |
| plane | [Plane](../geometry/#geometry-plane) | — | Plane.XY | Grid plane in the owning component.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default), center or end position of the original.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial physical grid positions to omit.  |

**Returns:** Shape3D. Pattern result.

**Behavior and limitations**

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source. An eligible applied additive tool may also be selected.

**Ordinary Boolean tool.** Repeat an unnamed, unannotated and unshared cylinder without a source argument, then use the pattern as the right operand of a join or cut. Literal placement and parameter-dependent relative moves are supported with start alignment, no reversal and no omissions. Symbolic placement requires the default XY directions. A positive one-sided extrusion of a literal rectangle or concentric annulus on the exact receiver face may likewise be joined using the default XY grid; attached cutting patterns and other profile types are excluded. Other ordinary body sets are not Boolean operands. See circular_pattern for the supported complete-set repeat.

**Grid.** The two directions follow the named axes of plane. A count of one introduces no additional copies along that axis.

**Distance choices.** Each direction independently accepts count and signed nonzero spacing, count and positive extent, count and a cyclic list of positive gaps, or positive spacing and extent without count. Use None in a pair for an input that does not apply to that axis. A scalar spacing broadcasts to both axes. With spacing and extent, copy_at_end adds the exact endpoint if the pitch does not divide the span. Centered directions use half the span on each side for spacing and extent, and restart cyclic gaps at the original on both sides. Negative spacing reverses travel independently of reversal in the count and spacing form. All distances are in millimeters and may be expressions. Each count includes the original and the initial product must not exceed 500.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can be set independently for the two axes.

**Supported additive features.** The immediate direct join of a cylinder or a sketch extrusion attached to an actual face can be repeated without creating temporary tool bodies. The planner also accepts immediate receiver-bound box and detached finite sketch extrusion joins; the measured grid cases are cylinder and face-attached sketch extrusion. A complete explicitly selected receiver-bound join followed by cuts and optional modifiers can also be repeated; measured dependent groups use cylinder, box and detached extrusion joins. An immediate join grouped with an earlier selected cut uses the same command-span contract. Unrelated intervening operations remain excluded. Separate-tool consuming joins are limited to the supported linear row.

An immediate join of an exclusive unnamed and unannotated cylinder placed by parameter-dependent relative moves may be repeated by selecting that exact applied tool. This case requires a singular source, default XY grid, start alignment, no reversal and no omissions. Count one remains editable. Grouped or named selection of the moved tool is outside this applied-feature extension.

**Supported cutting features.** In addition to holes and direct cuts, an unnamed union of relatively moved Cylinder and Cone cutters can be applied as ordered cuts and repeated together, retaining parameter-dependent placement, dimensions, counts and pitches. Other compound tools have not been verified. A direct cut of multiple profiles in one sketch can be repeated on the original flat sheet before folding; use separate closed regions in that sketch for disjoint openings.

**Applied modifiers and groups.** An immediate fillet or chamfer result can be repeated on corresponding existing edges. Supply a sequence of distinct applied sources to repeat selected operations together in their original timeline order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command. The additive restrictions above also apply to groups.

**Omitting instances.** Use suppress with a list of zero-based (i, j) indices in the initial grid, increasing along the authored axes regardless of pitch sign or reversal. The original seed cannot be omitted. Exclusions retain their logical offsets from the original across saved count edits; an inactive excluded slot remains omitted when restored. The indices are not a dynamic complement of a changing grid.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded.

**Limitations.** Instance omission requires a feature pattern on an ordinary solid. Body and sheet omissions, arbitrary histories, copied bodies and unsupported composite tool types are not qualified. Boss patterns are not supported; no substitute geometry is created.

{{< forge-details "Complete examples" >}}

**rectangular pattern**

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

**Direct consumer Plate**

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

{{< /forge-details >}}

**rectangular pattern:** {{< forge-example-link "dev" "examples/shape_pattern_rectangular/model.py" >}}

**Direct consumer Plate:** {{< forge-example-link "dev" "examples/consumer_plate/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shape-rectangular-pattern/2.json)

{{< /forge-details >}}

#### Shape3D.shell {#features-shell}

**Method** — Hollow a solid with a constant inward wall thickness.

**Usage**

Create an open tray.

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

**Syntax**

```python
shape.shell(thickness, *, open=Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | — | Required | Positive wall thickness in mm.  |
| open | [Faces](../geometry/#geometry-faces) &#124; list&#91;[Faces](../geometry/#geometry-faces)&#93; &#124; tuple&#91;[Faces](../geometry/#geometry-faces), ...&#93; | — | Faces.TOP | Distinct cardinal openings.  |

**Returns:** Shape3D. One inward shelled body.

**Behavior and limitations**

Create a hollow body by offsetting its walls inward. Thickness is the positive wall thickness in millimeters. The outer dimensions are retained.

Use open to specify one or more distinct planar faces to remove. By default, the top face is removed. Face directions are relative to the owning component. Every selected direction must resolve to one actual planar face; missing or ambiguous selections are rejected.

{{< forge-details "Complete examples" >}}

**Open tray**

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

{{< /forge-details >}}

**Open tray:** {{< forge-example-link "dev" "examples/shell_box/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shell/1.json)

{{< /forge-details >}}

#### Sketch.sweep {#features-sweep}

**Method** — Sweep a closed section along a guide.

**Usage**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
```

**Syntax**

```python
sketch.sweep(*, path, scale=1, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| path | Sketch | — | Required | Completed open guide sketch.  |
| scale | Scalar | — | 1 | Ratio of final to initial linear dimensions.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Behavior and limitations**

Place one closed section at the start of a straight guide or a line followed by a tangent arc. A scale of 2 doubles both dimensions at the end. Use a constant section for curved guides.

{{< forge-details "Complete examples" >}}

**Sweep a closed section along a guide**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
```

{{< /forge-details >}}

**Sweep a closed section along a guide:** {{< forge-example-link "dev" "examples/profile_sweep/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_sweep/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_sweep/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/profile_sweep/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.sweep/1.json)

{{< /forge-details >}}


## Material-specific features

- {{< forge-anchor "features-boss" "" >}} [Boss](../plastic/#features-boss)
- {{< forge-anchor "features-contour-flange" "" >}} [Path2D.contour_flange](../sheet-metal/#features-contour-flange)
- {{< forge-anchor "features-flange" "" >}} [Shape3D.flange](../sheet-metal/#features-flange)
- {{< forge-anchor "features-fold" "" >}} [Shape3D.fold](../sheet-metal/#features-fold)
- {{< forge-anchor "features-hem" "" >}} [Shape3D.hem](../sheet-metal/#features-hem)
- {{< forge-anchor "features-lip" "" >}} [Lip](../plastic/#features-lip)
- {{< forge-anchor "features-path-flange" "" >}} [Shape3D.path_flange](../sheet-metal/#features-path-flange)
- {{< forge-anchor "features-perforate" "" >}} [Shape3D.perforate](../sheet-metal/#features-perforate)
- {{< forge-anchor "features-plastic-at" "" >}} [PlasticFeature.at](../plastic/#features-plastic-at)
- {{< forge-anchor "features-plastic-on" "" >}} [PlasticFeature.on](../plastic/#features-plastic-on)
- {{< forge-anchor "features-rest" "" >}} [Rest](../plastic/#features-rest)
- {{< forge-anchor "features-sheet-metal" "" >}} [Sketch.sheet_metal](../sheet-metal/#features-sheet-metal)
- {{< forge-anchor "features-snap-fit" "" >}} [SnapFit](../plastic/#features-snap-fit)
