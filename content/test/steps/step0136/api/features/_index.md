---
title: "Features"
---


# Modeling API

Snapshot: **step0136**

Qualified source: `d2e2fbbe5153691ea8a9d0415c1d42a7ca918d69`

Qualification: **Candidate — passed; not an accepted release**

## Features

### Boss {#features-boss}

Create a cylindrical support with a positive outside diameter and height in millimeters. Supply hole_d to form a blind screw bore. Its diameter must be positive and smaller than d. The optional direction specifies the boss axis as a nonzero XYZ vector.

**Placement.** The result is a feature definition, not an independent solid. Place it with at(x, y, z) on the receiving surface and apply it to that body with +. For a boss on the inner bottom face of a shell, use on() with the actual face reference. The placement coordinates must be fixed numbers; dimensions may depend on parameters.


```python
Boss(*, d, h, hole_d=None, direction=None)
```

**Usage**

Create a cylindrical screw boss on an existing body.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Positive outside boss diameter in mm.  |
| h | Scalar | — | Required | Positive boss height in mm.  |
| hole_d | Scalar &#124; None | — | None | Optional positive blind-bore diameter in mm; smaller than d.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a cylindrical screw boss on an existing body.**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.boss/1.json)

### chamfer {#features-chamfer}

Remove material along selected edges to create a bevel. Distance is a positive setback measured in millimeters on the adjacent faces. Supply distance2 for a second, unequal setback. The flip argument requests the opposite ordering of the two setbacks, but flip=True is not supported by the qualified SolidCraft implementation.

**Edge selection.** Use Edges to select groups of edges by direction, face boundary or original profile names. Two cardinal directions can identify a shared edge. A list of XYZ points in the owning component's coordinates selects fixed locations. Curved edges qualify as horizontal only when their actual geometry confirms that they lie in a horizontal plane.

By default, only the selected edges are modified. Set tangent_chain=True to include their tangent continuations. The optional name labels the operation for later edge selection; it does not rename the body.


