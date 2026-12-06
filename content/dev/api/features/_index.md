---
title: "Features"
---


## Reference {#modeling-api}

Snapshot: **step0113**

Qualified source: `da542ecdb8bf229dcaa35ea695b9ebb6873f2e4e`

Qualification: **passed (stale)**

### Features

#### Boss {#features-boss}

Target-dependent native feature. Apply a placed feature with + to one receiving body. Absolute support position is literal; dimensions may be symbolic. Use on() for a Boss on the explicit shell inner bottom with literal owner XY coordinates.


```python
Boss(*, d, h, hole_d=None, direction=None)
```

**Usage**

Create a native screw boss.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | d.  |
| h | Scalar | — | Required | h.  |
| hole_d | Scalar &#124; None | — | None | hole d.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native screw boss.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.boss/1.json)

#### chamfer {#features-chamfer}

Uses the same semantic owner-local selection as fillet. distance2 specifies a second adjacent-face setback. The neutral flip intent is retained but SolidCraft 0.50.0 rejects flip=True pending native orientation qualification (#184). Exact edges by default; opt in to native tangent propagation with tangent_chain=True.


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
| flip | bool | — | False | Request reversed setback order; not yet qualified on SolidCraft 0.50.0.  |
| edges | [Edges](../geometry/#geometry-edges) &#124; [Anchor](../geometry/#geometry-anchor) &#124; list&#91;tuple&#91;float, float, float&#93;&#93; | — | Edges.VERTICAL | Semantic selection or fixed XYZ picks.  |
| tangent_chain | bool | — | False | Include native tangent continuations of selected edges.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/chamfer_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/chamfer_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/chamfer_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.chamfer/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.chamfer/2.json)

#### contour_flange {#features-contour-flange}

Consume the exact completed open chain after leaving the Sketch context. One standalone sheet root; explicit named rule. No ordinary extrusion fallback.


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

**Returns:** Shape. The authored Shape result.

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

{{< forge-example-link "dev" "examples/sheet_contour/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.contour-flange/1.json)

#### extrude {#features-extrude}

Create a solid Shape from the original planar intent. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. No public coordinate-based region pick. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.


```python
profile.extrude(distance, *, dir=None, name=None, taper_deg=0)
```

**Usage**

Extrude the source into a solid.

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude/8.json)

#### extrude {#features-extrude-sketch}

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact support body; no independent infinite solid. Explicit Face support remains unchanged. The bounded cardinal datum path preserves its authored frame, with native face history when equivalent or an associative explicit datum plane when qualified. See the Step0073 design log. Finite joins and cuts on a supported extrusion's historical datum use its original associative frame and the current exact material receiver. Exact simple-profile side datums, literal rotation and bounded union supports follow the Sketch contract. This is distinct from through-all. General cut/intersection extrema and arbitrary contour-side support are not inferred from initial native geometry. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. Explicit profiles select the closed material region containing each local XY point; a point is not a radius or a selection area. Nested boundaries divide the sketch into distinct regions. In a centered 60 x 40 rectangle with a centered diameter-8 circle, (-20, 0) selects the outer region (plate with hole), (0, 0) selects the disk, and both points select the entire rectangle. Pattern handles select fixed initial grid identities; unlike suppress, they do not change the sketch. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Keep a through-all cut extrusion in a variable, subtract it from its receiver, then pass that exact variable to the body pattern to repeat the native cut. A finite cut can apply multiple independent closed regions from one detached explicit standard-plane sketch directly to the receiver, when the tool is unnamed, unshifted, not copied and has no sketch patterns. Standalone multi-body extrusion, named/copied tools, and split receiver results are not implied by this contract. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal. Nonzero or symbolic taper_deg supports one finite one-sided rectangle or circle; positive expands, negative contracts. The initial scope excludes through-all, symmetric/interval, explicit region selection and patterned taper. Zero preserves straight extrusion.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)
```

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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; &#124; None | mm | None | Signed scalar distance or ordered signed extent bounds.  |
| through_all | bool | — | False | Native through cut in exact source subtraction; no distance or dir.  |
| dir | [Direction](../geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Exact local XY points or a fixed owner-local grid subset.  |
| taper_deg | Scalar | deg | 0 | Signed draft angle away from the start plane, strictly between -90 and 90.  |

**Returns:** Shape. An extrusion Shape or deferred through-all tool.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.extrude-sketch/7.json)

#### feature {#features-feature}

A Feature is an optional semantic history label, not a body or a requirement for patterns. Prefer direct applied Hole/cutter references for patterns. This context retains explicit naming for configuration columns. A cut may start suppressed via suppressed=True; native history remains available to restore it. Completed component definitions expose exact named cuts with feature(name). Exactly one cut is permitted.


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
| suppressed | bool | — | False | Initial native suppression state for cuts.  |

**Returns:** Feature. Named history context.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.feature/1.json)

#### fillet {#features-fillet}

Select owner-relative vertical, horizontal, parallel or all edges, a cardinal pair, face boundaries or explicit XYZ picks. Curved horizontal membership requires exact native planar evidence. Exact edges by default; opt in to native tangent propagation with tangent_chain=True.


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
| tangent_chain | bool | — | False | Include native tangent continuations of selected edges.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/fillet_vertical/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/fillet_vertical/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/fillet_vertical/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.fillet/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.fillet/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.fillet/3.json)

#### flange {#features-flange}

Use fixed XYZ picks on the sheet edges and positive height. Native edge angles must be positive in this qualified backend slice; signed production parity remains under investigation. Unprovided options retain native defaults.


```python
shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)
```

**Usage**

Add an edge flange.

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; | — | Required | Fixed XYZ edge picks.  |
| height | Scalar | mm | Required | Positive flange height.  |
| angle | Scalar | deg | 90 | Bend angle.  |
| height_from | str &#124; None | — | None | Outer, inner or tangent.  |
| position | str &#124; None | — | None | Inside, outside, middle, material_outside or tangent.  |
| flip | bool | — | False | Reverse bend direction.  |

**Returns:** Shape. The sheet with its native edge flange history.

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

{{< forge-example-link "dev" "examples/sheet_edge_flange/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_edge_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_edge_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_edge_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.flange/1.json)

#### fold {#features-fold}

Consume a completed standalone Sketch.line or two fixed XY/XYZ points. Retain the native sheet rule and exact source body; angle is editable. One standalone linear sheet history, including a direct flat multi-profile cut and its rectangular feature pattern before folds. General solid compositions remain deferred.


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

**Returns:** Shape. The sheet with its native fold history.

**Complete examples**

**Native fold**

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

{{< forge-example-link "dev" "examples/sheet_fold/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_fold/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_fold/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_fold/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.fold/1.json)

#### hem {#features-hem}

Use fixed XYZ edge picks and positive length. The optional gap is twice the inner bend radius; omitted gap retains the native sheet rule default.


```python
shape.hem(*, edges, length, gap=None, flip=False)
```

**Usage**

Hem a native sheet.

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| edges | list&#91;XYZ&#93; &#124; tuple&#91;XYZ, ...&#93; | — | Required | Fixed XYZ edge picks.  |
| length | Scalar | mm | Required | Positive hem length.  |
| gap | Scalar &#124; None | mm | None | Optional positive gap.  |
| flip | bool | — | False | Reverse hem direction.  |

**Returns:** Shape. The sheet with its native hem history.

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

{{< forge-example-link "dev" "examples/sheet_hem/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_hem/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_hem/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_hem/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.hem/1.json)

#### Lip {#features-lip}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Lip(*, width, height)
```

**Usage**

Create a native shell rim lip.

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native shell rim lip.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.lip/1.json)

