---
title: "Finite extrusion of planar sources"
---

Extrude an authored planar source into a solid.

Snapshot **step0095** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## extrude_positive

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/reopen-session.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-extrude-extent" "Extent" >}} | A finite scalar follows the authored sketch normal; a negative scalar reverses it. Explicit direction uses a positive magnitude, BOTH splits the total thickness, and literal ordered interval bounds span zero. Invalid or ambiguous extents fail. |
| {{< forge-anchor "spec-extrude-source" "Source" >}} | Preserve the exact authored profile or explicit sketch as the neutral source, including the independent Boolean planar intent; do not replace it with a measured solid. |
| {{< forge-anchor "spec-extrude-examples" "Examples" >}} | The documented finite rectangle, nested circular tube and supported rectangle/circle Boolean examples realize one closed solid with the expected signed bounds and volume; explicit XZ sketch preserves its plane. General planar regions, attached datums, through-all cuts and grid region selection are not inferred from these examples. |
| {{< forge-anchor "spec-extrude-detached-cut" "Detached cut" >}} | A finite detached explicit standard-plane sketch with multiple closed regions may be subtracted as one unnamed, unshifted, non-copied tool without sketch patterns. Preserve native profile selection, symbolic extent and exact receiver; standalone multiple bodies and split receiver results are not implied. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0095**

Qualified source: `1597f3dd5772375eb880a06a366954407173b295`

Qualification: **passed**

### Features

#### extrude {#features-extrude}

Create a solid Shape from the original planar intent. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. No public coordinate-based region pick. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal.


```python
profile.extrude(distance, *, dir=None, name=None)
```

**Usage**

Extrude the source into a solid.

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar &#124; tuple&#91;float, float&#93; | mm | Required | Signed scalar distance or ordered signed extent bounds.  |
| dir | [Direction](../../../api/geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid preserving the original planar source and extent.

**Complete examples**

**extrude_positive**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**extrude_negative**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude(-40)
```

**extrude_symmetric**

```python
from forge import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
```

**extrude_interval**

```python
from forge import Rectangle2D

model = Rectangle2D(60, 40).extrude((-10, 30))
```

**extrude_cut**

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) - Circle2D(d=20)).extrude(40)
```

**extrude_union**

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) + Circle2D(d=20)).extrude(40)
```

**extrude_intersection**

```python
from forge import Circle2D, Rectangle2D

model = (Rectangle2D(60, 40) & Circle2D(d=20)).extrude(40)
```

**Editable path width and corner radius**

```python
from forge import Close, Left, Path2D, Right, Start, Up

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/extrude_positive/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/stub_extrude_positive/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/7.json)
- [Example 8 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude/8.json)

#### extrude {#features-extrude-sketch}

Create a solid Shape from the original planar intent. Explicit + or - selects the geometric operation. For through_all=True, subtract from the exact support body; no independent infinite solid. Explicit Face support remains unchanged. The bounded cardinal datum path preserves its authored frame, with native face history when equivalent or an associative explicit datum plane when qualified. See the Step0073 design log. Finite joins and cuts on a supported extrusion's historical datum use its original associative frame and the current exact material receiver. Exact simple-profile side datums, literal rotation and bounded union supports follow the Sketch contract. This is distinct from through-all. General cut/intersection extrema and arbitrary contour-side support are not inferred from initial native geometry. A scalar distance follows the sketch normal (negative reverses it). Direction.BOTH splits total thickness equally. A tuple defines independent signed extent bounds spanning zero. Explicit profiles select the closed material region containing each local XY point; a point is not a radius or a selection area. Nested boundaries divide the sketch into distinct regions. In a centered 60 x 40 rectangle with a centered diameter-8 circle, (-20, 0) selects the outer region (plate with hole), (0, 0) selects the disk, and both points select the entire rectangle. Pattern handles select fixed initial grid identities; unlike suppress, they do not change the sketch. Independent profiles use XY. Explicit Sketch preserves the authored plane. Native support is restricted to simple closed sketch regions and strictly nested pairs of rectangles/circles until general planar regions are proven. Keep a through-all cut extrusion in a variable, subtract it from its receiver, then pass that exact variable to the body pattern to repeat the native cut. A finite cut can apply multiple independent closed regions from one detached explicit standard-plane sketch directly to the receiver, when the tool is unnamed, unshifted, not copied and has no sketch patterns. Standalone multi-body extrusion, named/copied tools, and split receiver results are not implied by this contract. Scalar extrusion distance may retain a parameter expression; tuple bounds currently remain literal.


