---
title: "Finite extrusion of planar sources"
sidebar:
  exclude: true
excludeSearch: true
---

Extrude a planar profile to create a solid.

Snapshot **step0200** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Extrusion in the positive direction

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/extrude_positive/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-extrude-extent" "Extent" >}} | A finite scalar follows the authored sketch normal; a negative scalar reverses it. Explicit direction uses a positive magnitude, BOTH splits the total thickness, and ordered finite interval bounds initially span zero and may retain independent expressions. Invalid or ambiguous extents fail. |
| {{< forge-anchor "spec-extrude-source" "Source" >}} | Preserve the exact authored profile or explicit sketch as the neutral source, including the independent Boolean planar intent; do not replace it with a measured solid. |
| {{< forge-anchor "spec-extrude-examples" "Examples" >}} | The documented finite rectangle, nested circular tube and supported rectangle/circle Boolean examples realize one closed solid with the expected signed bounds and volume; explicit XZ sketch preserves its plane. General planar regions, attached datums, through-all cuts and grid region selection are not inferred from these examples. |
| {{< forge-anchor "spec-extrude-detached-cut" "Detached cut" >}} | A finite detached explicit standard-plane sketch with multiple closed regions may be subtracted as one unnamed, unshifted, non-copied tool without sketch patterns. Preserve native profile selection, symbolic extent and exact receiver; standalone multiple bodies and split receiver results are not implied. |
| {{< forge-anchor "spec-extrude-taper" "Taper" >}} | Finite single-direction extrusion of a closed planar profile or selected sketch region accepts a signed angular expression taper_deg independently of the drawing entity types. Positive expands from the sketch plane; negative contracts. Literal zero retains the previous straight IR and commands. Symbolic zero remains editable. Existing selection and result rules apply; invalid offset geometry fails. Through-all, symmetric, interval and shifted/reference extents remain outside this scope. |
| {{< forge-anchor "spec-extrude-owner-label" "Owner label" >}} | Independent component definitions may reuse local sketch and named edge operation labels. Authored labels and owner-local semantic identities remain unchanged; linked occurrences share their source definition. |
| {{< forge-anchor "spec-tapered-box" "Box" >}} | TaperedBox has a rectangular base up to from_z measured from the bottom and an inward drafted upper section with inset per side. Dimensions and inset are positive; transition lies strictly inside height and inset below half either side. Preserve the selected outer bounds anchor and symbolic height/inset. |
| {{< forge-anchor "spec-loft-composite-datum" "Composite datum" >}} | A current joined body with Box and finite extrusion or two-section loft operands may use an authored cardinal datum. Loft support is bounded to its two axial caps. Resolve the support from both operands and preserve symbolic extrema, not arbitrary native face selection. |
| {{< forge-anchor "spec-extrude-text" "Text" >}} | Extrude a single editable text entity on an independent standard sketch plane into separate closed bodies for all disconnected material regions. Preserve enclosed letter openings, font, baseline position, height and finite one-sided depth through saved parameter edits. Treat the independent lettering as a terminal result, without single-body naming or subsequent single-body operations. Existing attached lettering remains unchanged. |
| {{< forge-anchor "spec-extrude-independent-extents" "Independent extents" >}} | Preserve independently editable signed bounds on both planar and Sketch extrusion, including zero-initial expressions. On Sketch, None within a tuple is an unbounded side, usable only as a tool on its exact support receiver. Reference ends and starts use supported reusable planes, and To Next is one-sided standalone creation or exact receiver cut. Conflicting modes and unqualified material participation fail. |
| {{< forge-anchor "spec-extrude-detached-join" "Detached join" >}} | Join multiple closed regions from one finite standard-plane sketch to one existing receiver, using the same unnamed, unshifted, non-copied tool restrictions as detached cuts. Preserve the symmetric total length and symbolic dimensions; standalone multi-body results remain separate. |
| {{< forge-anchor "spec-extrude-patterned-boolean" "Patterned boolean" >}} | Apply a complete finite detached sketch with supported pattern or mirror operations to its exact single receiver in one join or cut, preserving the authored profile selection and editable sketch operations. Independent multi-body tools and sheet restrictions remain separate. |
| {{< forge-anchor "spec-extrude-positioned-repeat" "Positioned repeat" >}} | Repeat an ordinary finite applied sketch extrusion join or cut, including a positioned standard sketch or scalar start offset, using its original applied operation on the exact receiver. Preserve the editable offset and extent without requiring a construction plane or a separate cutter. Existing ownership, sheet and independent body restrictions remain. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0200**

Qualified source: `6d2b76301be9a7c050006934770d679d36d46f5e`

Qualification: **passed**

### Features

#### extrude {#features-extrude}

Create a solid directly from an independent planar profile.

**Distance and direction.** Measure the extrusion along the positive normal of the XY plane. The distance is in millimeters and must be finite and nonzero. A positive value extends along +Z; a negative value extends along -Z. If you specify dir, the distance must be positive.

For example, extrude(10) extends from Z=0 to Z=10, extrude(-10) from Z=-10 to Z=0, and extrude(10, dir=Direction.BOTH) from Z=-5 to Z=5. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) extends from Z=-2 to Z=8. Do not combine a tuple with dir. The scalar distance may contain parameter expressions, including independently editable tuple bounds. A zero-initial expression remains editable; at least one initial side must extend beyond the sketch plane.

**Plane and profile selection.** Independent profiles use Plane.XY. Use Sketch.extrude for a sketch on another plane or when selecting particular closed regions by points inside them.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

