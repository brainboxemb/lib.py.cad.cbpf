---
title: "Box"
sidebar:
  exclude: true
excludeSearch: true
---

Create rectangular stock with known length, width and height. Choose the center, a face center, an edge midpoint or a corner as the origin so the model can be placed and resized from a known point.

Snapshot **step0185** · passed (adopted)

[Modeling Guide](../../../modeling-guide/) · [API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Create a rectangular plate

A 60 by 40 mm plate is 10 mm thick and centered at the origin.

```python
from cbpf import Box

model = Box(60, 40, 10)
```

The solid occupies X from -30 to 30, Y from -20 to 20 and Z from -5 to 5 mm.

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-box-geometry" "Rectangular solid" >}} | A standalone Box produces one closed rectangular solid when evaluated successfully. Length, width and height are measured along the local X, Y and Z axes in millimeters. Its six planar faces are perpendicular to those axes in opposing pairs. The default local origin is the center of the solid. |
| {{< forge-anchor "spec-box-dimensions" "Valid dimensions" >}} | Each dimension must initially evaluate to a finite number greater than zero. Literal dimensions must be integers or floating-point numbers, not booleans. Reject an invalid dimension with INVALID_DIMENSION during model definition. |
| {{< forge-anchor "spec-box-anchor-selection" "Select the origin" >}} | An unplaced, unrotated Box supports 27 origin positions by selecting the minimum, midpoint or maximum of the bounds along each axis. The selected point coincides with the local origin. |
| {{< forge-anchor "spec-box-anchor" "Keep the origin fixed during resizing" >}} | When valid dimension parameters change and placement using the constructor anchor remains unchanged, the selected bounds point remains at the same position in the owning coordinate system. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

Qualification: **passed (adopted)**

### Primitives 3D

#### Box {#primitives3d-box}

Create a rectangular solid with length along the local X axis, width along Y and height along Z. All three dimensions must be finite and greater than zero. Dimensions are specified in millimeters.

**Origin.** The default origin is the center of the solid. Use Anchor to place the origin at a face center, edge midpoint or corner instead. For example, Anchor.BOTTOM places the origin at the center of the bottom face.

**Resizing.** Each dimension can be a number or a parameter expression. When dimensions change and the placement remains unchanged, the selected point on the bounding box stays at the same position in the owning coordinate system.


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
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the bounding box placed at the local origin.  |
| name | str &#124; None | — | None | Optional name of the body.  |

**Returns:** Shape. A solid Shape. Geometry is generated when the model is evaluated.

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

**Resize a box from its bottom face**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/primitives3d.box/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/primitives3d.box/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/primitives3d.box/3.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Box placement using a corner {#bks-sc-box-literal-placement}

For literal dimensions and a literal resolved center, supply the minimum XYZ corner to the SolidCraft solid.box command. Subtract half of each dimension from the corresponding center coordinate.

Realizes: [`SPEC-BOX-GEOMETRY`](#spec-box-geometry), [`SPEC-BOX-ANCHOR-SELECTION`](#spec-box-anchor-selection)

#### solidcraft · Box placement using parameter expressions {#bks-sc-box-placement}

When a dimension or resolved center coordinate is symbolic, use the center representation of the SolidCraft solid.box command. Preserve dimension and center dependencies as parameter expressions.

Realizes: [`SPEC-BOX-GEOMETRY`](#spec-box-geometry), [`SPEC-BOX-ANCHOR`](#spec-box-anchor)

{{< /forge-details >}}

## Verification evidence

**7 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0185** · Qualification: **passed (adopted)**

Qualified source: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-box-native-geometry" "Closed solid, bounds, volume and planar faces" "SolidCraft native" "ok" "1 passed" >}}

Evaluate neutral BoxIR(60, 40, 10) and measure the SolidCraft model.

**Acceptance criteria**

- Exactly one closed body is created and measured without simulation.
- Minimum bounds are (-30, -20, -5) mm and maximum bounds are (30, 20, 5) mm.
- Volume is 24000 mm³.
- Six planar faces have the opposing X, Y and Z normals; their centroids are at the corresponding bounds face centers.
- The opposing X, Y and Z face pairs have areas 400, 600 and 2400 mm² per face, respectively.

Verification ID: `VER-BOX-NATIVE-GEOMETRY`

Verifies: [`SPEC-BOX-GEOMETRY`](#spec-box-geometry)

Owner: integration.backend.solidcraft

Test: **[TEST-BOX-NATIVE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_box.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_box.py::test_adapter_box_geometry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-box-api-dimensions" "Reject invalid public dimensions" "Frontend unit" "ok" "30 passed" >}}

Construct Box with one invalid literal or initially invalid parameter at a time in each dimension.

**Acceptance criteria**

- Reject True, the string "10", None, zero, -1, NaN, infinity and 10 raised to the power of 1000.
- Reject a size parameter initially equal to zero or -1.
- Each of the 30 cases raises ForgeError with code INVALID_DIMENSION during model_definition.

Verification ID: `VER-BOX-API-DIMENSIONS`

Verifies: `primitives3d.box`, [`SPEC-BOX-DIMENSIONS`](#spec-box-dimensions)

Owner: unit.frontend

Test: **[TEST-BOX-API-DIMENSIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_box.py#L43)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;-1-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;-1-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;-1-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;0-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;0-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;0-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;10-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;10-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;10-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;None-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;None-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;None-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;True-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;True-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;True-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;inf-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;inf-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;inf-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;nan-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;nan-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;nan-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;symbolic-negative-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;symbolic-negative-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;symbolic-negative-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;symbolic-zero-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;symbolic-zero-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_box.py::test_invalid_dimensions&#91;symbolic-zero-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-box-ir-dimensions" "Reject invalid direct IR dimensions" "IR unit" "ok" "30 passed" >}}

Construct BoxIR directly with one invalid literal or initially invalid ParameterIR at a time in each dimension.

**Acceptance criteria**

- Reject True, the string "10", None, zero, -1, NaN, infinity and 10 raised to the power of 1000.
- Reject a size parameter initially equal to zero or -1.
- Each of the 30 cases raises ForgeError with code INVALID_DIMENSION during model_definition.

Verification ID: `VER-BOX-IR-DIMENSIONS`

Verifies: [`SPEC-BOX-DIMENSIONS`](#spec-box-dimensions)

Owner: unit.ir

Test: **[TEST-BOX-IR-DIMENSIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/ir/test_box_dimensions.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;-1-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;-1-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;-1-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;0-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;0-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;0-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;10-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;10-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;10-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;None-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;None-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;None-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;True-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;True-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;True-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;inf-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;inf-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;inf-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;nan-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;nan-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;nan-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;symbolic-negative-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;symbolic-negative-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;symbolic-negative-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;symbolic-zero-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;symbolic-zero-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_box_dimensions.py::test_invalid_dimensions&#91;symbolic-zero-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-box-anchor-selection" "All 27 origin positions" "Frontend unit" "ok" "1 passed" >}}

Resolve the constructor anchors of an unplaced 60 by 40 by 10 mm Box.

**Acceptance criteria**

- The anchor vectors cover every combination of -1, 0 and 1 along X, Y and Z.
- For vector (a, b, c), the Box center equals (-30a, -20b, -5c) mm.

Verification ID: `VER-BOX-ANCHOR-SELECTION`

Verifies: [`SPEC-BOX-ANCHOR-SELECTION`](#spec-box-anchor-selection)

Owner: unit.frontend

Test: **[TEST-BOX-ANCHOR-SELECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_anchors.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_anchors.py::test_all_named_anchors_and_compositions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-box-literal-placement" "Centered Box command" "Backend unit" "ok" "2 passed" >}}

Translate centered BoxIR with dimensions (60, 40, 10) and (7, 3, 5) mm.

**Acceptance criteria**

- Exactly one BoxCommand is produced with the respective dimensions and corners (-30, -20, -5) and (-3.5, -1.5, -2.5) mm.
- Model and standalone shape translation produce the same command plan.

Verification ID: `VER-SC-BOX-LITERAL-PLACEMENT`

Verifies: [`BKS-SC-BOX-LITERAL-PLACEMENT`](#bks-sc-box-literal-placement)

Owner: unit.backend

Test: **[TEST-SC-BOX-LITERAL-PLACEMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/backend/solidcraft/test_translation.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_translation.py::test_box_translation&#91;dimensions0-corner0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_translation.py::test_box_translation&#91;dimensions1-corner1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-box-anchor-edit" "Resize a saved bottom-anchored Box" "Legacy native" "ok" "1 passed" >}}

Create, save and reopen the parameterized 40 by 30 by 10 mm bottom-anchored Box; then edit length, width and height in order.

**Acceptance criteria**

- The three dimension names are retained in the SolidCraft command; center X and Y are zero and center Z depends on height_mm.
- Initially the bounds are (-20, -15, 0) to (20, 15, 10) mm and volume is 12000 mm³.
- After edits to 50, 36 and 14 mm respectively, the measured volumes are 15000, 18000 and 25200 mm³, and the respective bounds are (-25, -15, 0) to (25, 15, 10), (-25, -18, 0) to (25, 18, 10), and (-25, -18, 0) to (25, 18, 14) mm.
- Each edit reports no errors and at least one recomputation; the three parameter names remain available.

Verification ID: `VER-SC-BOX-ANCHOR-EDIT`

Verifies: [`BKS-SC-BOX-PLACEMENT`](#bks-sc-box-placement), [`SPEC-BOX-ANCHOR`](#spec-box-anchor)

Owner: native.legacy

Test: **[TEST-SC-BOX-ANCHOR-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/native_legacy/test_parametric_placement_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_parametric_placement_native.py::test_unmodified_consumer_bottom_box | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-box-api-intent" "Literal model intent" "Frontend unit" "ok" "1 passed" >}}

Construct Box(60, 40, 10) and inspect the resulting BoxIR.

**Acceptance criteria**

- The three dimensions equal 60.0, 40.0 and 10.0 and are floats.
- The BoxIR cannot be modified.

Verification ID: `VER-BOX-API-INTENT`

Verifies: `primitives3d.box`

Owner: unit.frontend

Test: **[TEST-BOX-API-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_box.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_box.py::test_box_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-BOX-GEOMETRY`](#spec-box-geometry) | Rectangular solid | — |
| [`SPEC-BOX-DIMENSIONS`](#spec-box-dimensions) | Valid dimensions | — |
| [`SPEC-BOX-ANCHOR-SELECTION`](#spec-box-anchor-selection) | Select the origin | — |
| [`SPEC-BOX-ANCHOR`](#spec-box-anchor) | Keep the origin fixed during resizing | — |
| [`BKS-SC-BOX-LITERAL-PLACEMENT`](#bks-sc-box-literal-placement) | Box placement using a corner | [`SPEC-BOX-GEOMETRY`](#spec-box-geometry), [`SPEC-BOX-ANCHOR-SELECTION`](#spec-box-anchor-selection) |
| [`BKS-SC-BOX-PLACEMENT`](#bks-sc-box-placement) | Box placement using parameter expressions | [`SPEC-BOX-GEOMETRY`](#spec-box-geometry), [`SPEC-BOX-ANCHOR`](#spec-box-anchor) |

{{< /forge-details >}}