```python
shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | — | Required | Positive setback in mm.  |
| distance2 | Scalar &#124; None | — | None | Optional second positive setback in mm.  |
| flip | bool | — | False | Request reversed setback order; unsupported in the qualified SolidCraft implementation.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include tangent continuations of the selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape. One beveled body.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.chamfer/2.json)

### contour_flange {#features-contour-flange}

Complete an open sketch chain and leave the Sketch context before applying this operation. The chain defines the contour of the sheet, and distance is the positive sweep length in millimeters.

**Sheet rule.** Specify positive material thickness and inside bend radius, together with a K-factor strictly between zero and one. The K-factor defines the neutral-axis distance from the inside surface as a fraction of sheet thickness. Supply a rule name.

**Orientation.** Flip places the material on the other side of the chain; reverse changes the sweep direction.

The completed chain is used to create one standalone sheet body with its sheet rule. It is not converted into an ordinary solid extrusion.


```python
contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)
```

**Usage**

Create an open contour flange.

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | mm | Required | Positive sweep distance.  |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |
| flip | bool | — | False | Put sheet material on the other side of the chain.  |
| reverse | bool | — | False | Reverse the sweep direction.  |

**Returns:** Shape. The formed sheet body.

**Complete examples**

**Contour flange**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.contour-flange/1.json)

### extrude {#features-extrude}

Create a solid directly from an independent planar profile.

**Distance and direction.** Measure the extrusion along the positive normal of the XY plane. The distance is in millimeters and must be finite and nonzero. A positive value extends along +Z; a negative value extends along -Z. If you specify dir, the distance must be positive.

For example, extrude(10) extends from Z=0 to Z=10, extrude(-10) from Z=-10 to Z=0, and extrude(10, dir=Direction.BOTH) from Z=-5 to Z=5. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) extends from Z=-2 to Z=8. Do not combine a tuple with dir. The scalar distance may contain parameter expressions; tuple bounds must be fixed numbers.

**Plane and profile selection.** Independent profiles use Plane.XY. Use Sketch.extrude for a sketch on another plane or when selecting particular closed regions by points inside them.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

**Taper.** A nonzero or symbolic taper_deg is supported for one finite, one-sided rectangle or circle. Positive angles expand the extrusion; negative angles contract it. Zero produces a straight extrusion. Taper currently excludes through-all, symmetric or interval extents, explicit region selection and patterned taper. A parameter-driven signed distance must initially be positive when taper is used.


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
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude/8.json)

### extrude {#features-extrude-sketch}

Extrude a completed sketch along its plane normal. Use the resulting solid on its own, add it to another body with +, or subtract it with -. A through-all extrusion is a cutting tool, not a standalone solid.

**Distance and direction.** Measure the extrusion along the positive normal of the sketch plane. The distance is in millimeters and must be finite and nonzero. A positive value follows the normal; a negative value reverses it. If you specify dir, the distance must be positive.

Measured along the sketch normal, extrude(10) spans 0 to 10 mm, extrude(-10) spans -10 to 0 mm, and extrude(10, dir=Direction.BOTH) spans -5 to 5 mm. Direction.BOTH uses the total thickness, not the thickness on each side.

**Extent bounds.** Instead of a single distance, use a tuple (lower, upper) with lower &lt;= 0 &lt;= upper and lower &lt; upper. For example, extrude((-2, 8)) spans -2 to 8 mm along the normal. Do not combine a tuple with dir. The scalar distance may contain parameter expressions; tuple bounds must be fixed numbers.

**Profile selection.** Use local XY points to select the closed material regions to extrude. Each point identifies a region, not a radius or selection area. Nested boundaries form distinct regions.

For a centered 60 x 40 mm rectangle containing a centered circle of diameter 8 mm, select (-20, 0) for the plate with a hole, (0, 0) for the circular disk, or both points for the entire rectangle.

To extrude only selected members of a sketch pattern, pass a selection from that pattern. The selection refers to positions in the original grid. It does not suppress or remove curves from the sketch.

**Through-all cuts.** Define the sketch on an actual Face or a supported cardinal body reference such as plate.top, not the origin or center reference. Set through_all=True and subtract the resulting tool from that same support body. This creates a through cut, not an independent infinite solid. To repeat the cut with a body pattern, retain the extrusion in a variable and pass that exact variable as the pattern source after subtraction. Omit distance, dir and name when using through_all=True.

**Sketch plane and attached geometry.** An explicit Sketch retains its defined plane. A sketch defined on a Face remains attached to that face. A sketch on a supported top, bottom, front, back, left or right datum retains the coordinate system of that datum. SolidCraft uses the corresponding face or a construction plane linked to the source geometry, where supported.

A finite extrusion used to add or remove material from a body can refer to a supported datum of an earlier extrusion. Its position and orientation follow that datum, while the Boolean operation acts on the current body. This is separate from through-all cutting.

See the Sketch definition for supported side datums on simple profiles, fixed rotations and datums on joined bodies. Forge does not derive arbitrary contour-side datums or general extreme points of a cut or intersection from the initial SolidCraft geometry.

**Supported regions.** SolidCraft extrusion is verified for simple closed sketch regions and strictly nested pairs of rectangles or circles. General planar regions have not yet been verified.

A finite cut may use several separate closed regions in a sketch on a standard plane that is not attached to another body. The cutting tool must be unnamed, must not be moved or copied, and the sketch must not contain patterns. This does not establish support for standalone extrusion into multiple bodies, named or copied tools with multiple regions, or cuts that split the target body.

**Taper.** A nonzero or symbolic taper_deg is supported for one finite, one-sided rectangle or circle. Positive angles expand the extrusion; negative angles contract it. Zero produces a straight extrusion. Taper currently excludes through-all, symmetric or interval extents, explicit region selection and patterned taper. A parameter-driven signed distance must initially be positive when taper is used.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)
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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Cut through the entire support body. Use only in subtraction; omit distance, dir and name.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional name of the resulting body.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Points in the sketch XY plane identifying closed regions, or a selection from a pattern in the same sketch.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A solid Shape or a cutting tool to subtract from the support body.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.extrude-sketch/7.json)

### feature {#features-feature}

Use feature as a context manager to assign a name to exactly one supported operation, such as a Box, cut or revolve join. It returns a Feature reference, not a separate body. Contexts cannot be nested or reused.

**Configurations.** Use the completed Feature as a configuration column. A named Box may be used when it is the component's sole direct body. A completed component also exposes its named features through feature(name).

**Initial state.** Set suppressed=True for a cut that should initially be inactive. Its operation remains in the model so it can be restored. Initial suppression is available only for cuts.

For feature patterns, prefer passing the original applied hole or cutter directly rather than introducing a name solely for repetition.


```python
feature(name, *, suppressed=False)
```

**Usage**

Give one applied cut a stable authored history label.

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |
| suppressed | bool | — | False | Initial suppression state for cuts.  |

**Returns:** Feature. A reference to the named modeling operation.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.feature/1.json)

### fillet {#features-fillet}

Replace sharp edges with rounded surfaces of the specified positive radius in millimeters.

**Edge selection.** Use Edges to select groups of edges by direction, face boundary or original profile names. Two cardinal directions can identify a shared edge. A list of XYZ points in the owning component's coordinates selects fixed locations. Curved edges qualify as horizontal only when their actual geometry confirms that they lie in a horizontal plane.

By default, only the selected edges are modified. Set tangent_chain=True to include their tangent continuations. The optional name labels the operation for later edge selection; it does not rename the body.


```python
shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| radius | Scalar | — | Required | Positive radius in mm.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic edge selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include tangent continuations of the selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape. One rounded body.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.fillet/3.json)

