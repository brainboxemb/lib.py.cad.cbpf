---
title: "Hole composition"
sidebar:
  exclude: true
excludeSearch: true
---

Combine placed holes into an ordered group for reuse.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Copy, rotate and place a hole composition

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-hole-composition-order" "Composition order" >}} | Preserve the authored order and original operands; apply the drilling intent only when added to a material receiver. |
| {{< forge-anchor "spec-hole-copy-identity" "Copy identity" >}} | A copied placed intent has fresh independent identities for every operation while retaining order, dimensions and options. |
| {{< forge-anchor "spec-hole-rotation" "Rotation" >}} | Rotate entries and explicit drill directions about the first entry in XYZ order without modifying the original. |
| {{< forge-anchor "spec-hole-parameters" "Parameters" >}} | Retain editable positions, dimensions and options when transforming or applying drilling intent; rotation angles are fixed numeric values. |
| {{< forge-anchor "spec-hole-unsupported" "Unsupported" >}} | Reject unsupported exact-face-attached transformations and composition, inferred-direction composition and rotation, invalid angles and subtraction of a composition. Composed drilling intent is not a native feature-pattern source. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

Qualification: **passed (adopted)**

### Primitives 3D

#### Composition {#primitives3d-hole-compose}

Use + between two freely placed holes or groups to form one reusable group. Holes retain their order, and the first entry is the reference point for subsequent positioning and rotation. The original operands are unchanged.

Use the resulting group with + on a body to drill the holes in order. The group itself does not create material or remove material before application.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
a + b
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | PlacedHole | — | Required | First placed operation; determines pivot.  |
| b | PlacedHole | — | Required | Next placed operation or composition.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/primitives3d.hole-compose/1.json)

#### copy {#primitives3d-hole-copy}

Create an independent copy of a freely placed hole or ordered group of holes. Entry positions, drilling directions and parameter dependencies are retained. The original remains unchanged and each copied hole has its own operation identity.

Apply the copy to a body using + when it is positioned correctly.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.copy()
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/primitives3d.hole-copy/1.json)

#### rotate {#primitives3d-hole-rotate}

Rotate a freely placed hole or group about its first entry. The first entry stays fixed, and other entries and all drilling directions rotate with it. When multiple angles are supplied, the rotations are applied in X, Y and Z order in the owning coordinate system. The original hole or group is unchanged.

Specify either a principal axis and angle or the individual axis angles in degrees. Apply the resulting hole or group to a body using +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; None | — | None | Principal axis in the owning coordinate system.  |
| angle | float &#124; None | — | None | Fixed rotation angle in degrees about axis.  |
| x | float &#124; None | — | None | Fixed rotation angle in degrees about the owning X axis.  |
| y | float &#124; None | — | None | Fixed rotation angle in degrees about the owning Y axis.  |
| z | float &#124; None | — | None | Fixed rotation angle in degrees about the owning Z axis.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/primitives3d.hole-rotate/1.json)

#### at {#primitives3d-hole-placed-at}

Set the first entry of a freely placed hole or group of holes to the specified XYZ coordinates in the owning coordinate system. Other entries retain their positions relative to the first. The original hole or group is unchanged.

The new hole or group does not remove material until it is added to a receiving body with +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.at(x, y, z)
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute X coordinate in mm.  |
| y | Scalar | — | Required | Absolute Y coordinate in mm.  |
| z | Scalar | — | Required | Absolute Z coordinate in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/primitives3d.hole-placed-at/1.json)

#### move {#primitives3d-hole-move}

Move all entries of a freely placed hole or group by the specified X, Y and Z displacements in the owning coordinate system. Relative spacing and drilling directions remain unchanged. The original hole or group is unchanged.

Apply the moved hole or group to a body using +.

**Limitations.** Holes attached to a particular face cannot be copied, repositioned with at or move, rotated or combined. Combining or rotating freely placed holes requires an explicit drilling direction for each hole. Rotation angles must be fixed numbers; dimensions and other hole parameters can remain editable. A group of holes cannot be used as the source of a feature pattern.


```python
placed_hole.move(x=0, y=0, z=0)
```

**Usage**

Position and reuse a pair of holes 10 mm apart.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | 0 | Relative X displacement in mm.  |
| y | Scalar | — | 0 | Relative Y displacement in mm.  |
| z | Scalar | — | 0 | Relative Z displacement in mm.  |

