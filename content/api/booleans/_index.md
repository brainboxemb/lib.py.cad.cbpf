---
title: "Booleans"
---


## Reference {#modeling-api}

Step: **step0185** · Qualification: **passed**

Source revision: `65940a99031c01b5792153838997848739eaa6a1`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#booleans--standalone-calls}

#### cut {#booleans-joint_cut}

**Function** — Remove material from several separate solids in one operation.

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

**Syntax**

```python
cut(*, targets, tool)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| targets | tuple&#91;Shape3D, ...&#93; | — | Required | Two or more distinct current shapes in the same owner.  |
| tool | Shape3D | — | Required | Separate finite cutting extrusion.  |

**Returns:** Shape3D. The terminal remaining material of all selected shapes, including an empty result.

**Behavior and limitations**

Select two or more distinct shapes and one separate cutting tool. The cut removes overlapping material from every selected shape, without joining them. A shape that is not selected remains unchanged even if the tool intersects it. All selected shapes and the tool must belong to the same owning model or component and must not be used independently elsewhere.

**Supported SolidCraft inputs.** Use independent Boxes or Z-axis Cylinders with supported relative moves, and an unnamed, untransformed positive finite extrusion of a rectangle or circle sketch on Plane.XY. Multiple rectangles or circles, including nested loops, use ordinary default extrusion profile selection. A component definition may be shared by linked occurrences; the cut changes that definition for every placement. Target and tool dimensions and supported placements remain editable.

**Result.** The operation returns one Shape3D representing the remaining material of all selected shapes. A selected body may split, remain unchanged or disappear completely. Subsequent valid saved parameter edits may restore material. The result is terminal, even when only one body remains: it cannot be used for further geometry, single-body references, naming, configuration or presentation. Edit the existing model parameters in the saved SolidCraft model.

**Limitations.** No prior split or pattern target, individual member selection, cross-owner cut, or annotated component is supported. Target material, appearance and feature metadata are excluded. The tool cannot have a name, feature metadata, material, appearance, attached face, through-all extent or taper. Sketch offset, origin, rotation, dimensions, patterns, projected geometry and explicit region selection are excluded. Use ordinary subtraction (-) for a single receiving shape. MitCAD execution is not supported.

{{< forge-details "Complete examples" >}}

**Shorten two independent blocks**

```python
from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(2))
```

{{< /forge-details >}}

**Shorten two independent blocks:** {{< forge-example-link "main" "examples/joint_cut/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/joint_cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/joint_cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/joint_cut/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.joint_cut/1.json)

{{< /forge-details >}}

### Methods and operators {#booleans--methods-and-operators}

#### Addition {#booleans-add}

**Operator** — Join two solids or apply a placed feature.

**Usage**

Join two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Drill a hole in a plate.

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10)
model = plate + Hole(r=3).on(plate.top)
```

**Syntax**

```python
a + b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid receiver.  |
| b | Shape3D &#124; Hole &#124; PlacedHole &#124; PlasticFeature &#124; PlacedPlasticFeature | — | Required | Right solid or placed feature; an unplaced feature is rejected.  |

**Returns:** Shape3D. A new shape retaining the modeling operations.

**Behavior and limitations**

Use + to join two solid shapes. For solids this is the same Boolean union as &#124;.

**Placed features.** When the right operand is a positioned Hole, + applies the drilling operation to the receiving body and removes material. This is not a Boolean union. Place the hole using at or on before applying it. Placed Boss, Lip, Rest and SnapFit features are also applied directly to a body.

For example, plate + Hole(r=3).on(plate.top) drills a 6 mm diameter hole in the plate. The hole constructors and their placement methods are described under 3D Primitives.

{{< forge-details "Complete examples" >}}

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

**Hole positioned on a face**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

{{< /forge-details >}}

**Stack two boxes:** {{< forge-example-link "main" "examples/join/model.py" >}}

**Hole positioned on a face:** {{< forge-example-link "main" "examples/hole_face/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.add/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.add/2.json)

{{< /forge-details >}}

#### Cut {#booleans-cut}

**Operator** — Remove the right solid from the left solid.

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

**Syntax**

```python
a - b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid shape.  |
| b | Shape3D | — | Required | Right solid shape.  |

**Returns:** Shape3D. A new shape retaining the order of the operations.

**Behavior and limitations**

Use - to remove material from the left solid wherever it overlaps the right solid. Both original operands are unchanged; the returned shape represents the remaining material.

For example, subtract a 20 × 10 × 20 mm box from a centered 60 × 40 × 10 mm box to cut a rectangular opening through the plate. Use parentheses to control the order when combining cuts, joins and intersections.

**Patterned tool.** An ordinary rectangular pattern of an unshared, unnamed and unannotated cylinder with literal placement or parameter-dependent relative moves may be the right operand. Symbolic placement requires the default XY grid. With start alignment, no reversal or omissions, the supported case removes material at each station while retaining one solid. Placement expressions, cylinder dimensions, count and pitch remain editable; count includes the original. The original cut may remove no material. Independent reuse of the seed or pattern and selection of the composite Boolean as one feature are excluded.

**Limitations.** SolidCraft supports cuts leaving one solid and a rectangular through-cut that splits a Box into two solids. Arbitrary later operations on split solids and successful empty results have not been established. Apply positioned Hole features using + instead of -.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**cut:** {{< forge-example-link "main" "examples/cut/model.py" >}}

**moved cut:** {{< forge-example-link "main" "examples/moved_cut/model.py" >}}

**nested cut:** {{< forge-example-link "main" "examples/nested_cut/model.py" >}}

**unchanged cut:** {{< forge-example-link "main" "examples/unchanged_cut/model.py" >}}

