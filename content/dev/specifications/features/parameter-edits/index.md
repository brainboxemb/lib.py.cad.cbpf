---
title: "Post-construction parameter changes"
sidebar:
  exclude: true
excludeSearch: true
---

Change existing model parameters after geometry is created.

Snapshot **step0185** · passed (stale)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Post-construction length

```python
from cbpf import Box

length_mm = 250
width_mm = 27
model = Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/execution.json)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-param-set" "Author final-model parameter edits" >}} | Declare a valid initial model and ordered atomic parameter edit batches on its completed final body or component using set. Preserve original parameter identities, units, symbolic dependencies and construction values. Publish eligible inputs used only by the edit. Reject invalid, unrelated, derived or cyclic changes before execution.  |
| {{< forge-anchor "spec-param-set-result" "Preserve native history and fail safely" >}} | Apply edits to the same native design after construction, before output. Preserve native editability after save and reopen. Report rebuild errors without successful output. Verified rollback, combined configuration rows and child-specific edit targeting are not qualified in this slice.  |
| {{< forge-anchor "spec-param-set-switch" "Switch one optional applied cut before rebuilding" >}} | Select a nominally present applied cut by its exact operand on a final ordinary solid and a threshold in an existing editable input's declared unit. Preserve the cut identity and complementary below/at-or-above behavior in the native design. Install rules before any final model.set edit.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Qualification: **passed (stale)**

### Shape3D

#### set {#shape3d-set}

Specify new values for existing named parameters as keyword arguments. The changes are applied as one batch to the completed model after its geometry has been constructed.

Numeric values use the declared unit of the parameter. Expressions retain their relationships to other parameters. The original construction values remain intact; the edits are stored as final model changes.

This method returns the same completed model. It does not rerun the Python source.


```python
shape.set(**changes)
```

**Usage**

Construct at 250 mm and then change the existing input parameter.

```python
from cbpf import Box

length_mm = 250
model = Box(length_mm, 27, 4)
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Parameter names and their new values or expressions.  |

**Returns:** Shape3D. The same completed model.

**Complete examples**

**Post-construction length**

```python
from cbpf import Box

length_mm = 250
width_mm = 27
model = Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_literal/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/shape3d.set/1.json)

### Components

#### set {#components-set}

Specify new values for existing named parameters as keyword arguments. The changes are applied as one batch to the completed model after its geometry has been constructed.

Numeric values use the declared parameter units. Expressions retain their relationships to other parameters. The original construction values remain intact. This method returns the same completed model and does not rerun Python.


```python
component.set(**changes)
```

**Usage**

Construct at 250 mm and then change the existing input parameter.

```python
from cbpf import Box, Component

length_mm = 250
with Component("Rail") as model:
    Box(length_mm, 27, 4)
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Named numeric or symbolic parameter values.  |

**Returns:** Component. The same completed model.

**Complete examples**

**Post-construction length**

```python
from cbpf import Box, Component

length_mm = 250
width_mm = 27
with Component("Rail") as model:
    Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/model_set_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/components.set/1.json)

### Shape3D

#### feature_suppress_when {#shape3d-feature-suppress-when}

Use this method to switch a cut off automatically when a dimension becomes too small for it. Pass the original cutter or placed Hole that was already applied to the body; no explicit feature name or Feature context is required.

**Threshold.** Below the threshold the cut is suppressed. At or above it the same cut is restored. The threshold uses the editable input's declared unit. Keep pattern counts positive.

**Ordinary solids.** The cut must be the final direct operation and must be active in the nominal design.

**Sheet metal.** A full-depth cut in XY on the flat sheet may precede folds. Declare the switch on the completed sheet, including a sheet defined inside a reusable component. If the cut is initially absent at the requested length, it is stored in the suppressed state. Each independent sheet definition may declare one automatic switch; linked occurrences share that definition.

**Input dimension.** Use an editable input parameter. Derived expressions depending on parameters cannot drive the switch. For sheet metal only, a fixed numeric length or a parameter-free length expression can select the nominal state without creating an editable parameter or a switching rule. The threshold for such a fixed length is in millimeters.

**Model updates.** For editable inputs, SolidCraft stores complementary switching rules and a nominal configuration row. Editing the input updates the cut without rerunning Python. When used with set, the final parameter change occurs after the rules are installed. Combining automatic switches with manual configurations is not yet supported.


```python
shape.feature_suppress_when(source, parameter, *, below)
```

**Usage**

Construct with the cut present, then set the length below its threshold.

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

Variable-length mounting rail: construct at 250 mm, then set the final length to 50 mm. The three independent patterns grow from the same fixed start. Count includes the seed; the transverse cut is disabled below 91.7 mm rather than using a zero count. The first complete round hole needs 18.75 mm, and the first longitudinal slot needs 42.5 mm. This example covers the flat web over 50–2000 mm, not the folded assembly. Keep a positive transverse sketch count while its applied cut is suppressed. At exactly the cut threshold the opening may touch the boundary; use clearance if an enclosed opening is required.

```python
from cbpf import (
    Anchor,
    Axis,
    Box,
    Circle2D,
    Faces,
    Sketch,
    SlotOverall2D,
    cadmath,
    num,
)

