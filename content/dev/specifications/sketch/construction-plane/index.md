---
title: "Positioned and rotated construction planes"
sidebar:
  exclude: true
excludeSearch: true
---

Collect ordered 2D geometry on a plane, datum or native face.

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Face-attached through cut

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/face_through/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-frame-offset" "Offset" >}} | Signed standard-plane offset follows the right-handed plane normal. Omitting explicit origin and rotation preserves the legacy neutral representation. |
| {{< forge-anchor "spec-frame-origin" "Origin" >}} | An explicit standard-plane origin is an owner-local XYZ length tuple and retains symbolic length dependencies. |
| {{< forge-anchor "spec-frame-rotation" "Rotation" >}} | Fixed finite Euler angles rotate the standard-plane basis about its origin in X, Y, Z order. |
| {{< forge-anchor "spec-frame-validation" "Validation" >}} | Explicit origin and rotation require a standard plane and zero offset. Invalid coordinates and non-finite or boolean angles are rejected. |
| {{< forge-anchor "spec-frame-extrusion" "Extrusion" >}} | Finite extrusion follows the authored sketch frame and retains its origin and depth dependencies after supported saved edits. |
| {{< forge-anchor "spec-frame-limits" "Limits" >}} | Explicit frames do not extend the current supported revolve, loft or path-pattern contracts. The reusable-plane extension does not alter those operation-specific limits. |
| {{< forge-anchor "spec-frame-reusable" "Reusable" >}} | A standard Plane derives immutable reusable construction-plane values by XYZ owner-axis moves in mm and X then Y then Z right-handed rotations in degrees about the plane's own origin. Retain all scalar dependencies and ordered rotations. Sketch and Shape.mirror accept the same value; do not combine a transformed plane with legacy explicit sketch frame arguments. |
| {{< forge-anchor "spec-frame-reusable-reflection" "Reusable reflection" >}} | Reflect an owned body exactly across the translated and rotated plane, preserving the source in history, authored root consumption, copy names, symbolic reflected origin and independent occurrence placements. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0130**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Qualification: **passed (adopted)**

### Sketch

#### Sketch {#sketch-sketch}

Collect ordered 2D geometry on a named plane. Sketch coordinates are local to the selected plane. A cardinal Shape datum supplies a construction frame; Shape.face(Faces.TOP) supplies an actual native support. Face sketch coordinates use the native attachment frame. No implicit modification or Boolean. For finite standard-plane extrusions, the normal-axis cap datums retain the authored scalar extent: XY top/bottom, XZ front/back, YZ right/left. A historical cap remains owned by the original extrusion when a later finite join or cut modifies the exact same material history. It does not select a current outer face. Single unpatterned rectangle, rounded rectangle and circle extrusions also retain exact side extrema. Literal rigid rotation carries the authored cardinal frame with the body. For extrusion-derived unions of supported operands with matching support normals, the current datum uses the exact symbolic outer support of both operands. Arbitrary contour sides, symbolic angular bases and general cut extrema remain unsupported. Entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced. Standard-plane offset follows the right-handed normal (XZ normal is -Y). Reusable transformed Plane values retain authored XYZ moves and rotation dependencies; do not combine them with the legacy offset, origin or rotation keywords. Explicit origin is an owner-local XYZ length tuple; rotation is a fixed XYZ degree tuple applied X then Y then Z about that origin. Both require a standard plane and zero offset. Explicit frames are supported for sketch and finite extrusion; revolve, loft and path patterns are deferred.


```python
Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)
```

**Usage**

Author one plate sketch.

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
| name | str | — | Sketch | User-facing name.  |
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) &#124; [Reference](../../../api/geometry/#geometry-reference) &#124; Face | — | Plane.XY | Named plane, datum or native face reference.  |
| offset | Scalar | mm | 0 | Signed standard-plane normal displacement.  |
| origin | tuple&#91;Scalar, Scalar, Scalar&#93; &#124; None | mm | None | Explicit owner-local XYZ coordinates.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | deg | None | Fixed owner-axis XYZ rotation.  |

**Returns:** Sketch. The authored object.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Explicit oblique sketch frame**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Tilted", plane=Plane.XY, origin=(2, 3, 8), rotation=(0, 45, 0)) as sketch:
    Rectangle2D(12, 6)