#### Loft {#features-loft}

Pass two distinct completed sketches from the same owner, on parallel principal planes at distinct signed normal offsets. Each must define a single closed region. Authored section order and symbolic offsets remain editable. An unnamed untransformed tool can join or cut an exact receiver using + or -. No rails, open sections or sampled extrusions.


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

**Returns:** Shape. The authored loft shape.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.loft/1.json)

#### path_flange {#features-path-flange}

Consume the exact completed owned line-only open Sketch chain. The native backend supports 1 to 64 connected straight lines; arcs are not supported. Omitted radius uses the native sheet rule.


```python
shape.path_flange(*, edge, path, radius=None)
```

**Usage**

Path flange a native sheet.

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

**Returns:** Shape. The sheet with its native path flange history.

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

{{< forge-example-link "dev" "examples/sheet_path_flange/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_path_flange/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_path_flange/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_path_flange/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.path-flange/1.json)

#### perforate {#features-perforate}

The production default annotate operation affects the flat pattern, DXF and reported net material volume, not the physical 3D boundary representation. Native pitch must exceed diameter. Physical model cuts are not exposed by this parity API.


```python
shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')
```

**Usage**

Perforate a native sheet.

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

**Returns:** Shape. The sheet with its native perforate history.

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

{{< forge-example-link "dev" "examples/sheet_perforate/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_perforate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_perforate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_perforate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.perforate/1.json)

#### at {#features-plastic-at}

Literal XYZ point on the actual receiver surface; dimensions remain editable. For the shell inner-bottom Boss placement, use on().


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
| x | float | — | Required | Support X coordinate in mm.  |
| y | float | — | Required | Support Y coordinate in mm.  |
| z | float | — | Required | Support Z coordinate in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply with +.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.plastic-at/1.json)

#### on {#features-plastic-on}

Select the exact receiving shell's Faces.INNER_BOTTOM. Literal X and Y are owner XY coordinates; the native floor height and unique face membership are observed at execution. The native support follows saved shell wall edits. Other faces, features and symbolic position coordinates are outside this contract.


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
| target | Face | — | Required | Exact current receiver's inner-bottom Face.  |
| x | float | — | 0 | Literal owner X in mm.  |
| y | float | — | 0 | Literal owner Y in mm.  |

**Returns:** PlacedPlasticFeature. Placed Boss; apply with + to its exact receiver.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.plastic-on/1.json)

#### Rest {#features-rest}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Rest(*, width, height, length=None, along=None, direction=None)
```

**Usage**

Create a native support pad.

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |
| length | Scalar &#124; None | — | None | length.  |
| along | XYZ &#124; None | — | None | along.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native support pad.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.rest/1.json)

#### revolve {#features-revolve}

Create an exact native editable solid. A completed standalone Sketch must contain one closed profile. A shifted plane requires an explicit AxisLine with matching symbolic normal coordinate. Positive angle up to 360 degrees; sym splits the total sweep. Apply an unnamed untransformed tool with + or - for one native join or cut on the receiver. The existing pattern source can select a direct applied revolve cut or join.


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

**Returns:** Shape. The authored revolution shape.

**Complete examples**

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

{{< forge-example-link "dev" "examples/revolve_cylinder/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.revolve/1.json)

#### circular_pattern {#features-shape-circular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole or cut tool as the first argument to repeat that native operation. A named feature context is not required. The source must be in the current Hole/Boolean history; arbitrary modifier, copied-body or multiple-source histories and per-instance suppression are not qualified. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | Scalar | — | Required | Original-inclusive count.  |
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

{{< forge-example-link "dev" "examples/shape_pattern_circular/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shape-circular-pattern/1.json)

#### linear_pattern {#features-shape-linear-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole or cut tool as the first argument to repeat that native operation. A named feature context is not required. The source must be in the current Hole/Boolean history; arbitrary modifier, copied-body or multiple-source histories and per-instance suppression are not qualified. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| count | Scalar | — | Required | Original-inclusive count.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](../geometry/#geometry-axis) &#124; [Vector](../geometry/#geometry-vector) | — | Axis.X | Owner-local direction.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shape-linear-pattern/2.json)

#### path_pattern {#features-shape-path-pattern}

Path must be a completed principal-plane Sketch with one unrounded closed Polygon2D or Path2D contour. Native curves are bound in authored order. Copies keep identical orientation. Count includes the original. Omit source for whole-body copies; pass an exact applied cut in the current Hole/Boolean history to repeat that operation. Arbitrary modifier and multiple-source histories are deferred. Open paths and other orientation modes are deferred. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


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
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; None | — | None | Exact applied operand or operation result; omit for body pattern. Native capability limits apply.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional legacy named context reference; mutually exclusive with source.  |

**Returns:** Shape. Native pattern result.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shape-path-pattern/1.json)

#### rectangular_pattern {#features-shape-rectangular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Counts include the original. Omit the source to copy the whole body (distinct terminal bodies). Pass the exact previously applied Hole, cut tool or supported additive tool as the first argument to repeat that native operation. A named feature context is not required. Immediate direct cylinder joins and exact face-attached sketch extrusion joins are qualified; no temporary tool bodies are created. A selected unnamed union of Cylinder and Cone cutters with relative moves is lowered as ordered direct cuts and patterned together, preserving symbolic placement, dimensions, count and pitch. Other composed tools are not qualified. A direct multi-profile cut on an original flat sheet can be repeated before native folding; use one sketch for disjoint physical openings. Legacy cut sources use the existing Hole/Boolean history. New additive sources must be the immediate applied join. Arbitrary intervening modifier, copied-body or independently selected multiple-source histories and per-instance suppression are not qualified. The neutral source selector can identify other authored applied operations, but new source/receiver combinations require separate native qualification. SolidCraft 0.54.1 does not support native Boss patterns; no geometric substitute is performed.


```python
shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)
```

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shape-rectangular-pattern/2.json)

#### sheet_metal {#features-sheet-metal}

Create a sheet body with its explicit native sheet rule, not an ordinary solid extrusion. Use a completed unrotated and unshifted XY Sketch with one closed profile and no patterns, as a standalone sheet root or the sole local sheet root of a component. Thickness and bend radius are positive lengths; K-factor is a unitless ratio strictly between zero and one. Rule dimensions preserve editable parameters. Fold and other continuation features are separate capabilities. Standard Hole and CounterboreHole operations and direct finite sketch and cylinder cuts can be applied in the qualified linear sheet history; the native sheet is retained.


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

**Returns:** Shape. The authored sheet blank.

**Complete examples**

**Editable sheet blank**

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

{{< forge-example-link "dev" "examples/sheet_blank/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.sheet-metal/1.json)

#### shell {#features-shell}

Remove one or more distinct cardinal faces and retain a constant native inward wall thickness. Openings must resolve to unique actual planar faces.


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

{{< forge-example-link "dev" "examples/shell_box/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.shell/1.json)

#### SnapFit {#features-snap-fit}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

**Usage**

Create a native cantilever snap fit.

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | length.  |
| thickness | Scalar | — | Required | thickness.  |
| width | Scalar | — | Required | width.  |
| catch_depth | Scalar | — | Required | catch depth.  |
| catch_length | Scalar | — | Required | catch length.  |
| hook | XYZ | — | Required | hook.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native cantilever snap fit.**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0113/api-examples/features.snap-fit/1.json)