**Taper.** Use taper_deg on a finite one-sided extrusion of a closed profile or selected sketch region, independently of its drawing entities. Positive angles expand away from the sketch plane; negative angles contract. Literal zero produces a straight extrusion; a parameter initially equal to zero remains editable. Ordinary region selection and result restrictions still apply. The CAD system must be able to construct the offset geometry; an invalid offset fails. Taper excludes through-all, symmetric, interval and shifted/reference extents. A parameter-driven signed distance must initially be positive. Verified examples cover straight-sided contours, curved boundaries, selected annular regions and joined or cut material. Other combinations depend on the existing extrusion support and CAD geometry validity.


```python
profile.extrude(distance, *, dir=None, name=None, taper_deg=0)
```

**Usage**

Extrude a 60 × 40 mm rectangle by 40 mm.

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../../../api/geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape3D. A new solid preserving the original planar source and extent.

**Complete examples**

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

#### extrude {#features-extrude-sketch}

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


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0, start_offset=0, from_object=None, to_next=False)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;ExtentSide, ExtentSide&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Cut through the entire support body. Use only in subtraction; omit distance, dir and name.  |
| dir | [Direction](../../../api/geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; ProfileSelection &#124; None | — | None | Points in the sketch XY plane identifying closed regions, or a selection from a pattern in the same sketch.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |
| start_offset | Scalar | mm | 0 | Signed start offset along the sketch normal.  |
| from_object | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) &#124; None | — | None | Reusable parallel reference plane defining the finite extrusion start.  |
| to_next | bool | — | False | One-sided termination at the next body; omit distance and do not use BOTH.  |

**Returns:** Shape3D. A Shape3D representing a solid, independent text solids or a cutting tool.

**Complete examples**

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

### Primitives 3D

#### TaperedBox {#primitives3d-tapered-box}

Create a rectangular solid with a constant cross-section at the bottom and four inward-sloping sides above a specified height.

**Dimensions.** Length and width describe the lower section along X and Y. Height is the total dimension along Z. The transition from_z is measured upward from the bottom, regardless of the selected anchor. It must lie strictly between zero and height.

Inset is the inward offset of each side at the top. It must be positive and less than half the smaller of length and width. The top dimensions are length − 2 × inset and width − 2 × inset.

For a 60 × 40 × 10 mm solid with from_z=5 and inset=5, the lower 5 mm retain the full cross-section, and the top measures 50 × 30 mm.

**Origin.** Anchor selects a point on the outer bounding box as the local origin. The two sections form one solid.


```python
TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a bottom-anchored tapered box.

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Outer X dimension.  |
| width | Scalar | mm | Required | Outer Y dimension.  |
| height | Scalar | mm | Required | Total height.  |
| from_z | Scalar | mm | Required | Transition height from the bottom.  |
| inset | Scalar | mm | Required | Top inset per side.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One solid with editable dimensions.

**Complete examples**

**Rectangular solid with tapered top**

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/tapered_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/tapered_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/tapered_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/primitives3d.tapered-box/1.json)

### Primitives 2D

#### Text2D {#primitives2d-text}

Place a single line of text on a standard sketch plane or a planar body face. Extrude it on an independent plane to create separate letter solids, or on a face to raise or engrave lettering. Enclosed openings in letters such as O remain open.

**Size and position.** Height is the capital-letter height in millimeters, not the overall font size. The move method offsets the text baseline. Choose a font family installed in the CAD execution environment.

**Independent letters.** Use one Text2D entity in the sketch, then Sketch.extrude with a finite one-sided distance. Each disconnected material region forms a closed solid; for example, the dot of a lowercase i is separate. Spaces retain their layout without producing solids. Position the lettering in the sketch before extrusion. Height, baseline position and extrusion depth can be parameter driven. The independent lettering is a final result; do not assign one body name, body material or appearance, or use it as an operand of another single-body operation.

**Limitations.** Text must contain 1 to 1000 printable ASCII characters and must not consist only of spaces. Height must be greater than 0.000001 mm and less than 100000 mm. Mixed sketch geometry, multiline or curved text, and symmetric or through-all text extrusions are not supported.


```python
Text2D(text, *, height=6, font='DejaVu Sans Bold')
```

**Usage**

Create five standalone letters, 20 mm high and 3 mm thick.

```python
from cbpf import Plane, Sketch, Text2D

with Sketch("Letters", plane=Plane.XY) as text:
    Text2D("HELLO", height=20, font="DejaVu Sans Bold")

model = text.extrude(3)
```

Raise text on a plate.

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| text | str | — | Required | Nonblank printable ASCII single-line text.  |
| height | Scalar | — | 6 | Positive capital height in mm.  |
| font | str | — | DejaVu Sans Bold | Font family installed in the CAD execution environment.  |

**Returns:** Text2D. A text entity in the active sketch.

**Complete examples**

**Independent extruded letters**

```python
from cbpf import Plane, Sketch, Text2D

with Sketch("Letters", plane=Plane.XY) as text:
    Text2D("HELLO", height=20, font="DejaVu Sans Bold")

