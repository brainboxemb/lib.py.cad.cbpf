---
title: "Exploded assembly views"
sidebar:
  exclude: true
excludeSearch: true
---

Define a named exploded presentation of a completed assembly.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Three linked cubes with automatic and manual views

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/execution.json)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-exploded-views" "Final document presentation" >}} | A final assembly can declare unique named automatic or explicit exploded views. Explicit moves target exact unambiguous physical occurrences and express finite world XYZ displacements in mm. Selecting or clearing a view does not change assembly geometry or authored physical placement. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Qualification: **passed (adopted)**

### Components

#### with_exploded_view {#components-with-exploded-view}

Define a view that separates the displayed positions of assembly members without changing their physical placement. Complete the assembly, including copies, before defining its views. Select the assembly carrying the views as the final model. The assembly must contain at least two occurrences.

**Automatic spacing.** Supply a positive scale not exceeding 100, or omit it to use the SolidCraft default.

**Explicit displacements.** Instead of scale, supply a nonempty moves iterable of exact occurrence references paired with XYZ displacements in millimeters. The displacements are measured in world coordinates relative to the physical positions; they are not absolute replacement positions. Each displacement must be finite and nonzero with magnitude less than 10,000,000 mm. Each occurrence may be displaced once per view, with at most 10,000 moves.

Use exact member references or unambiguous ChildReference paths. A shared nested target that identifies more than one physical occurrence is rejected. Do not move the named document root itself. Each view name must be unique.

Use show_exploded(name) to select a defined view or show_assembled() to display the assembled positions.


```python
assembly.with_exploded_view(name, *, scale=None, moves=None)
```

**Usage**

After composing the final assembly, define an automatically spaced view. The complete example below also shows exact per-occurrence moves.

```python
assembly.with_exploded_view("Automatic", scale=1.5)
```

Alternatively, use explicit world XYZ displacements for two exact occurrences from that assembly.

```python
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Unique view name.  |
| scale | float &#124; None | — | None | Positive automatic scale at most 100; omit for the SolidCraft default.  |
| moves | Iterable&#91;tuple&#91;Component &#124; Occurrence &#124; ChildReference, tuple&#91;float, float, float&#93;&#93;&#93; &#124; None | — | None | Occurrence references and fixed nonzero world-coordinate XYZ displacements in mm; use instead of scale.  |

**Returns:** Assembly. The same final assembly.

**Complete examples**

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/components.with-exploded-view/1.json)

#### show_exploded {#components-show-exploded}

Select a previously declared exploded view by its exact name. The final model is displayed with that view's presentation displacements.

The original physical assembly placements are unchanged. Use show_assembled() to return to the assembled presentation without removing the view definitions.


```python
assembly.show_exploded(name)
```

**Usage**

After declaring the named Manual view on the final assembly, select it as the displayed model. Physical placements stay unchanged.

```python
model = assembly.show_exploded("Manual")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Previously declared exploded view name.  |

**Returns:** Assembly. The same final assembly.

**Complete examples**

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/components.show-exploded/1.json)

#### show_assembled {#components-show-assembled}

Select the original physical assembly placement for display. Previously defined exploded views are retained and can be selected again by name.

This changes presentation only; the geometry, occurrence placements and mechanical joints are not changed.


```python
assembly.show_assembled()
```

**Usage**

On an assembly with named exploded views, select the assembled presentation without deleting those views.

```python
model = assembly.show_assembled()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Assembly. The same final assembly.

**Complete examples**

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/components.show-assembled/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native exploded presentation {#bks-sc-exploded-views}

After physical placement and edits, bind exact occurrence IDs to native exploded view creation and selection. Persist native view definitions. Preserve physical transforms; displayed measurements and silhouettes reflect the selected presentation. Whole-assembly STEP and BOM retain physical placements; nested explicit translations use world axes.

Realizes: [`SPEC-EXPLODED-VIEWS`](#spec-exploded-views)

{{< /forge-details >}}

## Verification evidence

**1 verification obligations** · 1 functional specifications · 1 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-exploded-sc-native" "Native view geometry and persistence" "SolidCraft native" "ok" "2 passed" >}}

Execute three linked cubes and a rotated nested frame; inspect views, export and reopen.

**Acceptance criteria**

- Native view IDs and explicit offsets match the authored intent.
- Measured displayed bounds and top-view mask match independent analytic expectations.
- Physical transforms and volume remain unchanged.
- Saved definitions can be selected again after reopen.
- Physical properties, BOM and whole-assembly STEP remain assembled.
- A unique nested occurrence translates along the authored world axis.

Verification ID: `VER-EXPLODED-SC-NATIVE`

Verifies: [`SPEC-EXPLODED-VIEWS`](#spec-exploded-views), [`BKS-SC-EXPLODED-VIEWS`](#bks-sc-exploded-views)

Owner: integration.backend.solidcraft

Test: **[TEST-EXPLODED-SC-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/backend/solidcraft/test_adapter_exploded_view.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_exploded_view.py::test_native_exploded_views | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-EXPLODED-SC-NESTED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/backend/solidcraft/test_adapter_exploded_view.py#L160)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_exploded_view.py::test_native_nested_exploded_view | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-EXPLODED-VIEWS`](#spec-exploded-views) | Final document presentation | — |
| [`BKS-SC-EXPLODED-VIEWS`](#bks-sc-exploded-views) | Native exploded presentation | [`SPEC-EXPLODED-VIEWS`](#spec-exploded-views) |

{{< /forge-details >}}