### flange {#features-flange}

Select straight boundaries on the current sheet, then specify the positive flange height in millimeters and the bend angle. The supported SolidCraft bend angle is greater than zero and less than 180 degrees. Flip reverses the bend direction.

**Edge selection.** Use a fixed XYZ point, a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or Edges.from_anchor to combine pairs. Each selection must identify exactly one straight boundary. Edges.from_profile can select a surviving named straight segment of the original sketch, with sides="top" or sides="bottom" relative to the sketch normal. Do not select both surfaces of the same rim in one operation.

**Height and position.** Choose outer, inner or tangent for the height reference. Position controls the placement relative to the original boundary; the accepted values are inside, outside, middle, material_outside and tangent. Omitted options retain the SolidCraft defaults. Ambiguous or unsupported edge selections are rejected.


```python
shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)
```

**Usage**

Add an edge flange with fixed XYZ picks.

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

Select the same edge by its adjacent cardinal faces.

```python
from cbpf import Anchor, Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Anchor.TOP + Anchor.RIGHT, height=height_mm)
```

Select the original named right rim on the top skin.

```python
from cbpf import Edges, Polygon2D, Sketch

with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Edges.from_profile("right", sides="top"), height=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](../geometry/#geometry-anchor) &#124; [Edges](../geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| height | Scalar | mm | Required | Positive flange height.  |
| angle | Scalar | deg | 90 | Bend angle.  |
| height_from | str &#124; None | — | None | Outer, inner or tangent.  |
| position | str &#124; None | — | None | Inside, outside, middle, material_outside or tangent.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its added edge flanges.

**Complete examples**

**Edge flange**

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.flange/1.json)

### fold {#features-fold}

Supply a completed standalone Sketch.line or two distinct fixed XY or XYZ points to define the fold line. The sheet retains its original sheet rule and operation history. Angle is a signed, nonzero bend angle in degrees with magnitude less than 180; it may depend on parameters.

**Fixed side.** Supply a fixed XY or XYZ point on the side that should remain in place. Position selects the bend-zone reference: centerline, start, end or mould. Flip reverses the bend direction.

**Supported history.** Each sheet retains its own sequence of cuts and forming operations, including supported direct flat cuts with independent linear sketch patterns or a rectangular feature pattern. General Boolean combinations of sheet bodies are not supported.


```python
shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)
```

**Usage**

Fold a rectangular sheet.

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| line | OpenSketchChain &#124; tuple&#91;FixedPoint, FixedPoint&#93; &#124; list&#91;FixedPoint&#93; | — | Required | Exact sketch line or two fixed points.  |
| angle | Scalar | deg | 90 | Nonzero signed bend angle below 180 degrees.  |
| fixed | FixedPoint &#124; None | — | None | Fixed-side XY or XYZ point.  |
| position | str | — | centerline | Centerline, start, end or mould.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its added bend.

**Complete examples**

**Sheet-metal fold**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.fold/1.json)

### hem {#features-hem}

Create a hem of positive length in millimeters on the selected straight sheet boundaries. The gap, when supplied, is positive and equals twice the inner bend radius. If omitted, the sheet rule supplies the default. Flip reverses the hem direction.

**Edge selection.** Use fixed XYZ picks, a cardinal pair such as Anchor.TOP + Anchor.RIGHT, or Edges.from_profile with an explicit top or bottom surface of a surviving straight original sketch segment. Each selection must resolve to one supported edge of the current sheet. Missing or ambiguous edges are rejected.


```python
shape.hem(*, edges, length, gap=None, flip=False)
```

**Usage**

Hem a sheet using fixed XYZ edge picks.

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

Select the same hem edge semantically.

```python
from cbpf import Anchor, Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=Anchor.TOP + Anchor.RIGHT, length=length_mm, gap=4)
```

Select the original named right rim on the top skin.

```python
from cbpf import Edges, Polygon2D, Sketch