**Returns:** PlacedHole. A positioned hole or group of holes, to apply to a body using +.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/primitives3d.hole-move/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Ordered native {#bks-sc-hole-ordered-native}

Execute ordered native solid.hole operations on the same material receiver with transformed drill directions and editable dependencies, not solid.combine.

Realizes: [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-ROTATION`](#spec-hole-rotation), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters)

{{< /forge-details >}}

## Verification evidence

**8 verification obligations** · 5 functional specifications · 1 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-hole-order-pose" "Order pose" "Frontend unit" "ok" "1 passed" >}}

Inspect composed and repeatedly applied neutral hole history.

**Acceptance criteria**

- Ordered positions and directions match the explicit orthogonal rotation and translation.
- Repeated application creates six distinct authored operation identities.
- The original first entry and direction are unchanged and both named parameters remain present.

Verification ID: `VER-HOLE-ORDER-POSE`

Verifies: [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-ROTATION`](#spec-hole-rotation), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters)

Owner: unit.frontend

Test: **[TEST-HOLE-ORDER-POSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_hole_composition.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_composition.py::test_composed_seat_order_rotation_and_copy | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-mixed-rotation" "Mixed rotation" "Frontend unit" "ok" "1 passed" >}}

Rotate a two-entry intent around a nonzero pivot.

**Acceptance criteria**

- Both resulting entries and directions match independent expected coordinates.
- The original first entry remains unchanged.

Verification ID: `VER-HOLE-MIXED-ROTATION`

Verifies: [`SPEC-HOLE-ROTATION`](#spec-hole-rotation)

Owner: unit.frontend

Test: **[TEST-HOLE-MIXED-ROTATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_hole_composition.py#L65)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_composition.py::test_nonzero_pivot_and_mixed_axis_rotation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-options-application" "Options application" "Frontend unit" "ok" "1 passed" >}}

Apply all four hole option kinds twice.

**Acceptance criteria**

- Eight authored identities are distinct.
- The ordered options equal the original four options repeated twice.

Verification ID: `VER-HOLE-OPTIONS-APPLICATION`

Verifies: [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters)

Owner: unit.frontend

Test: **[TEST-HOLE-OPTIONS-APPLICATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_hole_composition.py#L88)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_composition.py::test_all_hole_options_and_duplicate_application | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-copy-identity" "Copy identity" "Frontend unit" "ok" "2 passed" >}}

Inspect the original and two immediate copies before applying or transforming intent.

**Acceptance criteria**

- Equivalent single and composed neutral IR retains the same receiver and values.
- Every copied authored identity is distinct from the original and the other copy.
- Original identities remain unchanged.

Verification ID: `VER-HOLE-COPY-IDENTITY`

Verifies: [`SPEC-HOLE-COPY-IDENTITY`](#spec-hole-copy-identity)

Owner: unit.frontend

Test: **[TEST-HOLE-COPY-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_hole_copy.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_copy.py::test_copy_renews_every_authored_identity_without_application&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_hole_copy.py::test_copy_renews_every_authored_identity_without_application&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-invalid-intent" "Invalid intent" "Frontend unit" "ok" "1 passed" >}}

Exercise unsupported placed-hole operations.

**Acceptance criteria**

- Each of the eleven currently enumerated operations raises ForgeError.

Verification ID: `VER-HOLE-INVALID-INTENT`

Verifies: [`SPEC-HOLE-UNSUPPORTED`](#spec-hole-unsupported)

Owner: unit.frontend

Test: **[TEST-HOLE-INVALID-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_hole_composition.py#L114)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_composition.py::test_unsupported_intents_fail_explicitly | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-unsupported-pattern" "Unsupported pattern" "Frontend unit" "ok" "4 passed" >}}

Attempt to use a composed drilling intent as a native feature-pattern source.

**Acceptance criteria**

- The unsupported pattern request is rejected explicitly.

Verification ID: `VER-HOLE-UNSUPPORTED-PATTERN`

Verifies: [`SPEC-HOLE-UNSUPPORTED`](#spec-hole-unsupported)

Owner: unit.frontend

Test: **[TEST-HOLE-UNSUPPORTED-PATTERN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_hole_pattern_source.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-hole-native-seats" "Hole native seats" "Forge native" "ok" "1 passed" >}}

Execute four reusable seats on perpendicular arms and reopen the saved model.

**Acceptance criteria**

- Sixteen native hole commands target one receiver with ordered directions and no solid.combine.
- Closed body bounds, independent analytic volume and four cylinder locations match expectations.
- Sixteen observed cylindrical surfaces form four seats, each with the expected head, bore and two relief radii; four countersink cones have a 45 degree half-angle and the independently expected axial apex positions.
- Each radius group and the cones have two X-axis and two Z-axis surfaces at the four independently expected transverse centers; compare coordinates, radii, axis components and angles with absolute tolerance 1e-6 in their corresponding units.
- Geometry remains correct after eight sequential saved parameter changes.

Verification ID: `VER-SC-HOLE-NATIVE-SEATS`

Verifies: [`BKS-SC-HOLE-ORDERED-NATIVE`](#bks-sc-hole-ordered-native)

Owner: integration.forge

Test: **[TEST-SC-HOLE-NATIVE-SEATS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_hole_composition_native.py#L24)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_composition_native.py::test_native_composed_seat_on_orthogonal_arms | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-hole-public-example" "Hole public example" "Forge native" "ok" "1 passed" >}}

Execute the documented reusable pair example.

**Acceptance criteria**

- IR equals the committed expected IR.
- One closed named body has the expected analytic volume and two exact drilling positions.

Verification ID: `VER-SC-HOLE-PUBLIC-EXAMPLE`

Verifies: [`BKS-SC-HOLE-ORDERED-NATIVE`](#bks-sc-hole-ordered-native)

Owner: integration.forge

Test: **[TEST-SC-HOLE-PUBLIC-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_hole_composition_native.py#L116)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_composition_native.py::test_native_hole_composition_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order) | Composition order | — |
| [`SPEC-HOLE-COPY-IDENTITY`](#spec-hole-copy-identity) | Copy identity | — |
| [`SPEC-HOLE-ROTATION`](#spec-hole-rotation) | Rotation | — |
| [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters) | Parameters | — |
| [`SPEC-HOLE-UNSUPPORTED`](#spec-hole-unsupported) | Unsupported | — |
| [`BKS-SC-HOLE-ORDERED-NATIVE`](#bks-sc-hole-ordered-native) | Ordered native | [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-ROTATION`](#spec-hole-rotation), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters) |

{{< /forge-details >}}

