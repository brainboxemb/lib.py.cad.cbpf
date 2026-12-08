---
title: "Hole composition"
sidebar:
  exclude: true
excludeSearch: true
---

Compose two placed holes into an ordered, reusable drilling intent.

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Copy, rotate and place a hole composition

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/preview.png)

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

Snapshot: **step0130**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Qualification: **passed (adopted)**

### Primitives 3D

#### Composition {#primitives3d-hole-compose}

Compose two placed holes into an ordered, reusable drilling intent. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
a + b
```

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | PlacedHole | — | Required | First placed operation; determines pivot.  |
| b | PlacedHole | — | Required | Next placed operation or composition.  |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.hole-compose/1.json)

#### copy {#primitives3d-hole-copy}

Copy the complete ordered drilling intent with independent operation identities. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.copy()
```

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.hole-copy/1.json)

#### rotate {#primitives3d-hole-rotate}

Rotate all entries and drill directions about the first entry in XYZ order. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)
```

**Usage**

Author one reusable pair.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; None | — | None | Principal owner axis.  |
| angle | float &#124; None | — | None | Fixed degrees with axis.  |
| x | float &#124; None | — | None | Fixed degrees around owner X.  |
| y | float &#124; None | — | None | Fixed degrees around owner Y.  |
| z | float &#124; None | — | None | Fixed degrees around owner Z.  |

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.hole-rotate/1.json)

#### at {#primitives3d-hole-placed-at}

Place the first entry at an absolute owner-coordinate point. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.at(x, y, z)
```

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.hole-placed-at/1.json)

#### move {#primitives3d-hole-move}

Translate all entry points relatively without changing drill directions. The original is unchanged. The result remains unapplied until added to a receiver Shape. Composition and rotation require explicit directions; exact face-attached holes cannot be copied, transformed or composed. Rotation uses fixed numeric angles only; symbolic lengths and hole options remain editable. A composed intent is not a native feature-pattern source.


```python
placed_hole.move(x=0, y=0, z=0)
```

**Usage**

Author one reusable pair.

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

**Returns:** PlacedHole. Independent immutable placed drilling intent with preserved operation order.

**Complete examples**

**Copy, rotate and place a hole composition**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/hole_composition/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.hole-move/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Ordered native {#bks-sc-hole-ordered-native}

Execute ordered native solid.hole operations on the same material receiver with transformed drill directions and editable dependencies, not solid.combine.

Realizes: [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-ROTATION`](#spec-hole-rotation), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters)

{{< /forge-details >}}

## Verification evidence

**8 verification obligations** · 5 functional specifications · 1 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-hole-order-pose" "Order pose" "Legacy unit" "ok" "1 passed" >}}

Inspect composed and repeatedly applied neutral hole history.

**Acceptance criteria**

- Ordered positions and directions match the explicit orthogonal rotation and translation.
- Repeated application creates six distinct authored operation identities.
- The original first entry and direction are unchanged and both named parameters remain present.

Verification ID: `VER-HOLE-ORDER-POSE`

Verifies: [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-ROTATION`](#spec-hole-rotation), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters)

Owner: unit.legacy

Test: **[TEST-HOLE-ORDER-POSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_hole_composition.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_hole_composition.py::test_composed_seat_order_rotation_and_copy | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-mixed-rotation" "Mixed rotation" "Legacy unit" "ok" "1 passed" >}}

Rotate a two-entry intent around a nonzero pivot.

**Acceptance criteria**

- Both resulting entries and directions match independent expected coordinates.
- The original first entry remains unchanged.

Verification ID: `VER-HOLE-MIXED-ROTATION`

Verifies: [`SPEC-HOLE-ROTATION`](#spec-hole-rotation)

Owner: unit.legacy

Test: **[TEST-HOLE-MIXED-ROTATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_hole_composition.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_hole_composition.py::test_nonzero_pivot_and_mixed_axis_rotation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-options-application" "Options application" "Legacy unit" "ok" "1 passed" >}}

Apply all four hole option kinds twice.

**Acceptance criteria**

- Eight authored identities are distinct.
- The ordered options equal the original four options repeated twice.

Verification ID: `VER-HOLE-OPTIONS-APPLICATION`

Verifies: [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters)

Owner: unit.legacy

Test: **[TEST-HOLE-OPTIONS-APPLICATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_hole_composition.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_hole_composition.py::test_all_hole_options_and_duplicate_application | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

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

Test: **[TEST-HOLE-COPY-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_hole_copy.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_copy.py::test_copy_renews_every_authored_identity_without_application&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_hole_copy.py::test_copy_renews_every_authored_identity_without_application&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-invalid-intent" "Invalid intent" "Legacy unit" "ok" "1 passed" >}}

Exercise unsupported placed-hole operations.

**Acceptance criteria**

- Each of the eleven currently enumerated operations raises ForgeError.

Verification ID: `VER-HOLE-INVALID-INTENT`

Verifies: [`SPEC-HOLE-UNSUPPORTED`](#spec-hole-unsupported)

Owner: unit.legacy

Test: **[TEST-HOLE-INVALID-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_hole_composition.py#L94)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_hole_composition.py::test_unsupported_intents_fail_explicitly | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-hole-unsupported-pattern" "Unsupported pattern" "Frontend unit" "ok" "4 passed" >}}

Attempt to use a composed drilling intent as a native feature-pattern source.

**Acceptance criteria**

- The unsupported pattern request is rejected explicitly.

Verification ID: `VER-HOLE-UNSUPPORTED-PATTERN`

Verifies: [`SPEC-HOLE-UNSUPPORTED`](#spec-hole-unsupported)

Owner: unit.frontend

Test: **[TEST-HOLE-UNSUPPORTED-PATTERN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_hole_pattern_source.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_hole_pattern_source.py::test_composed_hole_is_not_a_native_pattern_source&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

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

Test: **[TEST-SC-HOLE-NATIVE-SEATS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_hole_composition_native.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_composition_native.py::test_native_composed_seat_on_orthogonal_arms | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-hole-public-example" "Hole public example" "Forge native" "ok" "1 passed" >}}

Execute the documented reusable pair example.

**Acceptance criteria**

- IR equals the committed expected IR.
- One closed named body has the expected analytic volume and two exact drilling positions.

Verification ID: `VER-SC-HOLE-PUBLIC-EXAMPLE`

Verifies: [`BKS-SC-HOLE-ORDERED-NATIVE`](#bks-sc-hole-ordered-native)

Owner: integration.forge

Test: **[TEST-SC-HOLE-PUBLIC-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_hole_composition_native.py#L113)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_composition_native.py::test_native_hole_composition_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order) | Composition order | `REQ-014` |
| [`SPEC-HOLE-COPY-IDENTITY`](#spec-hole-copy-identity) | Copy identity | `REQ-014` |
| [`SPEC-HOLE-ROTATION`](#spec-hole-rotation) | Rotation | `REQ-010` |
| [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters) | Parameters | `REQ-013` |
| [`SPEC-HOLE-UNSUPPORTED`](#spec-hole-unsupported) | Unsupported | — |
| [`BKS-SC-HOLE-ORDERED-NATIVE`](#bks-sc-hole-ordered-native) | Ordered native | [`SPEC-HOLE-COMPOSITION-ORDER`](#spec-hole-composition-order), [`SPEC-HOLE-ROTATION`](#spec-hole-rotation), [`SPEC-HOLE-PARAMETERS`](#spec-hole-parameters) |

{{< /forge-details >}}

