---
title: "Positioned and rotated construction planes"
sidebar:
  exclude: true
excludeSearch: true
---

Collect ordered 2D geometry on a plane, datum or native face.

Snapshot **step0125** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Face-attached through cut

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/face_through/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-frame-offset" "Offset" >}} | Signed standard-plane offset follows the right-handed plane normal. Omitting explicit origin and rotation preserves the legacy neutral representation. |
| {{< forge-anchor "spec-frame-origin" "Origin" >}} | An explicit standard-plane origin is an owner-local XYZ length tuple and retains symbolic length dependencies. |
| {{< forge-anchor "spec-frame-rotation" "Rotation" >}} | Fixed finite Euler angles rotate the standard-plane basis about its origin in X, Y, Z order. |
| {{< forge-anchor "spec-frame-validation" "Validation" >}} | Explicit origin and rotation require a standard plane and zero offset. Invalid coordinates and non-finite or boolean angles are rejected. |
| {{< forge-anchor "spec-frame-extrusion" "Extrusion" >}} | Finite extrusion follows the authored sketch frame and retains its origin and depth dependencies after supported saved edits. |
| {{< forge-anchor "spec-frame-limits" "Limits" >}} | Explicit frames do not extend the current supported revolve, loft or path-pattern contracts. Reusable plane rotation and arbitrary public mirroring are separate design work. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0125**

Qualified source: `4b6779ae5f51ab952d2162aa5ef40095ead7f5fc`

Qualification: **passed**

### Sketch

#### Sketch {#sketch-sketch}