length_mm = 250

ROUND_PITCH_MM = 50
REPEAT_PITCH_MM = 100
TRANSVERSE_END_MM = 91.7

round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.max(
    1, cadmath.floor((length_mm - TRANSVERSE_END_MM) / REPEAT_PITCH_MM) + 1
)

rail = Box(27, length_mm, 1.25, anchor=Anchor.FRONT_BOTTOM)
with Sketch("Rail openings", plane=rail.face(Faces.TOP)) as openings:
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = SlotOverall2D((0, 32.5), (0, 42.5), 6.4)
    openings.linear_pattern(
        round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y
    )
    openings.linear_pattern(
        longitudinal_slot,
        count=longitudinal_count,
        spacing=REPEAT_PITCH_MM,
        direction=Axis.Y,
    )
rail = rail - openings.extrude(through_all=True)

# The sketch has at least one source; the physical cut is optional.
with Sketch("Transverse openings", plane=rail.face(Faces.TOP)) as transverse:
    slot = SlotOverall2D((-7.5, 87.5), (7.5, 87.5), 8.4)
    transverse.linear_pattern(
        slot, count=transverse_count, spacing=REPEAT_PITCH_MM, direction=Axis.Y
    )
tool = transverse.extrude(through_all=True)
model = rail - tool

model.feature_suppress_when(tool, length_mm, below=num(TRANSVERSE_END_MM))
model.set(length_mm=50)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole | — | Required | Original cutter or placed hole previously applied to the body.  |
| parameter | Scalar | — | Required | Editable input parameter or a fixed sheet length.  |
| below | float | — | Required | Threshold in the editable input's declared unit, or mm for fixed lengths.  |

**Returns:** Shape3D. The same final body.

**Complete examples**