with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=Edges.from_profile("right", sides="top"), length=8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; &#124; [Anchor](../geometry/#geometry-anchor) &#124; [Edges](../geometry/#geometry-edges) | — | Required | Fixed XYZ picks, exact cardinal pairs, or named straight base segments with explicit top/bottom skin; ordered unions on one receiver.  |
| length | Scalar | mm | Required | Positive hem length.  |
| gap | Scalar &#124; None | mm | None | Optional positive gap.  |
| flip | bool | — | False | Reverse hem direction.  |

**Returns:** Shape. The sheet with its added hems.

**Complete examples**

**Hem**

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.hem/1.json)

### Lip {#features-lip}

Add a band to an actual shell opening rim. Width and height are positive dimensions in millimeters and may depend on parameters.

Place the feature with at(x, y, z) at a fixed point on the receiving rim. Apply it to that body with +. This is a feature of the receiving shell, not a separate solid to position or combine independently.


```python
Lip(*, width, height)
```

**Usage**

Create a lip along the opening rim of a shell.

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | Positive feature width in mm.  |
| height | Scalar | — | Required | Positive feature height in mm.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a lip along the opening rim of a shell.**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.lip/1.json)

### Loft {#features-loft}

Create a solid connecting two closed cross-sections. Pass exactly two distinct completed standalone sketches, in section order, belonging to the same owning context.

The sketches must lie on parallel principal planes with different signed normal offsets. Each must define one closed region. Parameter-dependent section offsets remain editable.

Use an optional name for a standalone body. An unnamed loft without additional transformations can also be added to or subtracted from the receiving body using + or -. Guide rails, open sections and approximations using sampled extrusions are not supported by this operation.


