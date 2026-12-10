---
title: "Features"
---


## Reference {#modeling-api}

Snapshot: **step0137**

Qualified source: `6472617111f28d1b7ea42b2caa8f0d01824bbabe`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Features — Standalone calls

#### feature {#features-feature}

**Function** — Explicitly name one supported authored history operation.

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
| suppressed | bool | — | False | Initial native suppression state for cuts.  |

**Returns:** Feature. Named history context.

**Behavior and limitations**

A Feature is an optional semantic history label, not a body or a requirement for patterns. Prefer direct applied Hole/cutter references for patterns. This context retains explicit naming for configuration columns. A cut may start suppressed via suppressed=True; native history remains available to restore it. Completed component definitions expose exact named features with feature(name). A named Box can be an explicit configuration column when it is the sole direct body of a component. Initial suppression remains cut-only. Exactly one supported operation is permitted.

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

{{< forge-example-link "dev" "examples/shape_pattern_feature/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.feature/1.json)

#### Loft {#features-loft}

**Function** — Connect two completed closed sketch sections with one native solid loft.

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

**Returns:** Shape. The authored loft shape.

**Behavior and limitations**

Pass two distinct completed sketches from the same owner, on parallel principal planes at distinct signed normal offsets. Each must define a single closed region. Authored section order and symbolic offsets remain editable. An unnamed untransformed tool can join or cut an exact receiver using + or -. No rails, open sections or sampled extrusions.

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

{{< forge-example-link "dev" "examples/loft_frustum/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.loft/1.json)

### Features — Methods and operators

#### Shape.chamfer {#features-chamfer}

**Method** — Bevel selected edges with native equal or unequal setbacks.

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
| flip | bool | — | False | Request reversed setback order; not yet qualified on SolidCraft 0.50.0.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include native tangent continuations of selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape. One beveled body.

**Behavior and limitations**

Uses the same semantic owner-local selection as fillet. distance2 specifies a second adjacent-face setback. The neutral flip intent is retained but SolidCraft 0.50.0 rejects flip=True pending native orientation qualification (#184). Exact edges by default; opt in to native tangent propagation with tangent_chain=True.

**Complete examples**

**Vertical edges**

```python
from cbpf import Box, Edges

distance_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, edges=Edges.VERTICAL)
```

{{< forge-example-link "dev" "examples/chamfer_vertical/model.py" >}}

**Asymmetric chamfer**

```python
from cbpf import FRONT, LEFT, Box

distance_mm = 2
distance2_mm = 4
plate = Box(80, 50, 15, name="Plate")
model = plate.chamfer(distance_mm, distance2=distance2_mm, edges=FRONT + LEFT)
```

{{< forge-example-link "dev" "examples/chamfer_asymmetric/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.chamfer/2.json)

#### Shape2D.extrude {#features-extrude}

**Method** — Extrude an authored planar source into a solid.

**Usage**

Extrude the source into a solid.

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
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

**Behavior and limitations**

Create a solid Shape from the original planar intent. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. No public coordinate-based region pick. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.

**Complete examples**

**extrude_positive**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

{{< forge-example-link "dev" "examples/extrude_positive/model.py" >}}

**extrude_negative**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

{{< forge-example-link "dev" "examples/extrude_negative/model.py" >}}

**extrude_symmetric**

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

{{< forge-example-link "dev" "examples/extrude_symmetric/model.py" >}}

**extrude_interval**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

{{< forge-example-link "dev" "examples/extrude_interval/model.py" >}}

**extrude_cut**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

{{< forge-example-link "dev" "examples/extrude_cut/model.py" >}}

**extrude_union**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

{{< forge-example-link "dev" "examples/extrude_union/model.py" >}}

**extrude_intersection**

```python
from cbpf import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

{{< forge-example-link "dev" "examples/extrude_intersection/model.py" >}}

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

{{< forge-example-link "dev" "examples/parameter_path_radius/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude/8.json)

#### Sketch.extrude {#features-extrude-sketch}

**Method** — Extrude an authored planar source into a solid.

**Usage**

Extrude the source into a solid.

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

**Syntax**

```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Native through cut in exact source subtraction; no distance or dir.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Exact local XY points or a fixed owner-local grid subset.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. An extrusion Shape or deferred through-all tool.

**Behavior and limitations**

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact support body; no independent infinite solid. Explicit Face support remains unchanged. The bounded cardinal datum path preserves its authored frame, with native face history when equivalent or an associative explicit datum plane when qualified. See the Step0073 design log. Finite joins and cuts on a supported extrusion's historical datum use its original associative frame and the current exact material receiver. Exact simple-profile side datums, literal rotation and bounded union supports follow the Sketch contract. This is distinct from through-all. General cut/intersection extrema and arbitrary contour-side support are not inferred from initial native geometry. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. Explicit profiles select the closed material region containing each local XY point; a point is not a radius or a selection area. Nested boundaries divide the sketch into distinct regions. In a centered 60 x 40 rectangle with a centered diameter-8 circle, (-20, 0) selects the outer region (plate with hole), (0, 0) selects the disk, and both points select the entire rectangle. Pattern handles select fixed initial grid identities; unlike suppress, they do not change the sketch. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Keep a through-all cut extrusion in a variable, subtract it from its receiver, then pass that exact variable to the body pattern to repeat the native cut. A finite cut can apply multiple independent closed regions from one detached explicit standard-plane sketch directly to the receiver, when the tool is unnamed, unshifted, not copied and has no sketch patterns. Standalone multi-body extrusion, named/copied tools, and split receiver results are not implied by this contract. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

{{< forge-example-link "dev" "examples/face_through/model.py" >}}

**extrude_tube**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

{{< forge-example-link "dev" "examples/extrude_tube/model.py" >}}

**extrude_xz**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
```

{{< forge-example-link "dev" "examples/extrude_xz/model.py" >}}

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

**Plate with a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

{{< forge-example-link "dev" "examples/profile_points_outside/model.py" >}}

**Only the circular disk**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

{{< forge-example-link "dev" "examples/profile_points_inside/model.py" >}}

**Entire rectangle without a hole**

```python
from cbpf import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

{{< forge-example-link "dev" "examples/profile_points_both/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.extrude-sketch/7.json)

#### Shape.fillet {#features-fillet}

**Method** — Round selected edges with a native exact constant radius.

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
| tangent_chain | bool | — | False | Include native tangent continuations of selected edges.  |
| name | str &#124; None | — | None | Optional operation name for generated edge selection.  |

**Returns:** Shape. One rounded body.

**Behavior and limitations**

Select owner-relative vertical, horizontal, parallel or all edges, a cardinal pair, face boundaries or explicit XYZ picks. Curved horizontal membership requires exact native planar evidence. Exact edges by default; opt in to native tangent propagation with tangent_chain=True.

**Complete examples**

**Vertical edges**

```python
from cbpf import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

{{< forge-example-link "dev" "examples/fillet_vertical/model.py" >}}

**Top face edges**

```python
from cbpf import Box, Edges, Faces

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.from_faces(Faces.TOP))
```

{{< forge-example-link "dev" "examples/fillet_top/model.py" >}}

**Hole rim**

```python
from cbpf import Box, Cylinder

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
plate = plate - Cylinder(d=12, h=30)
model = plate.fillet(radius_mm, edges=[(6, 0, 7.5)])
```

{{< forge-example-link "dev" "examples/fillet_hole/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.fillet/3.json)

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

**Returns:** Shape. The authored revolution shape.

**Behavior and limitations**

Create a solid by revolving one completed standalone closed sketch profile.

**Axis placement.** On a reusable plane positioned with Plane.move or Plane.rotate, or a Sketch with explicit origin or rotation, Axis.X, Axis.Y and Axis.Z denote owner-local Cartesian directions through the authored sketch origin. The translation may contain parameters. The selected axis must lie in the sketch plane; rotation must be fixed. On a legacy standard-plane sketch with offset, use an explicit AxisLine with the matching normal coordinate.

Use AxisLine for an intentionally different coplanar axis. The axis position must remain provably coplanar when parameters change.

**Sweep and application.** The angle must be positive and at most 360 degrees. Use sym to split the total sweep equally to both sides of the sketch. Apply an unnamed, untransformed tool with + or - for one direct SolidCraft join or cut. The existing pattern source can select that applied feature.

**Complete examples**

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

{{< forge-example-link "dev" "examples/revolve_cylinder/model.py" >}}

**Positioned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
with Sketch("Radial", plane=plane) as profile:
    Rectangle2D(4, 10).move(x=2, y=5)

model = profile.revolve(axis=Axis.X, name="Turned")
```

{{< forge-example-link "dev" "examples/positioned_revolve/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.revolve/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.revolve/2.json)

#### Shape.circular_pattern {#features-shape-circular-pattern}

**Method** — Create a native circular body or feature pattern.

**Usage**

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

**Syntax**

```python
shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | Scalar | — | Required | Original-inclusive count.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Behavior and limitations**

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole or cut tool as the first argument to repeat that native operation. A named feature context is not required. Qualified SolidCraft feature repetition uses the documented Hole/Boolean histories. Other modifier histories, copied bodies, multiple-source patterns and per-instance suppression are not qualified. An exact applied fillet or chamfer result can be selected in model intent. SolidCraft repetition of these modifiers remains unsupported in this step. Other source/receiver combinations require separate CAD qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.

**Complete examples**

**circular pattern**

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

{{< forge-example-link "dev" "examples/shape_pattern_circular/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shape-circular-pattern/1.json)

#### Shape.linear_pattern {#features-shape-linear-pattern}

**Method** — Create a native linear body or feature pattern.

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

**Syntax**

```python
shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | Scalar | — | Required | Original-inclusive count.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Owner-local direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Behavior and limitations**

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original; one retains the editable native pattern with no additional copies. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole or cut tool as the first argument to repeat that native operation. A named feature context is not required. Qualified SolidCraft feature repetition uses the documented Hole/Boolean histories. Other modifier histories, copied bodies, multiple-source patterns and per-instance suppression are not qualified. An exact applied fillet or chamfer result can be selected in model intent. SolidCraft repetition of these modifiers remains unsupported in this step. Other source/receiver combinations require separate CAD qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.

**Complete examples**

**linear pattern**

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

{{< forge-example-link "dev" "examples/shape_pattern_linear/model.py" >}}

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

{{< forge-example-link "dev" "examples/shape_pattern_feature/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shape-linear-pattern/2.json)

#### Shape.path_pattern {#features-shape-path-pattern}

**Method** — Create native copies along an authored contour sketch.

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

**Syntax**

```python
shape.path_pattern(source=None, *, path, count, spacing, feature=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Native pattern result.

**Behavior and limitations**

Path must be a completed principal-plane Sketch with one unrounded closed Polygon2D or Path2D contour. Native curves are bound in authored order. Copies keep identical orientation. Count includes the original. Omit source for whole-body copies; pass an exact applied cut in the current Hole/Boolean history to repeat that operation. Arbitrary modifier and multiple-source histories are deferred. Open paths and other orientation modes are deferred. An exact applied fillet or chamfer result can be selected in model intent. SolidCraft repetition of these modifiers remains unsupported in this step. Other source/receiver combinations require separate CAD qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.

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

{{< forge-example-link "dev" "examples/shape_pattern_path/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shape-path-pattern/1.json)

#### Shape.rectangular_pattern {#features-shape-rectangular-pattern}

**Method** — Create a native rectangular body or feature pattern.

**Usage**

Repeat an applied native hole directly, without a feature context.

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

Repeat a joined annular sketch extrusion as a native feature.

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

**Syntax**

```python
shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Counts along plane letters.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared or paired pitches.  |
| plane | [Plane](../geometry/#geometry-plane) | — | Plane.XY | Owner-local grid plane.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default), center or end position of the original.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Pattern result.

**Behavior and limitations**

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original; one retains the editable native pattern with no additional copies. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole, cut tool or supported additive tool as the first argument to repeat that native operation. A named feature context is not required. Immediate direct cylinder joins and exact face-attached sketch extrusion joins are qualified; no temporary tool bodies are created. A selected unnamed union of Cylinder and Cone cutters with relative moves is lowered as ordered direct cuts and patterned together, preserving symbolic placement, dimensions, count and pitch. Other composed tools are not qualified. A direct multi-profile cut on an original flat sheet can be repeated before native folding; use one sketch for disjoint physical openings. For SolidCraft repetition, legacy cut sources use the existing Hole/Boolean history. New additive sources must be the immediate applied join. Arbitrary intervening modifier, copied-body or independently selected multiple-source histories and per-instance suppression are not qualified. An exact applied fillet or chamfer result can be selected in model intent. SolidCraft repetition of these modifiers remains unsupported in this step. Other source/receiver combinations require separate CAD qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.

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

{{< forge-example-link "dev" "examples/shape_pattern_rectangular/model.py" >}}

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

{{< forge-example-link "dev" "examples/consumer_plate/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shape-rectangular-pattern/2.json)

#### Shape.shell {#features-shell}

**Method** — Create an inward shell with exact selected open faces.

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

**Returns:** Shape. One inward shelled body.

**Behavior and limitations**

Remove one or more distinct cardinal faces and retain a constant native inward wall thickness. Openings must resolve to unique actual planar faces.

**Complete examples**

**Open tray**

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

{{< forge-example-link "dev" "examples/shell_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a09761d4cd2c7327afd866844aea206d13e7fe20/current/step0137/api-examples/features.shell/1.json)


## Material-specific features

- {{< forge-anchor "features-contour-flange" "" >}} [contour_flange](../sheet-metal/#features-contour-flange)
- {{< forge-anchor "features-flange" "" >}} [flange](../sheet-metal/#features-flange)
- {{< forge-anchor "features-fold" "" >}} [fold](../sheet-metal/#features-fold)
- {{< forge-anchor "features-hem" "" >}} [hem](../sheet-metal/#features-hem)
- {{< forge-anchor "features-path-flange" "" >}} [path_flange](../sheet-metal/#features-path-flange)
- {{< forge-anchor "features-perforate" "" >}} [perforate](../sheet-metal/#features-perforate)
- {{< forge-anchor "features-sheet-metal" "" >}} [sheet_metal](../sheet-metal/#features-sheet-metal)
- {{< forge-anchor "features-boss" "" >}} [Boss](../plastic/#features-boss)
- {{< forge-anchor "features-lip" "" >}} [Lip](../plastic/#features-lip)
- {{< forge-anchor "features-plastic-at" "" >}} [at](../plastic/#features-plastic-at)
- {{< forge-anchor "features-plastic-on" "" >}} [on](../plastic/#features-plastic-on)
- {{< forge-anchor "features-rest" "" >}} [Rest](../plastic/#features-rest)
- {{< forge-anchor "features-snap-fit" "" >}} [SnapFit](../plastic/#features-snap-fit)