```python
sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None)
```

**Usage**

Extrude the source into a solid.

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

Plate with a hole

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

Only the circular disk

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

Entire rectangle without a hole

```python
from forge import Circle2D, Rectangle2D, Sketch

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
| dir | [Direction](../../../api/geometry/#geometry-direction) &#124; None | — | None | Explicit direction for positive scalar magnitude; BOTH is total thickness.  |
| name | str &#124; None | — | None | Optional authored body name.  |
| profiles | list&#91;tuple&#91;float, float&#93;&#93; &#124; SketchProfileSelection &#124; None | — | None | Exact local XY points or a fixed owner-local grid subset.  |

**Returns:** Shape. An extrusion Shape or deferred through-all tool.

**Complete examples**

**Face-attached through cut**

```python
from forge import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**extrude_tube**

```python
from forge import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**extrude_xz**

```python
from forge import Plane, Rectangle2D, Sketch

with Sketch(name="Side", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)

model = sketch.extrude(-40)
```

**Editable plate with movable hole**

```python
from forge import Circle2D, Rectangle2D, Sketch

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
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(-20, 0)])
```

**Only the circular disk**

```python
from forge import Circle2D, Rectangle2D, Sketch

hole_mm = 8

with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=hole_mm)

model = sketch.extrude(10, profiles=[(0, 0)])
```

**Entire rectangle without a hole**

```python
from forge import Circle2D, Rectangle2D, Sketch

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/5.json)
- [Example 6 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/6.json)
- [Example 7 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/api-examples/features.extrude-sketch/7.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Finite {#bks-sc-extrude-finite}

Realize the qualified finite example matrix through one native sketch and one extrusion feature, preserving the sketch identity and literal two-sided interval distances. Retain the expected geometry and sketch plane through save/reopen.

Realizes: [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent), [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source), [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples)

#### solidcraft · Detached cut {#bks-sc-extrude-detached-cut}

Bind one native extrusion cut to the observed target, without realizing separate cutter solids. Retain the single-receiver guard and existing independent tool histories; saved changes to plane offset and depth retain both cavities.

Realizes: [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut)

{{< /forge-details >}}

## Verification evidence

**7 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0095** · Qualification: **passed**

Qualified source: `1597f3dd5772375eb880a06a366954407173b295`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.54.1.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-extrude-extent" "Extent" "Frontend unit" "ok" "5 passed" >}}

Construct five scalar/directional/interval extents.

**Acceptance criteria**

- ExtrudeIR preserves the rectangle and exact expected signed bounds.

Verification ID: `VER-EXTRUDE-EXTENT`

Verifies: [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-EXTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/unit/frontend/test_extrude.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;-40-None-bounds1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;40-None-bounds0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;40-both-bounds3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;40-negative-bounds2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_extent_intent&#91;distance4-None-bounds4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-source" "Source" "Frontend unit" "ok" "1 passed" >}}

Compare two symmetric extent forms on one Boolean profile.

**Acceptance criteria**

- Bounds match, intents differ and the Boolean source identity is exact.

Verification ID: `VER-EXTRUDE-SOURCE`

Verifies: [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source), [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/unit/frontend/test_extrude.py#L33)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_preserve_source_and_symmetry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-sketch" "Sketch" "Frontend unit" "ok" "1 passed" >}}

Extrude an explicit named sketch.

**Acceptance criteria**

- ExtrudeIR retains the exact SketchIR object.

Verification ID: `VER-EXTRUDE-SKETCH`

Verifies: [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-SKETCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/unit/frontend/test_extrude.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_explicit_sketch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-invalid" "Invalid" "Frontend unit" "ok" "7 passed" >}}

Construct seven invalid extent requests.

**Acceptance criteria**

- Every request raises ForgeError with the expected nonzero diagnostic.

Verification ID: `VER-EXTRUDE-INVALID`

Verifies: [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent)

Owner: unit.frontend

Test: **[TEST-EXTRUDE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/unit/frontend/test_extrude.py#L75)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;-40-negative&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;0-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;True-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;distance3-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;distance4-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;distance5-both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/frontend/test_extrude.py::test_invalid_extent&#91;nan-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |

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

Test: **[TEST-EXTRUDE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/integration/forge/test_extrude_native.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_cut-83433.62938564083-minimum6-maximum6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_intersection-12566.370614359172-minimum8-maximum8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_interval-96000-minimum3-maximum3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_negative-96000-minimum1-maximum1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_positive-96000-minimum0-maximum0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_symmetric-96000-minimum2-maximum2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_tube-1130.9733552923256-minimum5-maximum5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_union-96000-minimum7-maximum7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_extrude_native.py::test_native_extrusion&#91;extrude_xz-96000-minimum4-maximum4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-detached-plan" "Detached plan" "Backend unit" "ok" "9 passed" >}}

Plan the detached two-profile cut with default and explicit point selection, and seven independent-tool controls.

**Acceptance criteria**

- One cut binds the observed sketch and receiver, retaining symbolic height and depth and exact selected points.
- Standalone, single-entity, named, shifted, copied, join and intersect cases retain existing new-body lowering.

Verification ID: `VER-EXTRUDE-DETACHED-PLAN`

Verifies: [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut), [`BKS-SC-EXTRUDE-DETACHED-CUT`](#bks-sc-extrude-detached-cut)

Owner: unit.backend

Test: **[TEST-EXTRUDE-DETACHED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/unit/backend/test_detached_multi_profile_cut.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_multi_profile_cut_targets_receiver&#91;default&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_multi_profile_cut_targets_receiver&#91;points&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |

Test: **[TEST-EXTRUDE-DETACHED-CONTROLS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/unit/backend/test_detached_multi_profile_cut.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;copied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;intersect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;shifted&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;single&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |
| tests/unit/backend/test_detached_multi_profile_cut.py::test_detached_cut_preserves_other_tool_histories&#91;standalone&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-extrude-detached-native" "Detached native" "Forge native" "ok" "1 passed" >}}

Cut two independent rectangular cavities in one native operation, reopen and edit height and depth.

**Acceptance criteria**

- One closed body, one sketch and one targeted cut; no separate cutter or combine.
- Independent volume, bounds, both cavity wall and floor locations, and symbolic plane origin agree before and after each saved edit and restore.

Verification ID: `VER-EXTRUDE-DETACHED-NATIVE`

Verifies: [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut), [`BKS-SC-EXTRUDE-DETACHED-CUT`](#bks-sc-extrude-detached-cut)

Owner: integration.forge

Test: **[TEST-EXTRUDE-DETACHED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1597f3dd5772375eb880a06a366954407173b295/tests/integration/forge/test_detached_multi_profile_cut_native.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_detached_multi_profile_cut_native.py::test_detached_multi_profile_cut_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0095/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent) | Extent | `REQ-002`, `REQ-010` |
| [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source) | Source | `REQ-002`, `REQ-014` |
| [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples) | Examples | — |
| [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut) | Detached cut | `REQ-002`, `REQ-014` |
| [`BKS-SC-EXTRUDE-FINITE`](#bks-sc-extrude-finite) | Finite | [`SPEC-EXTRUDE-EXTENT`](#spec-extrude-extent), [`SPEC-EXTRUDE-SOURCE`](#spec-extrude-source), [`SPEC-EXTRUDE-EXAMPLES`](#spec-extrude-examples) |
| [`BKS-SC-EXTRUDE-DETACHED-CUT`](#bks-sc-extrude-detached-cut) | Detached cut | [`SPEC-EXTRUDE-DETACHED-CUT`](#spec-extrude-detached-cut) |

{{< /forge-details >}}