model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/sketch.sketch/3.json)

### Transformations

#### move {#transformations-plane-move}

Translate along the owner-local XYZ axes without rotating the plane. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.


```python
plane.move(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | mm | 0 | Owner X component.  |
| y | PlaneArgument | mm | 0 | Owner Y component.  |
| z | PlaneArgument | mm | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/transformations.plane-move/1.json)

#### rotate {#transformations-plane-rotate}

Rotate about the plane's own origin using owner X, Y, Z axes in that order. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.


```python
plane.rotate(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | deg | 0 | Owner X component.  |
| y | PlaneArgument | deg | 0 | Owner Y component.  |
| z | PlaneArgument | deg | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/transformations.plane-rotate/1.json)

#### move {#transformations-construction-plane-move}

Translate along the owner-local XYZ axes without rotating the plane. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.


```python
construction_plane.move(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | mm | 0 | Owner X component.  |
| y | PlaneArgument | mm | 0 | Owner Y component.  |
| z | PlaneArgument | mm | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/transformations.construction-plane-move/1.json)

#### rotate {#transformations-construction-plane-rotate}

Rotate about the plane's own origin using owner X, Y, Z axes in that order. Return a new immutable construction-plane value. Literal and symbolic inputs are retained; the original plane remains unchanged.


```python
construction_plane.rotate(x=0, y=0, z=0)
```

**Usage**

Define a reusable translated and rotated sketch support.

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | PlaneArgument | deg | 0 | Owner X component.  |
| y | PlaneArgument | deg | 0 | Owner Y component.  |
| z | PlaneArgument | deg | 0 | Owner Z component.  |

**Returns:** ConstructionPlane. New reusable plane with the authored transform retained.

**Complete examples**

**Reusable angled sketch support**

```python
from cbpf import Plane, Rectangle2D, Sketch

plane = Plane.XY.move(z=20).rotate(x=30)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(12, 6)
model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/transformations.construction-plane-rotate/1.json)

#### mirror {#transformations-mirror}

Reflect one body across a plane in its owning component's coordinates. The source remains in native feature history but not in final geometry. Component and occurrence placements are not reflected.


```python
shape.mirror(plane)
```

**Usage**

Reflect an asymmetric shape across YZ.

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

Reflect an independent copy across the diagonal x=y.

```python
from cbpf import Box, Plane

seed = Box(4, 2, 6, name="Seed").move(x=10, y=2)
diagonal = Plane.XZ.rotate(z=45)
model = seed.copy(name="Reflected").mirror(diagonal)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) | — | Required | Owner-local reflection plane. Standard or transformed Plane. |

**Returns:** Shape. The reflected shape with source history preserved.

**Complete examples**

**Mirror an asymmetric body**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/transformations.mirror/1.json)

### Geometry

#### Plane {#geometry-plane}

**Type:** Enum

Select a right-handed standard sketch frame or derive a reusable construction plane. Sketch coordinates are local to the plane.

| Member | Value | Meaning |
| --- | --- | --- |
| `Plane.XY` | XY | Local X = world +X; local Y = world +Y; normal = world +Z. |
| `Plane.XZ` | XZ | Local X = world +X; local Y = world +Z; normal = world -Y. |
| `Plane.YZ` | YZ | Local X = world +Y; local Y = world +Z; normal = world +X. |

```python
Plane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane translated along owner-local XYZ axes in mm.

```python
Plane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane rotated in degrees about its own origin.

Use a standard right-handed sketch plane.

```python
from cbpf import Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    pass
```

Right and Up follow the positive named axes, not camera orientation. Positive XZ extrusion runs toward world -Y; use BOTH for symmetric width.

```python
from cbpf import Close, Direction, Path2D, Plane, Right, Sketch, Start, Up
with Sketch(plane=Plane.XZ) as sketch:
    Path2D([Start(0, 0), Right(20), Up(10), Close()])
model = sketch.extrude(8, dir=Direction.BOTH)
```

Reuse an immutable translated and rotated owner-local plane.

```python
from cbpf import Parameter, Plane, Rectangle2D, Sketch