**Optional cut**

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/optional_cut_set/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/optional_cut_set/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/optional_cut_set/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/shape3d.feature-suppress-when/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Apply ordered native parameter edit batches {#bks-sc-param-set}

Declare original parameters before geometry. Translate each set batch to one parameters.change changes map with declared units and live symbolic expression references. Require exact observed changed values and no native rebuild errors; invalidate the session if an edit fails. No Python replay or replacement geometry. 

Realizes: [`SPEC-PARAM-SET`](#spec-param-set), [`SPEC-PARAM-SET-RESULT`](#spec-param-set-result)

#### solidcraft · Install native automatic cut suppression {#bks-sc-param-set-switch}

Use one nominal configuration row and complementary native parameter rules on the exact observed cut before applying final parameter edits. Verify the actual rule payload, feature identity and saved behavior. 

Realizes: [`SPEC-PARAM-SET-SWITCH`](#spec-param-set-switch)

{{< /forge-details >}}

## Verification evidence

**8 verification obligations** · 3 functional specifications · 2 backend specifications

Snapshot: **step0185** · Qualification: **passed (stale)**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-param-set-source" "Compile final parameter edits and exact dependencies" "Source integration" "ok" "6 passed" >}}

Compile implicit and explicit inputs, RHS-only input and completed component.

**Acceptance criteria**

- Original declarations and geometry retain the initial values.
- Ordered edit intent preserves typed expressions and the additional driver input.

Verification ID: `VER-PARAM-SET-SOURCE`

Verifies: [`SPEC-PARAM-SET`](#spec-param-set), `shape3d.set`, `components.set`

Owner: integration.source

Test: **[TEST-PARAM-SET-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_model_set_keeps_original_input&#91;250&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_model_set_keeps_original_input&#91;Parameter('length_mm', 250)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-PARAM-SET-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L39)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_model_set_publishes_rhs_only_input | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-PARAM-SET-INLINE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_model_set_inline_explicit_driver | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-PARAM-SET-COMPONENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L107)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_model_set_on_completed_component | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-PARAM-SET-FACTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L126)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_model_set_on_decorated_component_root | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-ir" "Resolve units and atomic expressions" "Backend unit" "ok" "2 passed" >}}

Resolve neutral edit batches and translate the exact SolidCraft command payloads.

**Acceptance criteria**

- Numeric edits use the declared display unit.
- Simultaneous changes are evaluated as one final graph and preserve symbolic references.

Verification ID: `VER-PARAM-SET-IR`

Verifies: [`SPEC-PARAM-SET`](#spec-param-set), [`BKS-SC-PARAM-SET`](#bks-sc-param-set)

Owner: unit.backend

Test: **[TEST-PARAM-SET-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_parameter_edits.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_parameter_edits.py::test_parameter_edits_keep_units_and_batch_expressions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PARAM-SET-UNIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_parameter_edits.py#L39)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_parameter_edits.py::test_numeric_edit_uses_declared_display_unit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-cycle" "Reject a cyclic final parameter graph" "IR unit" "ok" "1 passed" >}}

Construct a ModelIR containing two edits that make independent parameters depend on each other.

**Acceptance criteria**

- A mutually dependent final batch is rejected as cyclic before execution.

Verification ID: `VER-PARAM-SET-CYCLE`

Verifies: [`SPEC-PARAM-SET`](#spec-param-set)

Owner: unit.ir

Test: **[TEST-PARAM-SET-CYCLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/ir/test_parameter_edit_cycle.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_parameter_edit_cycle.py::test_cyclic_batch_rejected_before_backend | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-invalid" "Reject invalid parameter edits" "Source integration" "ok" "8 passed" >}}

Compile invalid edit targets, units, cycles and geometry after set.

**Acceptance criteria**

- Invalid intent fails with a structured diagnostic before native execution.

Verification ID: `VER-PARAM-SET-INVALID`

Verifies: [`SPEC-PARAM-SET`](#spec-param-set)

Owner: integration.source

Test: **[TEST-PARAM-SET-FOREIGN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L87)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_model_set_rejects_foreign_driver | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-PARAM-SET-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L163)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set()-INVALID_PARAMETER_EDIT&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set(derived_mm=50)-INVALID_PARAMETER_EDIT&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set(length_mm=50)\nmodel = model - Box(2, 2, 2)-INVALID_PARAMETER_EDIT&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set(length_mm=True)-INVALID_SCALAR&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set(length_mm=angle_deg)-PARAMETER_UNIT_MISMATCH&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set(length_mm=length_mm + 1)-INVALID_PARAMETER_EDIT&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_model_set&#91;model.set(unknown_mm=50)-INVALID_PARAMETER_EDIT&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-sc-native" "Verify final native parameter values and saved geometry" "SolidCraft native" "ok" "4 passed" >}}

Execute direct neutral body and component edit batches, save and reopen, edit native input again.

**Acceptance criteria**

- One native Box construction precedes one parameter change batch.
- Independent measured closed-body bounds and volume agree at 50 and 80 mm.
- Native parameter identities and symbolic driver relation survive saved reopen.
- An atomic mixed-unit dependency batch preserves canonical values and display units, and a later driver edit updates both measured dimensions.

Verification ID: `VER-PARAM-SET-SC-NATIVE`

Verifies: [`SPEC-PARAM-SET-RESULT`](#spec-param-set-result), [`BKS-SC-PARAM-SET`](#bks-sc-param-set)

Owner: integration.backend.solidcraft

Test: **[TEST-PARAM-SET-SC-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_parameter_edits.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_parameter_edits.py::test_adapter_parameter_edit_save_reopen&#91;component&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_parameter_edits.py::test_adapter_parameter_edit_save_reopen&#91;literal&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_parameter_edits.py::test_adapter_parameter_edit_save_reopen&#91;symbolic&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-PARAM-SET-SC-MIXED-UNITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_parameter_edits.py#L72)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_parameter_edits.py::test_mixed_unit_parameter_batch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-sc-failure" "Invalidate failed native edit session" "SolidCraft native" "ok" "1 passed" >}}

Attempt a zero-length edit on initially valid stock.

**Acceptance criteria**

- Native failure yields no successful result, measurement or saved artifact.

Verification ID: `VER-PARAM-SET-SC-FAILURE`

Verifies: [`SPEC-PARAM-SET-RESULT`](#spec-param-set-result), [`BKS-SC-PARAM-SET`](#bks-sc-param-set)

Owner: integration.backend.solidcraft

Test: **[TEST-PARAM-SET-SC-FAILURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_parameter_edits.py#L117)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_parameter_edits.py::test_failed_parameter_edit_invalidates_output | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-switch" "Save and reopen a model with an automatic cut switch" "Forge native" "ok" "2 passed" >}}

Execute the public optional cutter and placed Hole, then edit the reopened native parameter.

**Acceptance criteria**

- Initial final size has no cut, with the original native feature suppressed.
- Ordinary saved edits restore and suppress the same feature with independent volume and bounds.

Verification ID: `VER-PARAM-SET-SWITCH`

Verifies: [`SPEC-PARAM-SET-SWITCH`](#spec-param-set-switch), [`BKS-SC-PARAM-SET-SWITCH`](#bks-sc-param-set-switch), `shape3d.feature-suppress-when`

Owner: integration.forge

Test: **[TEST-PARAM-SET-SWITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_configuration_native.py#L398)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_public_optional_cut_set&#91;cutter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_configuration_native.py::test_public_optional_cut_set&#91;hole&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-param-set-switch-invalid" "Reject unrelated or invalid suppression conditions" "Source integration" "ok" "6 passed" >}}

Compile unrelated inputs, initially inactive and boolean thresholds, and unapplied, joined or nonfinal sources.

**Acceptance criteria**

- Invalid switches are rejected before any native operation.

Verification ID: `VER-PARAM-SET-SWITCH-INVALID`

Verifies: [`SPEC-PARAM-SET-SWITCH`](#spec-param-set-switch)

Owner: integration.source

Test: **[TEST-PARAM-SET-SWITCH-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L187)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_invalid_suppression_switch&#91;length_mm-300&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_suppression_switch&#91;length_mm-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_invalid_suppression_switch&#91;other_mm-60&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

Test: **[TEST-PARAM-SET-SWITCH-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/source/test_model_set.py#L215)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_model_set.py::test_optional_cut_requires_exact_final_application&#91;model = body + cutter-cutter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_optional_cut_requires_exact_final_application&#91;model = body - cutter - Cylinder(d=3, h=20).move(x=10)-cutter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |
| tests/integration/source/test_model_set.py::test_optional_cut_requires_exact_final_application&#91;model = body - cutter-Cylinder(d=5, h=20)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-PARAM-SET`](#spec-param-set) | Author final-model parameter edits | — |
| [`SPEC-PARAM-SET-RESULT`](#spec-param-set-result) | Preserve native history and fail safely | — |
| [`SPEC-PARAM-SET-SWITCH`](#spec-param-set-switch) | Switch one optional applied cut before rebuilding | — |
| [`BKS-SC-PARAM-SET`](#bks-sc-param-set) | Apply ordered native parameter edit batches | [`SPEC-PARAM-SET`](#spec-param-set), [`SPEC-PARAM-SET-RESULT`](#spec-param-set-result) |
| [`BKS-SC-PARAM-SET-SWITCH`](#bks-sc-param-set-switch) | Install native automatic cut suppression | [`SPEC-PARAM-SET-SWITCH`](#spec-param-set-switch) |

{{< /forge-details >}}

