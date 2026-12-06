---
title: "Native sheet creation"
---

Create native sheet material from one closed blank.

Snapshot **step0104** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Editable sheet blank

```python
from forge import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_blank/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_blank/verification.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_blank/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-sheet-blank" "Blank" >}} | Consume one completed standalone closed XY sketch as a sheet blank. The thickness and default inside radius are positive length expressions; the K-factor is a unitless expression strictly between zero and one.  |
| {{< forge-anchor "spec-sheet-contour" "Contour" >}} | Author one open connected chain with straight segments and tangent arcs after a straight segment. A tangent arc endpoint is fixed numeric. Create a contour flange along the completed chain with positive distance, explicit rule and optional flip or reverse. Do not close the chain or replace the sheet with an ordinary solid extrusion.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0104**

Qualified source: `b18e01874f5c72f2338a298a06df5a666cf105ed`

Qualification: **passed**

### Features

#### sheet_metal {#features-sheet-metal}

Create a sheet body with its explicit native sheet rule, not an ordinary solid extrusion. The first parity slice requires a completed standalone unrotated and unshifted XY Sketch with one closed profile, no patterns, and one standalone sheet root. Thickness and bend radius are positive lengths; K-factor is a unitless ratio strictly between zero and one. Rule dimensions preserve editable parameters. Fold and other continuation features are separate capabilities.


```python
sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')
```

**Usage**

Create a rectangular sheet blank.

```python
from forge import Rectangle2D, Sketch

thickness_mm = 2
with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |

**Returns:** Shape. The authored sheet blank.

**Complete examples**

**Editable sheet blank**

```python
from forge import Rectangle2D, Sketch

thickness_mm = 2

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)

model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2, k_factor=0.44)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_blank/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_blank/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_blank/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/api-examples/features.sheet-metal/1.json)

### Sketch

#### chain {#sketch-chain}

Only one standalone unmixed sketch chain; no explicit origin or rotation. Start inside the Sketch context.


```python
sketch.chain(*, start)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Initial local XY point in mm.  |

**Returns:** SketchChain. The authored SketchChain result.

**Complete examples**

**Contour flange**

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/api-examples/sketch.chain/1.json)

#### line_to {#sketch-chain-line-to}

Preserve the authored absolute endpoint. The segment begins at the preceding endpoint.


```python
chain.line_to(end)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Absolute local XY endpoint in mm.  |

**Returns:** SketchChain. The authored SketchChain result.

**Complete examples**

**Contour flange**

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/api-examples/sketch.chain-line-to/1.json)

#### tangent_arc_to {#sketch-chain-tangent-arc-to}

The preceding segment must be straight. The endpoint must be fixed numeric geometry; the arc starts at the preceding line endpoint.


```python
chain.tangent_arc_to(end)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Fixed local XY endpoint in mm.  |

**Returns:** SketchChain. The authored SketchChain result.

**Complete examples**

**Contour flange**

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/api-examples/sketch.chain-tangent-arc-to/1.json)

#### finish {#sketch-chain-finish}

Complete inside the active Sketch context. The first and last points must differ; no closing segment is inserted.


```python
chain.finish()
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** OpenSketchChain. The authored OpenSketchChain result.

**Complete examples**

**Contour flange**

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/api-examples/sketch.chain-finish/1.json)

### Features

#### contour_flange {#features-contour-flange}

Consume the exact completed open chain after leaving the Sketch context. One standalone sheet root; explicit named rule. No ordinary extrusion fallback.


```python
contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)
```

**Usage**

Create an open contour flange.

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| distance | Scalar | mm | Required | Positive sweep distance.  |
| thickness | Scalar | mm | Required | Positive sheet thickness.  |
| bend_radius | Scalar | mm | Required | Positive default inside bend radius.  |
| k_factor | Scalar | — | 0.5 | Unitless neutral-axis ratio.  |
| rule_name | str | — | Forge Sheet | Explicit sheet rule name.  |
| flip | bool | — | False | Put sheet material on the other side of the chain.  |
| reverse | bool | — | False | Reverse the sweep direction.  |

**Returns:** Shape. The authored Shape result.

**Complete examples**

**Contour flange**

```python
from forge import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/examples/sheet_contour/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/api-examples/features.contour-flange/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native {#bks-sc-sheet-native}

Use native sheet.manage_rules and sheet.flange, with explicit rule and observed sketch identity. For a contour, bind the ordered observed curve IDs and resolve tangent arcs from the observed preceding line. Validate the rule and exact new-body transition. Qualify standalone single-sheet roots first; shared rules and sheet continuation are deferred. 

Realizes: [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour)

{{< /forge-details >}}

## Verification evidence

**3 verification obligations** · 2 functional specifications · 1 backend specifications

Snapshot: **step0104** · Qualification: **passed**

Qualified source: `b18e01874f5c72f2338a298a06df5a666cf105ed`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.54.1.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-sc-sheet-blank-edit" "Sheet blank edit" "Forge native" "ok" "1 passed" >}}

Save, reopen, edit and restore one rectangular sheet blank.

**Acceptance criteria**

- Native rule and base flange are used rather than solid extrusion.
- Actual thickness, closed body volume, independent bounds and flat size match.
- Flat pattern reports the explicit rule and K-factor and no bends.

Verification ID: `VER-SC-SHEET-BLANK-EDIT`

Verifies: [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native)

Owner: integration.forge

Test: **[TEST-SC-SHEET-BLANK-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b18e01874f5c72f2338a298a06df5a666cf105ed/tests/integration/forge/test_sheet_metal_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_sheet_blank_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-contour-edit" "Sheet contour edit" "Forge native" "ok" "1 passed" >}}

Save and reopen the production line, tangent arc and line contour.

**Acceptance criteria**

- The exact three observed curves and explicit named rule are consumed.
- Width and height edits give independent geometric volume changes.
- Actual thickness and measured inside bend radius agree with authored geometry.
- Flat inspection confirms rule and thickness; bend allowance remains unqualified.

Verification ID: `VER-SC-SHEET-CONTOUR-EDIT`

Verifies: [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour), [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native)

Owner: integration.forge

Test: **[TEST-SC-SHEET-CONTOUR-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b18e01874f5c72f2338a298a06df5a666cf105ed/tests/integration/forge/test_sheet_metal_native.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_sheet_contour_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-sheet-example" "Sheet example" "Forge native" "ok" "2 passed" >}}

Execute each canonical public sheet example against the native runtime.

**Acceptance criteria**

- Actual neutral intent equals committed expected IR.
- Native sheet geometry and rule observations satisfy the same independent measurements.
- Retain the example source, IR, execution ID, measured verification and preview evidence.

Verification ID: `VER-SC-SHEET-EXAMPLE`

Verifies: `features.sheet-metal`, `features.contour-flange`, [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour)

Owner: integration.forge

Test: **[TEST-SC-SHEET-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b18e01874f5c72f2338a298a06df5a666cf105ed/tests/integration/forge/test_sheet_metal_native.py#L103)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sheet_metal_native.py::test_documented_sheet_example&#91;sheet_blank&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_sheet_metal_native.py::test_documented_sheet_example&#91;sheet_contour&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0104/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SHEET-BLANK`](#spec-sheet-blank) | Blank | `REQ-013`, `REQ-014` |
| [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour) | Contour | `REQ-013`, `REQ-014` |
| [`BKS-SC-SHEET-NATIVE`](#bks-sc-sheet-native) | Native | [`SPEC-SHEET-BLANK`](#spec-sheet-blank), [`SPEC-SHEET-CONTOUR`](#spec-sheet-contour) |

{{< /forge-details >}}

