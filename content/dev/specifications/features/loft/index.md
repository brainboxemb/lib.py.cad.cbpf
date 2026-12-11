---
title: "Loft"
sidebar:
  exclude: true
excludeSearch: true
---

Create a solid between two closed sketch sections.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Circular frustum

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-loft-sections" "Sections" >}} | Consume exactly two distinct completed same-owner closed sketch sections on parallel principal planes with unequal signed offsets. Preserve section order and symbolic offsets. |
| {{< forge-anchor "spec-loft-invalid" "Invalid" >}} | Reject invalid section count, duplicate sections, incompatible planes, equal offsets and ambiguous multi-region intent. Rails, open sections and explicit positioned or rotated frames are not part of this contract. |
| {{< forge-anchor "spec-loft-applied" "Applied" >}} | Apply an unnamed untransformed loft tool as a direct cut or join on the exact receiver. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `baad72d8a62ee4a0f1914187513fd92164027bba`

Qualification: **passed (adopted)**

### Features

#### Loft {#features-loft}

Create a solid connecting two closed cross-sections. Pass exactly two distinct completed standalone sketches, in section order, belonging to the same owning context.

The sketches must lie on parallel principal planes with different signed normal offsets. Each must define one closed region. Parameter-dependent section offsets remain editable.

Use an optional name for a standalone body. An unnamed loft without additional transformations can also be added to or subtracted from the receiving body using + or -. Guide rails, open sections and approximations using sampled extrusions are not supported by this operation.


```python
Loft(sections, *, name=None)
```

**Usage**

Create a circular frustum.

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sections | list&#91;Sketch&#93; | — | Required | Exactly two ordered completed standalone sketches.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The solid between the sections.

**Complete examples**

**Circular frustum**

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/loft_frustum/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/features.loft/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native {#bks-sc-loft-native}

Realize two ordered sections with native solid.loft, not sampled extrusions, preserving editable sketch geometry and plane offsets.

Realizes: [`SPEC-LOFT-SECTIONS`](#spec-loft-sections)

#### solidcraft · Applied {#bks-sc-loft-applied}

Bind the native loft operation to the exact receiver without a separate solid.combine operation.

Realizes: [`SPEC-LOFT-APPLIED`](#spec-loft-applied)

{{< /forge-details >}}

## Verification evidence

**6 verification obligations** · 3 functional specifications · 2 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `baad72d8a62ee4a0f1914187513fd92164027bba`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-loft-intent" "Intent" "Legacy unit" "ok" "1 passed" >}}

Inspect consumed roots, symbolic sections and the bound native command.

**Acceptance criteria**

- The two original sections retain authored order and the named height parameter.
- Native solid.loft binds the two specified sketch identities and creates the named body.

Verification ID: `VER-LOFT-INTENT`

Verifies: [`SPEC-LOFT-SECTIONS`](#spec-loft-sections), [`BKS-SC-LOFT-NATIVE`](#bks-sc-loft-native)

Owner: unit.legacy

Test: **[TEST-LOFT-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_loft.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_loft.py::test_loft_consumes_both_roots_and_preserves_symbolic_sections | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-loft-applied-plan" "Applied plan" "Legacy unit" "ok" "2 passed" >}}

Inspect direct cut and join plans.

**Acceptance criteria**

- Both operations bind the exact intended receiver.

Verification ID: `VER-LOFT-APPLIED-PLAN`

Verifies: [`SPEC-LOFT-APPLIED`](#spec-loft-applied), [`BKS-SC-LOFT-APPLIED`](#bks-sc-loft-applied)

Owner: unit.legacy

Test: **[TEST-LOFT-APPLIED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_loft.py#L44)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_loft.py::test_direct_loft_binds_exact_receiver&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |
| tests/unit/test_loft.py::test_direct_loft_binds_exact_receiver&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-loft-invalid" "Invalid" "Legacy unit" "ok" "1 passed" >}}

Exercise the five enumerated invalid section requests.

**Acceptance criteria**

- Each invalid request raises ForgeError.

Verification ID: `VER-LOFT-INVALID`

Verifies: [`SPEC-LOFT-INVALID`](#spec-loft-invalid)

Owner: unit.legacy

Test: **[TEST-LOFT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_loft.py#L61)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_loft.py::test_loft_rejects_ambiguous_sections | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-loft-example" "Loft example" "Forge native" "ok" "1 passed" >}}

Execute the documented circular frustum.

**Acceptance criteria**

- Neutral IR matches committed expected IR.
- One closed named body has the expected analytic bounds and volume and two sketches are created.

Verification ID: `VER-SC-LOFT-EXAMPLE`

Verifies: `features.loft`, [`BKS-SC-LOFT-NATIVE`](#bks-sc-loft-native)

Owner: integration.forge

Test: **[TEST-SC-LOFT-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/integration/forge/test_loft_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_loft_native.py::test_loft_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-loft-saved-edit" "Loft saved edit" "Forge native" "ok" "1 passed" >}}

Save and reopen circular frustum and edit height and tip radius independently.

**Acceptance criteria**

- Closed named body bounds and analytic frustum volume match after both edits.
- Native tip sketch origin follows the height parameter.

Verification ID: `VER-SC-LOFT-SAVED-EDIT`

Verifies: [`SPEC-LOFT-SECTIONS`](#spec-loft-sections), [`BKS-SC-LOFT-NATIVE`](#bks-sc-loft-native)

Owner: integration.forge

Test: **[TEST-SC-LOFT-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/integration/forge/test_loft_native.py#L53)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_loft_native.py::test_loft_saved_height_and_radius | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-loft-hub75-seam" "Loft hub75 seam" "Legacy native" "ok" "1 passed" >}}

Compare the isolated HUB75 seam guide with its pinned independently replayed literal line and arc reference, then reopen and edit.

**Acceptance criteria**

- One native solid.loft joins Base without solid.combine.
- Initial STEP comparison has maximum deviation at most 0.05 mm and absolute volume difference at most 0.05 cubic mm.
- Supported saved edits preserve closed body bounds, sketch origins, curve counts, arc radii, independent profile areas and curve identities.
- STEP comparison applies to the initial state only, not to all edited states or a complete coupler.

Verification ID: `VER-SC-LOFT-HUB75-SEAM`

Verifies: [`BKS-SC-LOFT-NATIVE`](#bks-sc-loft-native), [`BKS-SC-LOFT-APPLIED`](#bks-sc-loft-applied)

Owner: native.legacy

Test: **[TEST-SC-LOFT-HUB75-SEAM](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/native_legacy/test_hub75_seam_loft_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_hub75_seam_loft_native.py::test_hub75_exact_seam_loft_and_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-LOFT-SECTIONS`](#spec-loft-sections) | Sections | — |
| [`SPEC-LOFT-INVALID`](#spec-loft-invalid) | Invalid | — |
| [`SPEC-LOFT-APPLIED`](#spec-loft-applied) | Applied | — |
| [`BKS-SC-LOFT-NATIVE`](#bks-sc-loft-native) | Native | [`SPEC-LOFT-SECTIONS`](#spec-loft-sections) |
| [`BKS-SC-LOFT-APPLIED`](#bks-sc-loft-applied) | Applied | [`SPEC-LOFT-APPLIED`](#spec-loft-applied) |

{{< /forge-details >}}

