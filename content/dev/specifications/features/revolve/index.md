---
title: "Revolve"
sidebar:
  exclude: true
excludeSearch: true
---

Revolve one closed sketch profile around a coplanar axis.

Snapshot **step0136** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Turned cylinder

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-revolve-intent" "Intent" >}} | Consume one completed standalone closed sketch profile and revolve it about an owner-local coplanar axis or axis line. |
| {{< forge-anchor "spec-revolve-sweep" "Sweep" >}} | Accept a positive sweep no greater than 360 degrees, with symmetric mode splitting the total sweep. Preserve symbolic sweep and the matching normal coordinate of a shifted principal-plane sketch. |
| {{< forge-anchor "spec-revolve-invalid" "Invalid" >}} | Reject invalid sweep, non-coplanar axis and ambiguous multi-profile intent. Explicit rotated or positioned sketch frames are outside the current supported contract. |
| {{< forge-anchor "spec-revolve-applied" "Applied" >}} | Apply an unnamed untransformed revolve tool directly as a cut or join on the exact receiver. Retain the applied feature as a supported pattern source. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0136**

Qualified source: `2f184266831bbd1c5ea7b396c4fef51d8c00b007`

Qualification: **passed (adopted)**

### Features

#### revolve {#features-revolve}

Create an exact native editable solid. A completed standalone Sketch must contain one closed profile. A shifted plane requires an explicit AxisLine with matching symbolic normal coordinate. Positive angle up to 360 degrees; sym splits the total sweep. Apply an unnamed untransformed tool with + or - for one native join or cut on the receiver. The existing pattern source can select a direct applied revolve cut or join.


```python
sketch.revolve(*, axis, angle=360, sym=False, name=None)
```

**Usage**