Collect ordered 2D geometry on a named plane. Sketch coordinates are local to the selected plane. A cardinal Shape datum supplies a construction frame; Shape.face(Faces.TOP) supplies an actual native support. Face sketch coordinates use the native attachment frame. No implicit modification or Boolean. For finite standard-plane extrusions, the normal-axis cap datums retain the authored scalar extent: XY top/bottom, XZ front/back, YZ right/left. A historical cap remains owned by the original extrusion when a later finite join or cut modifies the exact same material history. It does not select a current outer face. Single unpatterned rectangle, rounded rectangle and circle extrusions also retain exact side extrema. Literal rigid rotation carries the authored cardinal frame with the body. For extrusion-derived unions of supported operands with matching support normals, the current datum uses the exact symbolic outer support of both operands. Arbitrary contour sides, symbolic angular bases and general cut extrema remain unsupported. Entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced. Standard-plane offset follows the right-handed normal (XZ normal is -Y). Explicit origin is an owner-local XYZ length tuple; rotation is a fixed XYZ degree tuple applied X then Y then Z about that origin. Both require a standard plane and zero offset. Explicit frames are supported for sketch and finite extrusion; revolve, loft and path patterns are deferred.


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
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [Reference](../../../api/geometry/#geometry-reference) &#124; Face | — | Plane.XY | Named plane, datum or native face reference.  |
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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/api-examples/sketch.sketch/3.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Create {#bks-sc-frame-create}

Use native sketch.create in component frame with the authored origin and basis directions. Preserve symbolic length expressions in the origin.

Realizes: [`SPEC-FRAME-ORIGIN`](#spec-frame-origin), [`SPEC-FRAME-ROTATION`](#spec-frame-rotation)

#### solidcraft · Extrusion {#bks-sc-frame-extrusion}

Execute an actual oblique extrusion on the native sketch frame without an approximate post-extrusion body move.

Realizes: [`SPEC-FRAME-EXTRUSION`](#spec-frame-extrusion)

{{< /forge-details >}}

## Verification evidence

**6 verification obligations** · 6 functional specifications · 2 backend specifications

Snapshot: **step0125** · Qualification: **passed**

Qualified source: `4b6779ae5f51ab952d2162aa5ef40095ead7f5fc`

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

Test: **[TEST-FRAME-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4b6779ae5f51ab952d2162aa5ef40095ead7f5fc/tests/unit/test_construction_plane.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_construction_plane.py::test_explicit_origin_and_rotation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-legacy-offset" "Legacy offset" "Legacy unit" "ok" "3 passed" >}}

Construct sketches with a negative standard-plane offset on XY, XZ and YZ.

**Acceptance criteria**

- All three origins match independent signed normal expectations.
- Neither explicit origin nor rotation appears in the legacy serialized intent.

Verification ID: `VER-FRAME-LEGACY-OFFSET`

Verifies: [`SPEC-FRAME-OFFSET`](#spec-frame-offset)

Owner: unit.legacy

Test: **[TEST-FRAME-LEGACY-OFFSET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4b6779ae5f51ab952d2162aa5ef40095ead7f5fc/tests/unit/test_construction_plane.py#L44)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_construction_plane.py::test_legacy_negative_offset&#91;XY-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_legacy_negative_offset&#91;XZ-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_legacy_negative_offset&#91;YZ-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-invalid" "Invalid" "Legacy unit" "ok" "6 passed" >}}

Exercise six invalid explicit-frame constructor inputs.

**Acceptance criteria**

- Invalid origin arity, boolean coordinates, non-finite or boolean rotation and nonzero offset combinations raise ForgeError.

Verification ID: `VER-FRAME-INVALID`

Verifies: [`SPEC-FRAME-VALIDATION`](#spec-frame-validation)

Owner: unit.legacy

Test: **[TEST-FRAME-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4b6779ae5f51ab952d2162aa5ef40095ead7f5fc/tests/unit/test_construction_plane.py#L65)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/test_construction_plane.py::test_invalid_explicit_frame&#91;kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |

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

Test: **[TEST-SC-FRAME-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4b6779ae5f51ab952d2162aa5ef40095ead7f5fc/tests/integration/backend/solidcraft/test_construction_plane_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_construction_plane_native.py::test_native_rotated_positioned_sketch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-euler-order" "Euler order" "IR unit" "ok" "3 passed" >}}

Compare a multi-axis explicit frame to independently calculated X-then-Y-then-Z rotation.

**Acceptance criteria**

- Noncommuting rotations produce the expected independent basis vectors.

Verification ID: `VER-FRAME-EULER-ORDER`

Verifies: [`SPEC-FRAME-ROTATION`](#spec-frame-rotation)

Owner: unit.ir

Test: **[TEST-FRAME-EULER-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4b6779ae5f51ab952d2162aa5ef40095ead7f5fc/tests/unit/ir/test_sketch_explicit_frame.py#L26)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_explicit_frame.py::test_explicit_frame_euler_order&#91;xy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/ir/test_sketch_explicit_frame.py::test_explicit_frame_euler_order&#91;xz&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/ir/test_sketch_explicit_frame.py::test_explicit_frame_euler_order&#91;yz&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-frame-support-limits" "Support limits" "Frontend unit" "ok" "10 passed" >}}

Exercise explicit frames on nonstandard supports and unsupported operation combinations.

**Acceptance criteria**

- Explicit frames on face and reference supports are rejected.
- Unsupported revolve, loft and path-pattern combinations are rejected rather than silently changing the frame.

Verification ID: `VER-FRAME-SUPPORT-LIMITS`

Verifies: [`SPEC-FRAME-VALIDATION`](#spec-frame-validation), [`SPEC-FRAME-LIMITS`](#spec-frame-limits)

Owner: unit.frontend

Test: **[TEST-FRAME-SUPPORT-LIMITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4b6779ae5f51ab952d2162aa5ef40095ead7f5fc/tests/unit/frontend/test_construction_plane_limits.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-loft&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-reference&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;origin-revolve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-loft&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-reference&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |
| tests/unit/frontend/test_construction_plane_limits.py::test_explicit_frame_support_limits&#91;rotation-revolve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e602e1baf79c9ec1ddd9d5e3017d6367bef6681/current/step0125/tests/unit.xml) |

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
| [`BKS-SC-FRAME-CREATE`](#bks-sc-frame-create) | Create | [`SPEC-FRAME-ORIGIN`](#spec-frame-origin), [`SPEC-FRAME-ROTATION`](#spec-frame-rotation) |
| [`BKS-SC-FRAME-EXTRUSION`](#bks-sc-frame-extrusion) | Extrusion | [`SPEC-FRAME-EXTRUSION`](#spec-frame-extrusion) |

{{< /forge-details >}}