```python
Loft(sections, *, name=None)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sections | list&#91;Sketch&#93; | — | Required | Exactly two ordered completed standalone sketches.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The solid between the sections.

**Complete examples**

**Circular frustum**

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.loft/1.json)

### path_flange {#features-path-flange}

Select a source sheet edge with a fixed XYZ point. Supply a completed open sketch chain belonging to the same owning context. SolidCraft supports one to 64 connected straight segments in this chain; circular arcs are not supported.

The optional radius is a positive inside bend radius in millimeters. If omitted, the sheet rule supplies the bend radius. The path is consumed by the operation, which adds the flange to the existing sheet.


```python
shape.path_flange(*, edge, path, radius=None)
```

**Usage**

Add a path flange to a sheet.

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edge | XYZ | — | Required | Fixed XYZ edge pick.  |
| path | OpenSketchChain | — | Required | Completed owned line-only chain.  |
| radius | Scalar &#124; None | mm | None | Optional positive bend radius.  |

**Returns:** Shape. The sheet with its added path flange.

**Complete examples**

**Path flange**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.path-flange/1.json)

### perforate {#features-perforate}

Define round perforations by their positive diameter and center-to-center pitch in millimeters. The pitch must exceed the diameter. Choose staggered or square spacing and optionally specify a positive edge clearance.

**Manufacturing output.** The operation affects the flat pattern, DXF and reported net material volume. It does not create physical holes in the 3D boundary representation of the sheet. Use supported cutting operations when actual 3D openings are required.


```python
shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')
```

**Usage**

Specify a sheet perforation pattern.

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| diameter | Scalar | mm | Required | Positive perforation diameter.  |
| pitch | Scalar | mm | Required | Positive center spacing.  |
| margin | Scalar &#124; None | mm | None | Optional positive edge clearance.  |
| pattern | str | — | staggered | Staggered or square pattern.  |

**Returns:** Shape. The sheet with its manufacturing perforation pattern.

**Complete examples**

**Perforate**

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.perforate/1.json)

### at {#features-plastic-at}

Specify a fixed XYZ point in millimeters in the owning component's coordinate system. The point must lie on the actual receiving surface. The returned feature is ready to apply with + to the receiving body; it is not an independent solid.

Feature dimensions may depend on parameters even though the position is fixed. For a screw boss that follows the inner bottom of a shell, use on() instead.


```python
plasticfeature.at(x, y, z)
```

**Usage**

Add a boss.

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | — | Required | Fixed X coordinate in the owning component in mm.  |
| y | float | — | Required | Fixed Y coordinate in the owning component in mm.  |
| z | float | — | Required | Fixed Z coordinate in the owning component in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply to its receiving body with +.

**Complete examples**

**Add a boss.**

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.plastic-at/1.json)

### on {#features-plastic-on}

Use the actual Faces.INNER_BOTTOM reference of the receiving shell. The fixed X and Y coordinates in millimeters are measured in the owning component's XY coordinate system, not relative to the center of the face.

SolidCraft determines the height of the inner floor and checks that the point belongs to the selected face. The boss follows the floor when the saved shell wall thickness is edited.

Apply the placed boss with + to the same shell from which the face was obtained. Only Boss with its default or positive Z direction is supported here. Other faces, feature types and parameter-dependent placement coordinates are not supported.


```python
plasticfeature.on(target, *, x=0, y=0)
```

**Usage**

Place a screw boss on an enclosure floor.

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face | — | Required | Actual inner-bottom face of the receiving shell.  |
| x | float | — | 0 | Fixed X coordinate in the owning component in mm.  |
| y | float | — | 0 | Fixed Y coordinate in the owning component in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply to its receiving body with +.

**Complete examples**

**Face-relative boss**

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.plastic-on/1.json)

### Rest {#features-rest}

Create a support pad with positive width and height in millimeters. Supply length for an elongated pad. The optional along and direction arguments are nonzero XYZ vectors specifying orientation along the support and its growth direction.

Place the feature with at(x, y, z) at a fixed point on the receiving surface. Apply it to that body with +. Dimensions may depend on parameters; the placement point must be fixed.


```python
Rest(*, width, height, length=None, along=None, direction=None)
```

**Usage**

Create a round or elongated support pad on an existing body.

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | Positive feature width in mm.  |
| height | Scalar | — | Required | Positive feature height in mm.  |
| length | Scalar &#124; None | — | None | Optional positive length in mm for an elongated pad.  |
| along | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining the longitudinal direction.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a round or elongated support pad on an existing body.**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.rest/1.json)

### revolve {#features-revolve}

Rotate the region of a completed standalone sketch around an axis lying in its plane. The sketch must contain one closed profile. For a shifted sketch plane, specify an AxisLine whose normal coordinate matches the sketch offset, including any parameter relationship.

**Sweep.** Angle is the total positive rotation in degrees, up to 360. With sym=True, half the requested angle is swept in each direction.

An unnamed and untransformed revolve can be applied directly to a body with + to add material or - to remove it. The original applied revolve can subsequently be selected as a feature pattern source within the supported histories.


```python
sketch.revolve(*, axis, angle=360, sym=False, name=None)
```

**Usage**

Turn a cylinder around X.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=Axis.X, name="Turned")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) &#124; [AxisLine](../geometry/#geometry-axisline) | — | Required | Coplanar owner-local axis.  |
| angle | Scalar | deg | 360 | Positive total sweep.  |
| sym | bool | — | False | Sweep equally to both sides.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The revolved solid.

**Complete examples**

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.revolve/1.json)

### circular_pattern {#features-shape-circular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and angle.** Count includes the original and must evaluate to an integer from 2 to 500. Angle is a nonzero signed angular extent with magnitude at most 360 degrees. The axis passes through the origin of the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)
```

