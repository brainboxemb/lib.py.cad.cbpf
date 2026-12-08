---
title: "Box"
sidebar:
  exclude: true
excludeSearch: true
---

Create a rectangular solid with a selectable local origin.

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Simple box

```python
from cbpf import Box

model = Box(60, 40, 10)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-box-geometry" "Geometry" >}} | Create one closed rectangular solid with length along local X, width along local Y and height along local Z; default origin is center.  |
| {{< forge-anchor "spec-box-dimensions" "Dimensions" >}} | Dimensions must be finite and strictly positive. |
| {{< forge-anchor "spec-box-anchor" "Anchor" >}} | The selected bounds datum remains invariant when editable symbolic dimensions change.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0130**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Qualification: **passed (adopted)**

### Primitives 3D

#### Box {#primitives3d-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The default origin is the center; Anchor selects min/mid/max on each axis. Dimensions must be finite and strictly positive. Dimensions may be literal or symbolic with any constructor anchor. The selected bounds datum remains invariant when editable dimensions change; native coordinates preserve the dimension dependencies.


```python
Box(length, width, height, *, anchor=Anchor.CENTER, name=None)
```

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from cbpf import Box

model = Box(60, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | mm | Required | Dimension along X. Finite and positive. |
| width | Scalar | mm | Required | Dimension along Y. Finite and positive. |
| height | Scalar | mm | Required | Dimension along Z. Finite and positive. |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Bounds datum placed at the local origin.  |
| name | str &#124; None | — | None | Optional authored body name.  |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

**Complete examples**

**Simple box**

```python
from cbpf import Box

model = Box(60, 40, 10)
```

**Box with corner origin**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

**Parametric bottom anchor (consumer regression)**

```python
from cbpf import BOTTOM, Box

length_mm = 40.0
width_mm = 30.0
height_mm = 10.0
Box(length_mm, width_mm, height_mm, anchor=BOTTOM)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/primitives3d.box/3.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Placement {#bks-sc-box-placement}

Map the Forge bounds datum to native corner-based placement. Preserve dimension dependencies in the native coordinate expressions. 

Realizes: [`SPEC-BOX-GEOMETRY`](#spec-box-geometry), [`SPEC-BOX-ANCHOR`](#spec-box-anchor)

{{< /forge-details >}}

## Verification evidence

**4 verification obligations** · 3 functional specifications · 1 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-box-native-geometry" "Native geometry" "SolidCraft native" "ok" "1 passed" >}}

Execute neutral BoxIR and independently measure the native body.

**Acceptance criteria**

- Exactly one closed body.
- Volume equals length * width * height.
- Bounds equal half extents around the default origin.

Verification ID: `VER-BOX-NATIVE-GEOMETRY`

Verifies: [`SPEC-BOX-GEOMETRY`](#spec-box-geometry)

Owner: integration.backend.solidcraft

Test: **[TEST-BOX-NATIVE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/backend/solidcraft/test_adapter_box.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_box.py::test_adapter_box_geometry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-box-api-dimensions" "Api dimensions" "Legacy unit" "ok" "48 passed" >}}

Exercise both public Box construction and direct neutral BoxIR construction.

**Acceptance criteria**

- INVALID_DIMENSION for each unsupported dimension input in each axis at both boundaries.

Verification ID: `VER-BOX-API-DIMENSIONS`

Verifies: `primitives3d.box`, [`SPEC-BOX-DIMENSIONS`](#spec-box-dimensions)

Owner: unit.legacy

Test: **[TEST-BOX-API-DIMENSIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_box.py#L34)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_box.py::test_invalid_dimensions&#91;-1-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;-1-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;-1-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;-1-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;-1-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;-1-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;0-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;0-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;0-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;0-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;0-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;0-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;None-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;None-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;None-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;None-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;None-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;None-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;True-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;True-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;True-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;True-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;True-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;True-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;inf-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;inf-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;inf-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;inf-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;inf-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;inf-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;nan-0-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;nan-0-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;nan-1-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;nan-1-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;nan-2-BoxIR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/test_box.py::test_invalid_dimensions&#91;nan-2-Box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-box-anchor-edit" "Box anchor edit" "Legacy native" "ok" "1 passed" >}}

Inspect the native bottom-anchored Box command and measure after independent saved dimension edits.

**Acceptance criteria**

- The selected datum remains fixed under independently varied dimensions.
- The three native dimensions retain their parameter names and the center Z expression depends on height.

Verification ID: `VER-SC-BOX-ANCHOR-EDIT`

Verifies: [`BKS-SC-BOX-PLACEMENT`](#bks-sc-box-placement)

Owner: native.legacy

Test: **[TEST-SC-BOX-ANCHOR-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/native_legacy/test_parametric_placement_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_parametric_placement_native.py::test_unmodified_consumer_bottom_box | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-box-api-intent" "Api intent" "Legacy unit" "ok" "1 passed" >}}

Construct a literal Box and inspect its neutral geometry intent.

**Acceptance criteria**

- The three dimensions are represented as normalized floats.
- The resulting BoxIR is immutable.

Verification ID: `VER-BOX-API-INTENT`

Verifies: `primitives3d.box`

Owner: unit.legacy

Test: **[TEST-BOX-API-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/test_box.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_box.py::test_box_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-BOX-GEOMETRY`](#spec-box-geometry) | Geometry | `REQ-010` |
| [`SPEC-BOX-DIMENSIONS`](#spec-box-dimensions) | Dimensions | — |
| [`SPEC-BOX-ANCHOR`](#spec-box-anchor) | Anchor | `REQ-013` |
| [`BKS-SC-BOX-PLACEMENT`](#bks-sc-box-placement) | Placement | [`SPEC-BOX-GEOMETRY`](#spec-box-geometry), [`SPEC-BOX-ANCHOR`](#spec-box-anchor) |

{{< /forge-details >}}