model = text.extrude(3)
```

**Raised editable text**

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/text2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/text2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/text2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/primitives2d.text/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/primitives2d.text/2.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Finite {#bks-sc-extrude-finite}

Realize the qualified finite example matrix through one native sketch and one extrusion feature, preserving the sketch identity and literal two-sided interval distances. Retain the expected geometry and sketch plane through save/reopen.

Realizes: [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent), [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source), [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples)

#### solidcraft · Detached cut {#bks-sc-extrude-detached-cut}

Bind one native extrusion cut to the observed target, without realizing separate cutter solids. Retain the single-receiver guard and existing independent tool histories; saved changes to plane offset and depth retain both cavities.

Realizes: [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut)

#### solidcraft · Taper {#bks-sc-extrude-taper}

Lower the angular dependency directly to native solid.extrude taper. Preserve authored extent and exact receiver for an applied join; no Loft, numerical angle snapshot or extra topology approximation.

Realizes: [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper)

#### solidcraft · Owner label {#bks-sc-extrude-owner-label}

Inspect the native timeline namespace at the first explicit feature name in each component-model owner group. Reserve unique physical sketch and named modifier labels, preserving the original when free and resolving a collision with a deterministic suffix. Bind actual native identities; do not rename neutral sketches or operation selectors.

Realizes: [`SPEC-EXTRUDE-OWNER-LABEL`](#spec-extrude-owner-label)

#### solidcraft · Box {#bks-sc-tapered-box}

Construct a straight rectangular lower extrusion and a native tapered extrusion joined to the exact receiver via its authored top datum. Preserve symbolic angle and height; no loft or independent tool.

Realizes: [`SPEC-TAPERED-BOX`](#spec-tapered-box), [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper)

#### solidcraft · Composite datum {#bks-sc-loft-composite-datum}

Apply finite extrusion to the exact current receiver using the authored support plane and symbolic maximum; reject unqualified loft side datums.

Realizes: [`SPEC-LOFT-COMPOSITE-DATUM`](#spec-loft-composite-datum)

#### solidcraft · Text {#bks-sc-extrude-text}

Select the observed material region boundaries of one editable SolidCraft text sketch, excluding enclosed letter openings. Create separate bodies in one extrusion and validate the exact observed body count and identities. Retain the single-body rule for ordinary creation and attached operations.

Realizes: [`SPEC-EXTRUDE-TEXT`](#spec-extrude-text)

#### solidcraft · Independent extents {#bks-sc-extrude-independent-extents}

Lower each authored side independently, retaining scalar expressions even when initially zero. Use the single unbounded side as the primary Through All direction; bind exact observed construction plane IDs for reference ends and starts. Preserve exact selected material receiver and actual feature identity through parameter changes and reopening.

Realizes: [`SPEC-EXTRUDE-INDEPENDENT-EXTENTS`](#spec-extrude-independent-extents)

#### solidcraft · Detached join {#bks-sc-extrude-detached-join}

Bind one SolidCraft extrusion join to the existing receiver with all selected regions and the authored symmetric extent. Do not create temporary tool bodies.

Realizes: [`SPEC-EXTRUDE-DETACHED-JOIN`](#spec-extrude-detached-join)

#### solidcraft · Patterned boolean {#bks-sc-extrude-patterned-boolean}

Use the existing applied extrusion path for a patterned sketch; select all profiles unless the author selected specific regions. Preserve the receiver and reject unexpected body effects.

Realizes: [`SPEC-EXTRUDE-PATTERNED-BOOLEAN`](#spec-extrude-patterned-boolean)

#### solidcraft · Positioned repeat {#bks-sc-extrude-positioned-repeat}

Apply the selected extrusion to its receiver in one SolidCraft extrusion command and bind the repeat to that feature. Preserve the scalar start offset and profile selection; do not broaden consuming Combine eligibility.

Realizes: [`SPEC-EXTRUDE-POSITIONED-REPEAT`](#spec-extrude-positioned-repeat)

{{< /forge-details >}}

## Verification evidence

**28 verification obligations** · 13 functional specifications · 11 backend specifications

Snapshot: **step0200** · Qualification: **passed**

Qualified source: `6d2b76301be9a7c050006934770d679d36d46f5e`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.79.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-extrude-extent" "Extent" "Frontend unit" "ok" "5 passed" >}}

Construct five scalar/directional/interval extents.

**Acceptance criteria**

- ExtrudeIR preserves the rectangle and exact expected signed bounds.

Verification ID: `VER-EXTRUDE-EXTENT`

Verifies: [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-EXTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_extrude.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;-40-None-bounds1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;40-None-bounds0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;40-both-bounds3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;40-negative-bounds2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;distance4-None-bounds4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-source" "Source" "Frontend unit" "ok" "1 passed" >}}

Compare two symmetric extent forms on one Boolean profile.

**Acceptance criteria**

- Bounds match, intents differ and the Boolean source identity is exact.

Verification ID: `VER-EXTRUDE-SOURCE`

Verifies: [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source), [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_extrude.py#L33)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_preserve_source_and_symmetry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-sketch" "Sketch" "Frontend unit" "ok" "1 passed" >}}

Extrude an explicit named sketch.

**Acceptance criteria**

- ExtrudeIR retains the exact SketchIR object.

Verification ID: `VER-EXTRUDE-SKETCH`

Verifies: [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-SKETCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_extrude.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_explicit_sketch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-invalid" "Invalid" "Frontend unit" "ok" "7 passed" >}}

Construct seven invalid extent requests.

**Acceptance criteria**

- Every request raises ForgeError with the expected nonzero diagnostic.

Verification ID: `VER-EXTRUDE-INVALID`

Verifies: [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_extrude.py#L75)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;-40-negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;0-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;True-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;distance3-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;distance4-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;distance5-both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;nan-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-native" "Native" "Forge native" "ok" "9 passed" >}}

Execute nine documented finite examples, inspect history and reopen the saved native file.

**Acceptance criteria**

- One closed body matches independent analytic volume and exact bounds before and after reopening.
- One native sketch and extrusion, exact returned body and sketch identities and two-item timeline; reopened sketch identity, name and world plane agree.
- The interval case sends distances 30 and 10; native design, PNG and execution evidence are retained.

Verification ID: `VER-EXTRUDE-NATIVE`

Verifies: [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples), [`BKS-SC-EXTRUDE-FINITE`](#bks-sc-extrude-finite)

Owner: integration.forge

Test: **[TEST-EXTRUDE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_extrude_native.py#L33)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_cut-83433.62938564083-minimum6-maximum6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_intersection-12566.370614359172-minimum8-maximum8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_interval-96000-minimum3-maximum3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_negative-96000-minimum1-maximum1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_positive-96000-minimum0-maximum0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_symmetric-96000-minimum2-maximum2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_tube-1130.9733552923256-minimum5-maximum5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_union-96000-minimum7-maximum7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_xz-96000-minimum4-maximum4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-detached-plan" "Detached plan" "Backend unit" "ok" "10 passed" >}}

Plan the detached two-profile cut with default and explicit point selection, and seven independent-tool controls.

**Acceptance criteria**

- One cut binds the observed sketch and receiver, retaining symbolic height and depth and exact selected points.
- Standalone, single-entity, named, shifted, copied, single-entity join and intersect cases retain existing new-body lowering.

Verification ID: `VER-EXTRUDE-DETACHED-PLAN`

Verifies: [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut), [`BKS-SC-EXTRUDE-DETACHED-CUT`](#bks-sc-extrude-detached-cut)

Owner: unit.backend

Test: **[TEST-EXTRUDE-DETACHED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_multi_profile_cut_targets_receiver&#91;default&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_multi_profile_cut_targets_receiver&#91;points&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-EXTRUDE-DETACHED-CONTROLS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py#L92)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;copied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;intersect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;join-single&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;shifted&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;single&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;standalone&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-detached-native" "Detached native" "Forge native" "ok" "1 passed" >}}

Cut two independent rectangular cavities in one native operation, reopen and edit height and depth.

**Acceptance criteria**

- One closed body, one sketch and one targeted cut; no separate cutter or combine.
- Independent volume, bounds, both cavity wall and floor locations, and symbolic plane origin agree before and after each saved edit and restore.

Verification ID: `VER-EXTRUDE-DETACHED-NATIVE`

Verifies: [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut), [`BKS-SC-EXTRUDE-DETACHED-CUT`](#bks-sc-extrude-detached-cut)

Owner: integration.forge

Test: **[TEST-EXTRUDE-DETACHED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_detached_multi_profile_cut_native.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_detached_multi_profile_cut_native.py::test_detached_multi_profile_cut_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-taper-plan" "Taper plan" "Frontend unit" "ok" "13 passed" >}}

Author equivalent rectangle/path profiles, multi-entity sketches and selected regions; compare neutral serialization and reject invalid extent and unit combinations.

**Acceptance criteria**

- Default and literal zero retain previous intent.
- Angular parameter including initial zero is retained with deg role and explicit negative direction.

Verification ID: `VER-EXTRUDE-TAPER-PLAN`

Verifies: [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-TAPER-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_tapered_extrude.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_angular_dependency&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_angular_dependency&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-EXTRUDE-TAPER-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_tapered_extrude.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tapered_extrude.py::test_invalid_taper&#91;10-None--90&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_invalid_taper&#91;10-None-90&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_invalid_taper&#91;10-None-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_invalid_taper&#91;10-None-nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_invalid_taper&#91;10-both-5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_invalid_taper&#91;distance5-None-5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-EXTRUDE-TAPER-UNIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_tapered_extrude.py#L77)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_length_parameter_is_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-EXTRUDE-TAPER-PROFILES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_tapered_extrude.py#L136)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_keeps_the_ordinary_profile&#91;independent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_keeps_the_ordinary_profile&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_keeps_the_ordinary_profile&#91;polygon&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_taper_keeps_the_ordinary_profile&#91;selected_region&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-taper-native" "Taper native" "Forge native" "ok" "2 passed" >}}

Execute a non-square rectangle draft and an explicit circle with initially zero editable taper in the negative direction; reopen, edit angle and height, and restore.

**Acceptance criteria**

- One closed body, one native extrusion, expected independent volume, bounds and far-end face area after every edit.

Verification ID: `VER-EXTRUDE-TAPER-NATIVE`

Verifies: [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper), [`BKS-SC-EXTRUDE-TAPER`](#bks-sc-extrude-taper)

Owner: integration.forge

Test: **[TEST-EXTRUDE-TAPER-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_tapered_extrude_native.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_rectangle_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-EXTRUDE-TAPER-CIRCLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_tapered_extrude_native.py#L193)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_circle_negative_direction | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-taper-translate" "Taper translate" "Backend unit" "ok" "3 passed" >}}

Translate neutral profile and explicit selected-sketch extrusion IR with symbolic and literal taper.

**Acceptance criteria**

- Angular parameter survives native translation, including initial zero; default literal zero omits taper. Explicit negative direction and nonzero literal angle map exactly.

Verification ID: `VER-EXTRUDE-TAPER-TRANSLATE`

Verifies: [`BKS-SC-EXTRUDE-TAPER`](#bks-sc-extrude-taper)

Owner: unit.backend

Test: **[TEST-EXTRUDE-TAPER-TRANSLATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_native_taper_translation.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_native_taper_translation.py::test_native_taper_fields&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_native_taper_translation.py::test_native_taper_fields&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-EXTRUDE-TAPER-SELECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_native_taper_translation.py#L35)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_native_taper_translation.py::test_taper_preserves_selected_sketch_regions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-owner-label" "Owner label" "Forge native" "ok" "1 passed" >}}

Execute independent components with the same local sketch and fillet labels, plus one linked occurrence; reopen and edit shared height.

**Acceptance criteria**

- Two physical sketches and two named operations have distinct identities and unique timeline labels; three measured bodies preserve independent positions and exact volume.

Verification ID: `VER-EXTRUDE-OWNER-LABEL`

Verifies: [`SPEC-EXTRUDE-OWNER-LABEL`](#spec-extrude-owner-label), [`BKS-SC-EXTRUDE-OWNER-LABEL`](#bks-sc-extrude-owner-label)

Owner: integration.forge

Test: **[TEST-EXTRUDE-OWNER-LABEL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_owner_local_feature_names_native.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_owner_local_feature_names_native.py::test_owner_local_feature_names | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tapered-box-plan" "Box plan" "Frontend unit" "ok" "7 passed" >}}

Inspect anchored lower sketches, attached upper intent and invalid dimensions.

**Acceptance criteria**

- Bounds datum remains at the origin; symbolic angle and exact receiver survive; invalid dimensions fail.

Verification ID: `VER-TAPERED-BOX-PLAN`

Verifies: [`SPEC-TAPERED-BOX`](#spec-tapered-box)

Owner: unit.frontend

Test: **[TEST-TAPERED-BOX-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_tapered_extrude.py#L96)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_authored_anchor&#91;bottom-origin0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_authored_anchor&#91;center-origin1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_authored_anchor&#91;front_top_right-origin2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-TAPERED-BOX-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_tapered_extrude.py#L125)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_invalid_dimensions&#91;0-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_invalid_dimensions&#91;20-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_invalid_dimensions&#91;5-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_tapered_extrude.py::test_tapered_box_invalid_dimensions&#91;5-20&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tapered-box-native" "Box native" "Forge native" "ok" "2 passed" >}}

Execute a top corner anchored tapered box, save, reopen and edit height, inset and transition.

**Acceptance criteria**

- One closed body, two native extrusions, exact independent bounds, volume and top area after edits.

Verification ID: `VER-TAPERED-BOX-NATIVE`

Verifies: [`SPEC-TAPERED-BOX`](#spec-tapered-box), [`BKS-SC-TAPERED-BOX`](#bks-sc-tapered-box)

Owner: integration.forge

Test: **[TEST-TAPERED-BOX-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_tapered_extrude_native.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_box_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-TAPERED-BOX-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_tapered_extrude_native.py#L158)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_box_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-loft-composite-datum" "Composite datum" "Forge native" "ok" "1 passed" >}}

Join a rectangular loft to a box and cut on the current top; save, reopen, edit loft height and restore.

**Acceptance criteria**

- One closed body, independent bounds and volume, and current cap sketch frame follow every edit.

Verification ID: `VER-LOFT-COMPOSITE-DATUM`

Verifies: [`SPEC-LOFT-COMPOSITE-DATUM`](#spec-loft-composite-datum), [`BKS-SC-LOFT-COMPOSITE-DATUM`](#bks-sc-loft-composite-datum)

Owner: integration.forge

Test: **[TEST-LOFT-COMPOSITE-DATUM](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_historical_cap_native.py#L370)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_historical_cap_native.py::test_box_loft_current_top_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-text" "Text" "Forge native" "ok" "6 passed" >}}

Extrude single and multiple glyphs, enclosed letters, a disconnected dot and spaced letters on standard planes; save, reopen, edit dimensions and reopen the edited result.

**Acceptance criteria**

- One editable sketch and extrusion feature; exact independent body and counter counts, closed solids and signed axial extent.
- Volumes match the material areas times depth; enclosed openings remain empty under a ray along the normal. Height, baseline and thickness edits scale and position the geometry correctly.
- Save/reopen preserves the measured bodies and editable text source.

Verification ID: `VER-EXTRUDE-TEXT`

Verifies: [`SPEC-EXTRUDE-TEXT`](#spec-extrude-text), [`BKS-SC-EXTRUDE-TEXT`](#bks-sc-extrude-text)

Owner: integration.forge

Test: **[TEST-EXTRUDE-TEXT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_extrude_native.py#L156)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering&#91;counter-O-XY--1-1-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering&#91;dot-i-XZ-1-2-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering&#91;multiple_counters-ABP-XY-1-3-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering&#91;single-I-YZ-1-1-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering&#91;space-I O-XY-1-2-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering&#91;word-HELLO-XY-1-5-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-text-example" "Text example" "Forge native" "ok" "1 passed" >}}

Load and execute the documented independent HELLO lettering model.

**Acceptance criteria**

- The neutral model matches the example definition; five separate closed 3 mm thick solids, open O and one editable sketch and extrusion are retained.
- Measured geometry, saved SolidCraft model and preview are available as example evidence.

Verification ID: `VER-EXTRUDE-TEXT-EXAMPLE`

Verifies: [`SPEC-EXTRUDE-TEXT`](#spec-extrude-text), [`BKS-SC-EXTRUDE-TEXT`](#bks-sc-extrude-text)

Owner: integration.forge

Test: **[TEST-EXTRUDE-TEXT-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_extrude_native.py#L349)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_extrude_native.py::test_documented_independent_text | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-text-owners" "Text owners" "Forge native" "ok" "1 passed" >}}

Extrude compact and spaced lettering in two independent components.

**Acceptance criteria**

- Each component owns two distinct closed bodies with equal total material volume; the space increases the measured inter-letter gap.

Verification ID: `VER-EXTRUDE-TEXT-OWNERS`

Verifies: [`SPEC-EXTRUDE-TEXT`](#spec-extrude-text), [`BKS-SC-EXTRUDE-TEXT`](#bks-sc-extrude-text)

Owner: integration.forge

Test: **[TEST-EXTRUDE-TEXT-OWNERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_extrude_native.py#L392)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_extrude_native.py::test_independent_lettering_owners | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-independent-extents-plan" "Independent extents plan" "Frontend unit" "ok" "20 passed" >}}

Construct signed symbolic bounds, reference ends and starts, open sides and To Next through the public API; reject conflicting or unsafe combinations.

**Acceptance criteria**

- Retain each authored expression and the selected plane rather than freezing initial distances.
- Reject open sides without an exact support receiver, implicit To Next joins and conflicting extent modes.

Verification ID: `VER-EXTRUDE-INDEPENDENT-EXTENTS-PLAN`

Verifies: [`SPEC-EXTRUDE-INDEPENDENT-EXTENTS`](#spec-extrude-independent-extents)

Owner: unit.frontend

Test: **[TEST-SYMBOLIC-SIGNED-INTERVAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_independent_extrusion_extents.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_symbolic_signed_interval&#91;0-profile&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_symbolic_signed_interval&#91;0-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_symbolic_signed_interval&#91;4-profile&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_symbolic_signed_interval&#91;4-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-REUSABLE-REFERENCE-AND-OFFSET-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_independent_extrusion_extents.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_reusable_reference_and_offset_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-START-OFFSET-AND-FROM-OBJECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_independent_extrusion_extents.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_start_offset_and_from_object | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-OPEN-INTERVAL-EXACT-RECEIVER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_independent_extrusion_extents.py#L102)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_open_interval_exact_receiver&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_open_interval_exact_receiver&#91;lower&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_open_interval_exact_receiver&#91;upper&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-INVALID-EXTENT-COMBINATIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_independent_extrusion_extents.py#L146)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_invalid_extent_combinations&#91;kwargs9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-TO-NEXT-IS-ONE-SIDED-AND-NEVER-IMPLICIT-JOIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_independent_extrusion_extents.py#L161)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_independent_extrusion_extents.py::test_to_next_is_one_sided_and_never_implicit_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-independent-extents-replay" "Independent extents replay" "integration.backend" "ok" "16 passed" >}}

Execute neutral extent intents, edit independent parameters, save and reopen the model, and compare analytic geometry and feature identity.

**Acceptance criteria**

- Finite signed sides retain editable zero endpoints, expected volume and axial bounds.
- Reference and start modes retain selected construction plane IDs, independent offsets and expected geometry.
- An open cut preserves its exact receiver and unrelated witness body.

Verification ID: `VER-EXTRUDE-INDEPENDENT-EXTENTS-REPLAY`

Verifies: [`SPEC-EXTRUDE-INDEPENDENT-EXTENTS`](#spec-extrude-independent-extents), [`BKS-SC-EXTRUDE-INDEPENDENT-EXTENTS`](#bks-sc-extrude-independent-extents)

Owner: integration.backend

Test: **[TEST-FINITE-SIDE-EDITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_finite_side_edits&#91;initial0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_finite_side_edits&#91;initial1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_finite_side_edits&#91;initial2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-REFERENCE-AND-START-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py#L93)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_reference_and_start_replay&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_reference_and_start_replay&#91;from&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_reference_and_start_replay&#91;negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_reference_and_start_replay&#91;offset&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_reference_and_start_replay&#91;positive&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-EXACT-SUPPORT-OPEN-INTERVAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py#L169)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_exact_support_open_interval&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_exact_support_open_interval&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-TO-NEXT-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py#L224)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_to_next_tracks_nearest_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-REFERENCE-JOIN-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py#L274)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_reference_join_keeps_stop_independent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-EXACT-RECEIVER-EXTENT-MODES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py#L330)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_exact_receiver_additional_modes&#91;mixed_reference&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_exact_receiver_additional_modes&#91;next&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_exact_receiver_additional_modes&#91;outward_open&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_independent_extrusion_extents.py::test_exact_receiver_additional_modes&#91;to_plane&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-independent-extents-public" "Independent extents public" "Forge native" "ok" "2 passed" >}}

Compile documented public Python source for two finite bounds and a reusable plane termination; independently edit both parameters after reopening.

**Acceptance criteria**

- The public source exposes both parameters, creates one named closed solid, and preserves analytic volume and bounds after each edit and reopening.

Verification ID: `VER-EXTRUDE-INDEPENDENT-EXTENTS-PUBLIC`

Verifies: [`SPEC-EXTRUDE-INDEPENDENT-EXTENTS`](#spec-extrude-independent-extents), [`BKS-SC-EXTRUDE-INDEPENDENT-EXTENTS`](#bks-sc-extrude-independent-extents)

Owner: integration.forge

Test: **[TEST-EXTRUDE-PUBLIC-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_public_independent_extrusion_extents.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_independent_extrusion_extents.py::test_public_extent_source_replay&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_public_independent_extrusion_extents.py::test_public_extent_source_replay&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-independent-extents-lowering" "Independent extents lowering" "Backend unit" "ok" "7 passed" >}}

Translate neutral signed, open, reference and next extent intents and validate parallel plane eligibility.

**Acceptance criteria**

- The independent wire fields preserve expressions and the primary open direction; nonparallel reference planes are refused.

Verification ID: `VER-EXTRUDE-INDEPENDENT-EXTENTS-LOWERING`

Verifies: [`BKS-SC-EXTRUDE-INDEPENDENT-EXTENTS`](#bks-sc-extrude-independent-extents)

Owner: unit.backend

Test: **[TEST-EXTRUDE-EXTENT-LOWERING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_independent_extent_lowering&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_independent_extent_lowering&#91;finite&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_independent_extent_lowering&#91;lower&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_independent_extent_lowering&#91;upper&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-EXTRUDE-REFERENCE-LOWERING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py#L53)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_reference_start_and_next_lowering | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-REFERENCE-PLANE-PARALLEL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py#L85)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_reference_plane_must_be_parallel&#91;XZ&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_independent_extrusion_extent_translation.py::test_reference_plane_must_be_parallel&#91;reference1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-detached-join-plan" "Detached join plan" "Backend unit" "ok" "2 passed" >}}

Plan the symmetric three-region join with default and explicit selection.

**Acceptance criteria**

- One receiver-bound extrusion, no tool body, exact symbolic extent and selection.

Verification ID: `VER-EXTRUDE-DETACHED-JOIN-PLAN`

Verifies: [`SPEC-EXTRUDE-DETACHED-JOIN`](#spec-extrude-detached-join), [`BKS-SC-EXTRUDE-DETACHED-JOIN`](#bks-sc-extrude-detached-join)

Owner: unit.backend

Test: **[TEST-EXTRUDE-DETACHED-JOIN-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py#L141)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_multi_profile_join_targets_receiver&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_detached_multi_profile_cut.py::test_detached_multi_profile_join_targets_receiver&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-detached-join-geometry" "Detached join geometry" "integration.backend" "ok" "1 passed" >}}

Join three half-embedded circles, save, reopen, edit diameter and length and restore.

**Acceptance criteria**

- One closed body, independent bounds, volume and three cylindrical surfaces with correct positions and areas; one symmetric extrusion join.

Verification ID: `VER-EXTRUDE-DETACHED-JOIN-GEOMETRY`

Verifies: [`SPEC-EXTRUDE-DETACHED-JOIN`](#spec-extrude-detached-join), [`BKS-SC-EXTRUDE-DETACHED-JOIN`](#bks-sc-extrude-detached-join)

Owner: integration.backend

Test: **[TEST-EXTRUDE-DETACHED-JOIN-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_detached_multi_profile_join.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_detached_multi_profile_join.py::test_symmetric_rib_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-patterned-plan" "Patterned plan" "Backend unit" "ok" "16 passed" >}}

Plan joins and cuts of linear, rectangular, circular and mirrored sketches.

**Acceptance criteria**

- One extrusion binds the receiver and preserves default or explicit profile selection.

Verification ID: `VER-EXTRUDE-PATTERNED-PLAN`

Verifies: [`SPEC-EXTRUDE-PATTERNED-BOOLEAN`](#spec-extrude-patterned-boolean), [`BKS-SC-EXTRUDE-PATTERNED-BOOLEAN`](#bks-sc-extrude-patterned-boolean)

Owner: unit.backend

Test: **[TEST-EXTRUDE-PATTERNED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-circular-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-circular-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-linear-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-linear-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-mirror-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-mirror-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-rectangular-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;False-rectangular-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-circular-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-circular-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-linear-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-linear-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-mirror-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-mirror-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-rectangular-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_patterned_sketch_boolean.py::test_patterned_sketch_applies_to_receiver&#91;True-rectangular-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-patterned-geometry" "Patterned geometry" "Forge native" "ok" "2 passed" >}}

Apply one symmetric patterned row, save, reopen, edit diameter, length and pitch, and restore.

**Acceptance criteria**

- One closed body, independent volume and bounds, three correctly positioned cylindrical faces; one applied extrusion with all profiles.

Verification ID: `VER-EXTRUDE-PATTERNED-GEOMETRY`

Verifies: [`SPEC-EXTRUDE-PATTERNED-BOOLEAN`](#spec-extrude-patterned-boolean), [`BKS-SC-EXTRUDE-PATTERNED-BOOLEAN`](#bks-sc-extrude-patterned-boolean)

Owner: integration.forge

Test: **[TEST-EXTRUDE-PATTERNED-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_public_patterned_sketch_boolean.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_patterned_sketch_boolean.py::test_patterned_symmetric_extrusion&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_patterned_sketch_boolean.py::test_patterned_symmetric_extrusion&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-positioned-repeat-plan" "Positioned repeat plan" "Backend unit" "ok" "4 passed" >}}

Plan finite single-profile joins and cuts, followed by a feature mirror, using a positioned sketch or scalar start offset.

**Acceptance criteria**

- One receiver-bound extrusion, no separate tool, original offset and length expressions, exact mirror source.

Verification ID: `VER-EXTRUDE-POSITIONED-REPEAT-PLAN`

Verifies: [`SPEC-EXTRUDE-POSITIONED-REPEAT`](#spec-extrude-positioned-repeat), [`BKS-SC-EXTRUDE-POSITIONED-REPEAT`](#bks-sc-extrude-positioned-repeat)

Owner: unit.backend

Test: **[TEST-EXTRUDE-POSITIONED-REPEAT-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_positioned_extrusion_repeat.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;False-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;False-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;True-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;True-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-positioned-repeat-geometry" "Positioned repeat geometry" "Forge native" "ok" "4 passed" >}}

Mirror an applied half-embedded circle extrusion in both positioned-sketch and start-offset forms; edit the saved offset, length and diameter.

**Acceptance criteria**

- One closed body, independent volume and bounds, two correctly positioned cylindrical walls, and one applied extrusion plus feature mirror; no separate cutter or start plane.

Verification ID: `VER-EXTRUDE-POSITIONED-REPEAT-GEOMETRY`

Verifies: [`SPEC-EXTRUDE-POSITIONED-REPEAT`](#spec-extrude-positioned-repeat), [`BKS-SC-EXTRUDE-POSITIONED-REPEAT`](#bks-sc-extrude-positioned-repeat)

Owner: integration.forge

Test: **[TEST-EXTRUDE-POSITIONED-REPEAT-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_public_positioned_extrusion_repeat.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;False-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_public_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;False-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_public_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;True-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_public_positioned_extrusion_repeat.py::test_positioned_applied_extrusion_mirror&#91;True-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-taper-regions" "Taper regions" "Forge native" "ok" "6 passed" >}}

Execute equivalent rectangular profiles, a rounded rectangle, a selected annulus, the octagonal housing join and an applied tapered cut. Reopen and edit independent angle, extent and sketch dimensions.

**Acceptance criteria**

- The ordinary extrusion commands preserve the selected region, signed angle and receiver; no alternate geometric construction.
- Independent volume, closed body and far-end section area agree before and after the edits.

Verification ID: `VER-EXTRUDE-TAPER-REGIONS`

Verifies: [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper), [`BKS-SC-EXTRUDE-TAPER`](#bks-sc-extrude-taper)

Owner: integration.forge

Test: **[TEST-EXTRUDE-TAPER-REGIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_tapered_extrude_native.py#L263)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_sketch_regions&#91;annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_sketch_regions&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_sketch_regions&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_sketch_regions&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_sketch_regions&#91;polygon&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_tapered_extrude_native.py::test_tapered_sketch_regions&#91;rounded&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent) | Extent | — |
| [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source) | Source | — |
| [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples) | Examples | — |
| [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut) | Detached cut | — |
| [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper) | Taper | — |
| [`SPEC-EXTRUDE-OWNER-LABEL`](#spec-extrude-owner-label) | Owner label | — |
| [`SPEC-TAPERED-BOX`](#spec-tapered-box) | Box | — |
| [`SPEC-LOFT-COMPOSITE-DATUM`](#spec-loft-composite-datum) | Composite datum | — |
| [`SPEC-EXTRUDE-TEXT`](#spec-extrude-text) | Text | — |
| [`SPEC-EXTRUDE-INDEPENDENT-EXTENTS`](#spec-extrude-independent-extents) | Independent extents | — |
| [`SPEC-EXTRUDE-DETACHED-JOIN`](#spec-extrude-detached-join) | Detached join | — |
| [`SPEC-EXTRUDE-PATTERNED-BOOLEAN`](#spec-extrude-patterned-boolean) | Patterned boolean | — |
| [`SPEC-EXTRUDE-POSITIONED-REPEAT`](#spec-extrude-positioned-repeat) | Positioned repeat | — |
| [`BKS-SC-EXTRUDE-FINITE`](#bks-sc-extrude-finite) | Finite | [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent), [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source), [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples) |
| [`BKS-SC-EXTRUDE-DETACHED-CUT`](#bks-sc-extrude-detached-cut) | Detached cut | [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut) |
| [`BKS-SC-EXTRUDE-TAPER`](#bks-sc-extrude-taper) | Taper | [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper) |
| [`BKS-SC-EXTRUDE-OWNER-LABEL`](#bks-sc-extrude-owner-label) | Owner label | [`SPEC-EXTRUDE-OWNER-LABEL`](#spec-extrude-owner-label) |
| [`BKS-SC-TAPERED-BOX`](#bks-sc-tapered-box) | Box | [`SPEC-TAPERED-BOX`](#spec-tapered-box), [`SPEC-EXTRUDE-TAPER`](#spec-extrude-taper) |
| [`BKS-SC-LOFT-COMPOSITE-DATUM`](#bks-sc-loft-composite-datum) | Composite datum | [`SPEC-LOFT-COMPOSITE-DATUM`](#spec-loft-composite-datum) |
| [`BKS-SC-EXTRUDE-TEXT`](#bks-sc-extrude-text) | Text | [`SPEC-EXTRUDE-TEXT`](#spec-extrude-text) |
| [`BKS-SC-EXTRUDE-INDEPENDENT-EXTENTS`](#bks-sc-extrude-independent-extents) | Independent extents | [`SPEC-EXTRUDE-INDEPENDENT-EXTENTS`](#spec-extrude-independent-extents) |
| [`BKS-SC-EXTRUDE-DETACHED-JOIN`](#bks-sc-extrude-detached-join) | Detached join | [`SPEC-EXTRUDE-DETACHED-JOIN`](#spec-extrude-detached-join) |
| [`BKS-SC-EXTRUDE-PATTERNED-BOOLEAN`](#bks-sc-extrude-patterned-boolean) | Patterned boolean | [`SPEC-EXTRUDE-PATTERNED-BOOLEAN`](#spec-extrude-patterned-boolean) |
| [`BKS-SC-EXTRUDE-POSITIONED-REPEAT`](#bks-sc-extrude-positioned-repeat) | Positioned repeat | [`SPEC-EXTRUDE-POSITIONED-REPEAT`](#spec-extrude-positioned-repeat) |

{{< /forge-details >}}