**Usage**

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**circular pattern**

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shape-circular-pattern/1.json)

### linear_pattern {#features-shape-linear-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and pitch.** Count includes the original and must evaluate to an integer from 1 to 500. A count of one retains an editable pattern with no additional copies. Spacing is a positive center-to-center pitch in millimeters. Direction is relative to the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat a previously applied cutter directly.

```python
from cbpf import Box, Cylinder

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
plate = plate - cutter
plate = plate.linear_pattern(cutter, count=4, spacing=30)
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Positive center-to-center pitch in mm.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Direction in the owning component.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

**linear pattern**

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

**Legacy explicitly named cut pattern**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shape-linear-pattern/2.json)

### path_pattern {#features-shape-path-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Path.** Supply a completed sketch on a principal plane containing exactly one closed Polygon2D or Path2D contour without corner rounding, explicit origin, rotation or sketch patterns. Its curves are followed in definition order. All copies retain the original orientation.

**Count and pitch.** Count includes the original and must evaluate to an integer from 2 to 500. Spacing is a positive distance in millimeters measured along the path.

**Limitations.** Open paths and other orientation modes are not supported. Repetition of cuts is restricted to the documented hole and Boolean histories; arbitrary modifiers and multiple selected operations have not been verified. Fillet and chamfer can be selected in the Python definition but cannot be repeated in SolidCraft. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.path_pattern(source=None, *, path, count, spacing, feature=None)
```

**Usage**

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. The repeated bodies or features.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shape-path-pattern/1.json)

### rectangular_pattern {#features-shape-rectangular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source. An eligible applied additive tool may also be selected.

**Grid.** Count is a pair of positive integers for the two named axes of plane, with at most 500 total instances including the original. A count of one on an axis introduces no additional copies along that axis. Use one positive pitch in millimeters for both axes or supply a pair of pitches.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can be set independently for the two axes.

**Supported additive features.** The immediate direct join of a cylinder or a sketch extrusion attached to an actual face can be repeated without creating temporary tool bodies. Other intervening operations are not covered by this support.

**Supported cutting features.** In addition to holes and direct cuts, an unnamed union of relatively moved Cylinder and Cone cutters can be applied as ordered cuts and repeated together, retaining parameter-dependent placement, dimensions, counts and pitches. Other compound tools have not been verified. A direct cut of multiple profiles in one sketch can be repeated on the original flat sheet before folding; use separate closed regions in that sketch for disjoint openings.