angle_deg = Parameter("angle_deg", 30)
plane = Plane.XY.move(z=20).rotate(x=angle_deg)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(40, 20)
model = sketch.extrude(3)
```

#### ConstructionPlane {#geometry-constructionplane}

**Type:** Value object

Immutable authoring value; scalar inputs are normalized by the frontend.

```python
ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])
```

| Field | Type |
| --- | --- |
| `base` | Plane |
| `moves` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |
| `rotations` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |

```python
ConstructionPlane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Translate along owner-local axes without rotating the basis.

```python
ConstructionPlane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Apply X, then Y, then Z about the current plane origin.

Reuse the same plane value for different sketches or a body reflection.

```python
from cbpf import Plane, Parameter

angle_deg = Parameter("angle_deg", 45)
plane = Plane.XZ.move(z=20).rotate(z=angle_deg)
```


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Create {#bks-sc-frame-create}

Use native sketch.create in component frame with the authored origin and basis directions. Preserve symbolic length expressions in the origin.

Realizes: [`SPEC-FRAME-ORIGIN`](#spec-frame-origin), [`SPEC-FRAME-ROTATION`](#spec-frame-rotation)

#### solidcraft · Extrusion {#bks-sc-frame-extrusion}

Execute an actual oblique extrusion on the native sketch frame without an approximate post-extrusion body move.

Realizes: [`SPEC-FRAME-EXTRUSION`](#spec-frame-extrusion)

#### solidcraft · Reusable {#bks-sc-frame-reusable}

Bind native construction-plane identities within each owner and reuse the final identity across sketches and mirrors. Retain editable origin and angle expressions; do not freeze symbolic direction vectors or approximate reflection with rigid body rotations. Standard plane commands remain unchanged.

Realizes: [`SPEC-FRAME-REUSABLE`](#spec-frame-reusable), [`SPEC-FRAME-REUSABLE-REFLECTION`](#spec-frame-reusable-reflection)

{{< /forge-details >}}

## Verification evidence

**10 verification obligations** · 8 functional specifications · 3 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-frame-intent" "Intent" "Legacy unit" "ok" "1 passed" >}}

Inspect one authored symbolic origin and a 45 degree Y rotation in neutral intent and native command lowering.

**Acceptance criteria**

- One length parameter and the authored origin and rotation are retained.
- Three independent basis directions agree with the expected right-handed frame.
- The native sketch.create command uses component frame, the symbolic origin and the expected X and Y directions.

Verification ID: `VER-FRAME-INTENT`

Verifies: [`SPEC-FRAME-ORIGIN`](#spec-frame-origin), [`SPEC-FRAME-ROTATION`](#spec-frame-rotation), [`BKS-SC-FRAME-CREATE`](#bks-sc-frame-create)

Owner: unit.legacy

Test: **[TEST-FRAME-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_construction_plane.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_construction_plane.py::test_explicit_origin_and_rotation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-legacy-offset" "Legacy offset" "Legacy unit" "ok" "3 passed" >}}

Construct sketches with a negative standard-plane offset on XY, XZ and YZ.

**Acceptance criteria**

- All three origins match independent signed normal expectations.
- Neither explicit origin nor rotation appears in the legacy serialized intent.

Verification ID: `VER-FRAME-LEGACY-OFFSET`

Verifies: [`SPEC-FRAME-OFFSET`](#spec-frame-offset)

Owner: unit.legacy

Test: **[TEST-FRAME-LEGACY-OFFSET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_construction_plane.py#L44)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_construction_plane.py::test_legacy_negative_offset&#91;XY-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_legacy_negative_offset&#91;XZ-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_legacy_negative_offset&#91;YZ-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-invalid" "Invalid" "Legacy unit" "ok" "6 passed" >}}

Exercise six invalid explicit-frame constructor inputs.

**Acceptance criteria**

- Invalid origin arity, boolean coordinates, non-finite or boolean rotation and nonzero offset combinations raise ForgeError.

Verification ID: `VER-FRAME-INVALID`

Verifies: [`SPEC-FRAME-VALIDATION`](#spec-frame-validation)

Owner: unit.legacy

Test: **[TEST-FRAME-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_construction_plane.py#L65)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-frame-saved-edit" "Frame saved edit" "SolidCraft native" "ok" "1 passed" >}}

Execute neutral IR for an oblique rectangular prism, save and reopen, then change elevation and depth.

**Acceptance criteria**

- The same sketch identity has the expected world origin and X and Y directions before and after reopening and after both edits.
- One closed named prism has independent analytic volume and bounds at the original and edited dimensions.
- Initial native execution contains no solid.move command.

Verification ID: `VER-SC-FRAME-SAVED-EDIT`

Verifies: [`SPEC-FRAME-EXTRUSION`](#spec-frame-extrusion), [`BKS-SC-FRAME-EXTRUSION`](#bks-sc-frame-extrusion)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-FRAME-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/backend/solidcraft/test_construction_plane_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_construction_plane_native.py::test_native_rotated_positioned_sketch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-euler-order" "Euler order" "IR unit" "ok" "3 passed" >}}

Compare a multi-axis explicit frame to independently calculated X-then-Y-then-Z rotation.

**Acceptance criteria**

- Noncommuting rotations produce the expected independent basis vectors.

Verification ID: `VER-FRAME-EULER-ORDER`

Verifies: [`SPEC-FRAME-ROTATION`](#spec-frame-rotation)

Owner: unit.ir

Test: **[TEST-FRAME-EULER-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/ir/test_sketch_explicit_frame.py#L26)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_explicit_frame.py::test_explicit_frame_euler_order&#91;xy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/ir/test_sketch_explicit_frame.py::test_explicit_frame_euler_order&#91;xz&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/ir/test_sketch_explicit_frame.py::test_explicit_frame_euler_order&#91;yz&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-support-limits" "Support limits" "Frontend unit" "ok" "10 passed" >}}

Exercise explicit frames on nonstandard supports and unsupported operation combinations.

**Acceptance criteria**

- Explicit frames on face and reference supports are rejected.
- Unsupported revolve, loft and path-pattern combinations are rejected rather than silently changing the frame.

Verification ID: `VER-FRAME-SUPPORT-LIMITS`

Verifies: [`SPEC-FRAME-VALIDATION`](#spec-frame-validation), [`SPEC-FRAME-LIMITS`](#spec-frame-limits)

Owner: unit.frontend

Test: **[TEST-FRAME-SUPPORT-LIMITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_construction_plane_limits.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-loft&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-reference&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-revolve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-loft&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-reference&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-revolve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-reusable-intent" "Reusable intent" "Legacy unit" "ok" "11 passed" >}}

Construct immutable public plane values, inspect typed neutral frame and reflected datum.

**Acceptance criteria**

- Owner axes, pivot, rotation order and immutable source are independently checked; exact symbolic dependencies and mm/deg roles survive.
- Invalid numeric values and incompatible legacy Sketch frame keywords are rejected.

Verification ID: `VER-FRAME-REUSABLE-INTENT`

Verifies: [`SPEC-FRAME-REUSABLE`](#spec-frame-reusable), [`SPEC-FRAME-REUSABLE-REFLECTION`](#spec-frame-reusable-reflection)

Owner: unit.legacy

Test: **[TEST-FRAME-REUSABLE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_reusable_construction_plane.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_immutable_symbolic_frame | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

Test: **[TEST-FRAME-REUSABLE-DIAGONAL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_reusable_construction_plane.py#L70)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_diagonal_mirror_origin&#91;-45-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_diagonal_mirror_origin&#91;0-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_diagonal_mirror_origin&#91;45-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

Test: **[TEST-FRAME-REUSABLE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_reusable_construction_plane.py#L82)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_reusable_construction_plane.py::test_invalid_reusable_plane_value&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_invalid_reusable_plane_value&#91;angle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_invalid_reusable_plane_value&#91;inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_invalid_reusable_plane_value&#91;nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

Test: **[TEST-FRAME-REUSABLE-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_reusable_construction_plane.py#L95)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_rejects_duplicate_frame&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_rejects_duplicate_frame&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_reusable_construction_plane.py::test_reusable_plane_rejects_duplicate_frame&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-frame-reusable-raw" "Frame reusable raw" "SolidCraft native" "ok" "1 passed" >}}

Build a shared native construction plane with symbolic angle and offset; reopen and edit.

**Acceptance criteria**

- Same native plane and sketch identities, independently expected frame, body count, bounds and closed volume agree for signed and zero angles and offsets.

Verification ID: `VER-SC-FRAME-REUSABLE-RAW`

Verifies: [`BKS-SC-FRAME-REUSABLE`](#bks-sc-frame-reusable)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-FRAME-REUSABLE-RAW](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/backend/solidcraft/test_shared_construction_plane_probe.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_shared_construction_plane_probe.py::test_native_shared_angled_offset_plane | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-frame-reusable-owner" "Frame reusable owner" "SolidCraft native" "ok" "1 passed" >}}

Compose two native owner-axis rotations about a translated symbolic pivot; reuse in mirror and extrusion and place a linked occurrence.

**Acceptance criteria**

- Both occurrence geometries, local frame, independent bounds and closed volume agree before and after reopening and parameter edits.

Verification ID: `VER-SC-FRAME-REUSABLE-OWNER`

Verifies: [`BKS-SC-FRAME-REUSABLE`](#bks-sc-frame-reusable)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-FRAME-REUSABLE-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/backend/solidcraft/test_shared_construction_plane_probe.py#L138)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_shared_construction_plane_probe.py::test_native_plane_owner_and_noncommuting_angles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-reusable-public" "Reusable public" "Forge native" "ok" "3 passed" >}}

Use the public shared plane value in two sketches and a named independent mirror in a component; reopen and change angles and origin.

**Acceptance criteria**

- One native final plane identity is reused by both sketches and the mirror, and no substitute body rotation is executed.
- Named copies and source remain distinct; exact geometry and linked placement agree across ordinary native edits.
- Independent definitions with the same authored plane and body name receive distinct native plane identities; signed and zero translation edits preserve both bodies and their owner-local placement.
- One native diagonal mirror and two Boolean joins produce the independently expected closed union, without a substitute body rotation.

Verification ID: `VER-FRAME-REUSABLE-PUBLIC`

Verifies: [`SPEC-FRAME-REUSABLE`](#spec-frame-reusable), [`SPEC-FRAME-REUSABLE-REFLECTION`](#spec-frame-reusable-reflection), [`BKS-SC-FRAME-REUSABLE`](#bks-sc-frame-reusable)

Owner: integration.forge

Test: **[TEST-FRAME-REUSABLE-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_reusable_construction_plane_native.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_reusable_construction_plane_native.py::test_reusable_plane_public_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-FRAME-REUSABLE-OWNER-ISOLATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_reusable_construction_plane_native.py#L101)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_reusable_construction_plane_native.py::test_reusable_translated_plane_independent_owners | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-FRAME-REUSABLE-BOOLEAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_reusable_construction_plane_native.py#L150)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_reusable_construction_plane_native.py::test_reusable_diagonal_named_copy_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-FRAME-OFFSET`](#spec-frame-offset) | Offset | — |
| [`SPEC-FRAME-ORIGIN`](#spec-frame-origin) | Origin | `REQ-002`, `REQ-013` |
| [`SPEC-FRAME-ROTATION`](#spec-frame-rotation) | Rotation | — |
| [`SPEC-FRAME-VALIDATION`](#spec-frame-validation) | Validation | — |
| [`SPEC-FRAME-EXTRUSION`](#spec-frame-extrusion) | Extrusion | `REQ-013` |
| [`SPEC-FRAME-LIMITS`](#spec-frame-limits) | Limits | — |
| [`SPEC-FRAME-REUSABLE`](#spec-frame-reusable) | Reusable | `REQ-002`, `REQ-010`, `REQ-013`, `REQ-014` |
| [`SPEC-FRAME-REUSABLE-REFLECTION`](#spec-frame-reusable-reflection) | Reusable reflection | `REQ-010`, `REQ-014` |
| [`BKS-SC-FRAME-CREATE`](#bks-sc-frame-create) | Create | [`SPEC-FRAME-ORIGIN`](#spec-frame-origin), [`SPEC-FRAME-ROTATION`](#spec-frame-rotation) |
| [`BKS-SC-FRAME-EXTRUSION`](#bks-sc-frame-extrusion) | Extrusion | [`SPEC-FRAME-EXTRUSION`](#spec-frame-extrusion) |
| [`BKS-SC-FRAME-REUSABLE`](#bks-sc-frame-reusable) | Reusable | [`SPEC-FRAME-REUSABLE`](#spec-frame-reusable), [`SPEC-FRAME-REUSABLE-REFLECTION`](#spec-frame-reusable-reflection) |

{{< /forge-details >}}