**round through hole:** {{< forge-example-link "main" "examples/round_through_hole/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.cut/5.json)

{{< /forge-details >}}

#### Cut 2D {#booleans-cut2d}

**Operator** — Subtract one planar region from another.

**Usage**

Combine independent planar profiles.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

**Syntax**

```python
a - b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar region definition.

**Behavior and limitations**

Use - to remove the area of the right planar profile from the left profile. For example, subtracting a centered 20 mm diameter circle from a 60 × 40 mm rectangle defines a rectangular region with a circular opening.

Use independent profiles rather than entities inside an active Sketch. The operands remain unchanged. The result describes the planar material relationship, which is evaluated when extruded within the supported profile cases.

{{< forge-details "Complete examples" >}}

**Cut 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

{{< /forge-details >}}

**Cut 2D:** {{< forge-example-link "main" "examples/cut2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.cut2d/1.json)

{{< /forge-details >}}

#### Intersect {#booleans-intersect}

**Operator** — Keep only the overlapping material of two solids.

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

**Syntax**

```python
a & b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid shape.  |
| b | Shape3D | — | Required | Right solid shape.  |

**Returns:** Shape3D. A new shape retaining the order of the operations.

**Behavior and limitations**

Use &amp; to retain the volume common to both solid operands. Neither original operand changes. Parentheses control the order when an intersection is combined with joins or cuts.

**Limitations.** SolidCraft supports intersections producing one closed solid. An empty successful result and arbitrary intersections producing several solids have not been established. The verified disjoint intersection reports an error.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**intersect:** {{< forge-example-link "main" "examples/intersect/model.py" >}}

**composite intersect:** {{< forge-example-link "main" "examples/composite_intersect/model.py" >}}

**containing intersect:** {{< forge-example-link "main" "examples/containing_intersect/model.py" >}}

**curved intersect:** {{< forge-example-link "main" "examples/curved_intersect/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.intersect/4.json)

{{< /forge-details >}}

#### Intersect 2D {#booleans-intersect2d}

**Operator** — Keep only the overlapping area of two planar profiles.

**Usage**

Combine independent planar profiles.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

**Syntax**

```python
a & b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar region definition.

**Behavior and limitations**

Use &amp; to keep the planar material common to both profiles. For example, intersecting a rectangle with a circle lying entirely inside it defines the circular region.

Use independent profiles rather than entities inside an active Sketch. The operands remain unchanged. The planar relationship is evaluated when extruded within the supported profile cases.

{{< forge-details "Complete examples" >}}

**Intersect 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

{{< /forge-details >}}

**Intersect 2D:** {{< forge-example-link "main" "examples/intersect2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.intersect2d/1.json)

{{< /forge-details >}}

#### Union {#booleans-union}

**Operator** — Join two solids into one part.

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

**Syntax**

```python
a | b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape3D | — | Required | Left solid shape.  |
| b | Shape3D | — | Required | Right solid shape.  |

**Returns:** Shape3D. A joined shape retaining the order of the operations.

**Behavior and limitations**

Use &#124; or + between two solid Shapes to combine their material. Neither original operand changes. Only + also accepts placed features, such as a positioned hole; &#124; requires two solids.

**Operation order.** Use parentheses to control which bodies are joined first. For a + b + c, the first two bodies are joined before adding c. For a + (b + c), b and c are joined first. SolidCraft uses that completed right-hand union as the target of the final join, while Forge retains the written operand order. The result can be positioned like a primitive.

**Patterned tool.** An ordinary rectangular pattern of an unshared, unnamed and unannotated cylinder with literal placement or parameter-dependent relative moves may be the right operand. Symbolic placement requires the default XY grid. This case supports start alignment, no reversal or omissions and one connected receiver. Placement expressions, cylinder dimensions, count and pitch remain editable, including count one. Do not separately realize or reuse the seed or pattern as independent geometry, or select the resulting composite Boolean as one feature.

A positive one-sided extrusion of a literal rectangle or two concentric circles on the exact current receiver face can also be patterned and joined as an ordinary tool. Use the default XY grid with start alignment, no reversal or omission. The extrusion height, counts and pitches remain editable. This attached case supports join only, not cut; independent use, taper, sketch patterns, projections and explicit profile selection are excluded.

**Limitations.** Connected unions producing one solid are supported. Joining bodies is different from grouping independent bodies in a component or assembly. Arbitrary disconnected unions have not been established.

{{< forge-details "Complete examples" >}}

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

{{< /forge-details >}}

**Stack two boxes:** {{< forge-example-link "main" "examples/join/model.py" >}}

**Overlapping boxes:** {{< forge-example-link "main" "examples/overlapping_join/model.py" >}}

**Chain three boxes:** {{< forge-example-link "main" "examples/triple_join/model.py" >}}

**Right-nested union followed by a body move:** {{< forge-example-link "main" "examples/moved_join/model.py" >}}

**round boss:** {{< forge-example-link "main" "examples/round_boss/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.union/5.json)

{{< /forge-details >}}

#### Union 2D {#booleans-union2d}

**Operator** — Combine the material areas of two planar profiles.

**Usage**

Combine independent planar profiles.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

**Syntax**

```python
a + b
a | b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar region definition.

**Behavior and limitations**

Use + or &#124; to combine the planar areas of two independent profiles. A circle lying entirely inside a rectangle does not create an opening in their union; use - to subtract its area instead.

Use independent profiles rather than entities inside an active Sketch. The operands remain unchanged. The planar relationship is evaluated when extruded within the supported profile cases.

{{< forge-details "Complete examples" >}}

**Union 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

{{< /forge-details >}}

**Union 2D:** {{< forge-example-link "main" "examples/union2d/model.py" >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6ee534c0abbdac3aaa483e2a1694c79be21a3f1e/current/step0185/api-examples/booleans.union2d/1.json)

{{< /forge-details >}}