**Limitations.** SolidCraft repetition is verified for the documented hole and Boolean operation histories. Arbitrary modifier histories, copied bodies, multiple independently selected operations and per-instance suppression have not been verified. Fillet and chamfer results can be selected as pattern sources in the Python definition, but their repetition in SolidCraft is not supported. Boss patterns are not supported by the qualified implementation; no substitute geometry is created.


```python
shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

**Usage**

Repeat an applied hole directly without a feature context.

```python
from cbpf import Box, Hole

plate = Box(100, 60, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Previously applied tool or operation result; omit to repeat the whole body.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Instance counts along the two plane axes.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared pitch or two pitches in mm.  |
| plane | [Plane](../geometry/#geometry-plane) | — | Plane.XY | Grid plane in the owning component.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default), center or end position of the original.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shape-rectangular-pattern/2.json)

### sheet_metal {#features-sheet-metal}

Create sheet material with an explicit sheet rule rather than a solid extrusion. Use a completed, unshifted and unrotated XY sketch containing exactly one closed profile and no sketch patterns.

**Sheet rule.** Thickness and inside bend radius are positive dimensions in millimeters. The K-factor is the ratio of the neutral-axis distance from the inside surface to the material thickness; it must lie strictly between zero and one. These dimensions and the K-factor may depend on parameters. Give the rule an explicit name.

**Body ownership.** A sheet can be a standalone body or one of several independent sheet or solid bodies within a component.

**Subsequent operations.** Standard Hole and CounterboreHole operations and supported direct finite sketch and cylinder cuts retain the sheet body. Full-depth XY cuts on the original flat blank can use independent linear sketch patterns with the original included in each count. Folding and other forming operations are separate methods. A final move or rotation within a component is supported without further forming.


```python
sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')
```

**Usage**

Create a rectangular sheet blank.

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2
with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |

**Returns:** Shape. The flat sheet body with its sheet rule.

**Complete examples**

**Editable sheet blank**

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.sheet-metal/1.json)

### shell {#features-shell}

Create a hollow body by offsetting its walls inward. Thickness is the positive wall thickness in millimeters. The outer dimensions are retained.

Use open to specify one or more distinct planar faces to remove. By default, the top face is removed. Face directions are relative to the owning component. Every selected direction must resolve to one actual planar face; missing or ambiguous selections are rejected.


```python
shape.shell(thickness, *, open=Faces.TOP)
```

**Usage**

Create an open tray.

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | — | Required | Positive wall thickness in mm.  |
| open | [Faces](../geometry/#geometry-faces) &#124; list&#91;[Faces](../geometry/#geometry-faces)&#93; &#124; tuple&#91;[Faces](../geometry/#geometry-faces), ...&#93; | — | Faces.TOP | Distinct cardinal openings.  |

**Returns:** Shape. One inward shelled body.

**Complete examples**

**Open tray**

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.shell/1.json)

### SnapFit {#features-snap-fit}

Define a cantilever arm by its positive length, thickness and width in millimeters. Catch depth and catch length define the hook dimensions and must be positive. Catch length must be shorter than the arm.

The hook is a nonzero XYZ vector specifying its direction. If the optional feature direction is supplied, the two vectors must be perpendicular.

Place the feature with at(x, y, z) at a fixed point on the receiving surface and apply it to that body with +. Dimensions may depend on parameters; the placement coordinates must be fixed.


```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

**Usage**

Create a cantilever snap fit with a directed hook.

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive length in mm.  |
| thickness | Scalar | — | Required | Positive arm thickness in mm.  |
| width | Scalar | — | Required | Positive feature width in mm.  |
| catch_depth | Scalar | — | Required | Positive catch depth in mm.  |
| catch_length | Scalar | — | Required | Positive catch length in mm; shorter than the arm.  |
| hook | XYZ | — | Required | Nonzero XYZ vector defining the hook direction.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Complete examples**

**Create a cantilever snap fit with a directed hook.**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/features.snap-fit/1.json)