Turn a cylinder around X.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=Axis.X, name="Turned")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; [AxisLine](../../../api/geometry/#geometry-axisline) | — | Required | Coplanar owner-local axis.  |
| angle | Scalar | deg | 360 | Positive total sweep.  |
| sym | bool | — | False | Sweep equally to both sides.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The authored revolution shape.

**Complete examples**

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/api-examples/features.revolve/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native {#bks-sc-revolve-native}

Realize the profile using native solid.revolve with editable angle, axis and sketch geometry.

Realizes: [`SPEC-REVOLVE-INTENT`](#spec-revolve-intent), [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep)

#### solidcraft · Applied {#bks-sc-revolve-applied}

Target the exact receiver with one native revolve operation and pattern the resulting feature rather than combining separately created solids.

Realizes: [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied)

{{< /forge-details >}}

## Verification evidence

**6 verification obligations** · 4 functional specifications · 2 backend specifications

Snapshot: **step0136** · Qualification: **passed (adopted)**

Qualified source: `2f184266831bbd1c5ea7b396c4fef51d8c00b007`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-revolve-intent" "Intent" "Legacy unit" "ok" "1 passed" >}}

Inspect shifted symbolic revolve intent and the bound native command.

**Acceptance criteria**

- One root remains and length and angle parameters retain their units.
- Binding the sketch emits solid.revolve with the symbolic angle.

Verification ID: `VER-REVOLVE-INTENT`

Verifies: [`SPEC-REVOLVE-INTENT`](#spec-revolve-intent), [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep), [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native)

Owner: unit.legacy

Test: **[TEST-REVOLVE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2f184266831bbd1c5ea7b396c4fef51d8c00b007/tests/unit/test_revolve.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_shifted_symbolic_revolve_preserves_units_and_roots | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-revolve-invalid" "Invalid" "Legacy unit" "ok" "1 passed" >}}

Construct invalid axis, sweep and multi-profile requests.

**Acceptance criteria**

- The enumerated invalid requests raise ForgeError.

Verification ID: `VER-REVOLVE-INVALID`

Verifies: [`SPEC-REVOLVE-INVALID`](#spec-revolve-invalid)

Owner: unit.legacy

Test: **[TEST-REVOLVE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2f184266831bbd1c5ea7b396c4fef51d8c00b007/tests/unit/test_revolve.py#L40)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_revolve_rejects_non_coplanar_and_ambiguous_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-revolve-applied-plan" "Applied plan" "Legacy unit" "ok" "2 passed" >}}

Inspect direct cut and join feature pattern plans.

**Acceptance criteria**

- Target and applied feature pattern source identities match the exact planned operation.

Verification ID: `VER-REVOLVE-APPLIED-PLAN`

Verifies: [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied), [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied)

Owner: unit.legacy

Test: **[TEST-REVOLVE-APPLIED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2f184266831bbd1c5ea7b396c4fef51d8c00b007/tests/unit/test_revolve.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_direct_revolve_pattern_plans_one_applied_feature&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/tests/unit.xml) |
| tests/unit/test_revolve.py::test_direct_revolve_pattern_plans_one_applied_feature&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-example" "Revolve example" "Forge native" "ok" "1 passed" >}}

Execute the documented native revolve example.

**Acceptance criteria**

- Neutral IR matches the committed expected IR.
- One closed named body has the expected analytic bounds and volume and one sketch is created.

Verification ID: `VER-SC-REVOLVE-EXAMPLE`

Verifies: `features.revolve`, [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native)

Owner: integration.forge

Test: **[TEST-SC-REVOLVE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2f184266831bbd1c5ea7b396c4fef51d8c00b007/tests/integration/forge/test_revolve_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_revolve_native.py::test_revolve_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-saved-edit" "Revolve saved edit" "Forge native" "ok" "2 passed" >}}

Save and reopen shifted revolve in both symmetric flag modes and edit offset, radius and sweep independently.

**Acceptance criteria**

- Closed named body volume equals the independent sector volume after each edit.
- The native sketch origin remains on the expected shifted plane.
- Angular phase and the distribution of sweep about the sketch plane are not measured by this test.

Verification ID: `VER-SC-REVOLVE-SAVED-EDIT`

Verifies: [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep), [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native)

Owner: integration.forge

Test: **[TEST-SC-REVOLVE-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2f184266831bbd1c5ea7b396c4fef51d8c00b007/tests/integration/forge/test_revolve_native.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_revolve_native.py::test_shifted_revolve_saved_angle&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_revolve_native.py::test_shifted_revolve_saved_angle&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-hub75-pattern" "Revolve hub75 pattern" "Legacy native" "ok" "2 passed" >}}

Execute isolated HUB75 mount and locator revolve patterns and reopen for supported edits.

**Acceptance criteria**

- One native revolve targets Base with the expected cut or join and no solid.combine.
- Independent bounds, analytic volume and observed cylinder centers match throughout the edit sequence.

Verification ID: `VER-SC-REVOLVE-HUB75-PATTERN`

Verifies: [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied), [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied)

Owner: native.legacy

Test: **[TEST-SC-REVOLVE-HUB75-PATTERN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2f184266831bbd1c5ea7b396c4fef51d8c00b007/tests/native_legacy/test_hub75_revolve_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_hub75_revolve_native.py::test_hub75_exact_stepped_revolve_pattern&#91;locator&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/native-workers/worker-2/tests/backend.xml) |
| tests/native_legacy/test_hub75_revolve_native.py::test_hub75_exact_stepped_revolve_pattern&#91;mount&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/76feed34c731d896b944c2aaa24ba1a7276f04e6/current/step0136/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-REVOLVE-INTENT`](#spec-revolve-intent) | Intent | — |
| [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep) | Sweep | — |
| [`SPEC-REVOLVE-INVALID`](#spec-revolve-invalid) | Invalid | — |
| [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied) | Applied | — |
| [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native) | Native | [`SPEC-REVOLVE-INTENT`](#spec-revolve-intent), [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep) |
| [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied) | Applied | [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied) |

{{< /forge-details >}}

