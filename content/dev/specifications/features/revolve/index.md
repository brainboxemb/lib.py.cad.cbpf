---
title: "Revolve"
sidebar:
  exclude: true
excludeSearch: true
---

Revolve one closed sketch profile around a coplanar axis.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Turned cylinder

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-revolve-intent" "Intent" >}} | Consume one completed standalone closed sketch profile and revolve it about an owner-local coplanar axis or axis line. |
| {{< forge-anchor "spec-revolve-sweep" "Sweep" >}} | Accept a positive sweep no greater than 360 degrees, with symmetric mode splitting the total sweep. Preserve symbolic sweep and the matching normal coordinate of a shifted principal-plane sketch. |
| {{< forge-anchor "spec-revolve-invalid" "Invalid" >}} | Reject invalid sweep, non-coplanar axis, editable sketch rotation, and ambiguous multi-profile intent. |
| {{< forge-anchor "spec-revolve-positioned" "Positioned" >}} | A principal Axis for a reusable construction plane or explicit sketch frame passes through the authored origin in the owner-local Cartesian direction. Preserve symbolic translation and fixed rotation, with provable coplanarity. Legacy offset-only sketches require an explicit matching AxisLine. |
| {{< forge-anchor "spec-revolve-applied" "Applied" >}} | Apply an unnamed untransformed revolve tool directly as a cut or join on the exact receiver. Retain the applied feature as a supported pattern source. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `baad72d8a62ee4a0f1914187513fd92164027bba`

Qualification: **passed (adopted)**

### Features

#### revolve {#features-revolve}

Rotate the region of a completed standalone sketch around an axis lying in its plane. The sketch must contain one closed profile.

**Axis placement.** On a positioned or rotated construction plane, Axis.X, Axis.Y and Axis.Z select a direction in the owning coordinate system through the sketch origin. The same applies to a Sketch with explicit origin or rotation. The origin may depend on parameters; the rotation must be fixed. The axis must lie in the sketch plane.

For a standard-plane Sketch using offset, specify an AxisLine whose normal coordinate matches the sketch offset, including its parameter relationship.

Use AxisLine for an intentionally different coplanar axis. The axis position must remain provably coplanar when parameters change.

**Sweep.** Angle is the total positive rotation in degrees, up to 360. With sym=True, half the requested angle is swept in each direction.

An unnamed and untransformed revolve can be applied directly to a body with + to add material or - to remove it. The original applied revolve can subsequently be selected as a feature pattern source within the supported histories.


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

Revolve a profile on a positioned and rotated plane.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
with Sketch("Radial", plane=plane) as profile:
    Rectangle2D(4, 10).move(x=2, y=5)
model = profile.revolve(axis=Axis.X, name="Turned")
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; [AxisLine](../../../api/geometry/#geometry-axisline) | — | Required | Coplanar owner-local direction through the positioned sketch origin or explicit axis line.  |
| angle | Scalar | deg | 360 | Positive total sweep.  |
| sym | bool | — | False | Sweep equally to both sides.  |
| name | str &#124; None | — | None | New standalone body label.  |

**Returns:** Shape. The revolved solid.

**Complete examples**

**Turned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)

model = profile.revolve(axis=Axis.X, name="Turned")
```

**Positioned cylinder**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

plane = Plane.XZ.rotate(y=-90).move(x=3, y=4, z=8)
with Sketch("Radial", plane=plane) as profile:
    Rectangle2D(4, 10).move(x=2, y=5)

model = profile.revolve(axis=Axis.X, name="Turned")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/examples/revolve_cylinder/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/features.revolve/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/api-examples/features.revolve/2.json)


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

**9 verification obligations** · 5 functional specifications · 2 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `baad72d8a62ee4a0f1914187513fd92164027bba`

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

Test: **[TEST-REVOLVE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_revolve.py#L24)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_shifted_symbolic_revolve_preserves_units_and_roots | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-revolve-invalid" "Invalid" "Legacy unit" "ok" "1 passed" >}}

Construct invalid axis, sweep and multi-profile requests.

**Acceptance criteria**

- The enumerated invalid requests raise ForgeError.

Verification ID: `VER-REVOLVE-INVALID`

Verifies: [`SPEC-REVOLVE-INVALID`](#spec-revolve-invalid)

Owner: unit.legacy

Test: **[TEST-REVOLVE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_revolve.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_revolve_rejects_non_coplanar_and_ambiguous_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-revolve-applied-plan" "Applied plan" "Legacy unit" "ok" "2 passed" >}}

Inspect direct cut and join feature pattern plans.

**Acceptance criteria**

- Target and applied feature pattern source identities match the exact planned operation.

Verification ID: `VER-REVOLVE-APPLIED-PLAN`

Verifies: [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied), [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied)

Owner: unit.legacy

Test: **[TEST-REVOLVE-APPLIED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_revolve.py#L68)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_direct_revolve_pattern_plans_one_applied_feature&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |
| tests/unit/test_revolve.py::test_direct_revolve_pattern_plans_one_applied_feature&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-example" "Revolve example" "Forge native" "ok" "1 passed" >}}

Execute the documented native revolve example.

**Acceptance criteria**

- Neutral IR matches the committed expected IR.
- One closed named body has the expected analytic bounds and volume and one sketch is created.

Verification ID: `VER-SC-REVOLVE-EXAMPLE`

Verifies: `features.revolve`, [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native)

Owner: integration.forge

Test: **[TEST-SC-REVOLVE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/integration/forge/test_revolve_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_revolve_native.py::test_revolve_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-4/tests/backend.xml) |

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

Test: **[TEST-SC-REVOLVE-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/integration/forge/test_revolve_native.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_revolve_native.py::test_shifted_revolve_saved_angle&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_revolve_native.py::test_shifted_revolve_saved_angle&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-hub75-pattern" "Revolve hub75 pattern" "Legacy native" "ok" "2 passed" >}}

Execute isolated HUB75 mount and locator revolve patterns and reopen for supported edits.

**Acceptance criteria**

- One native revolve targets Base with the expected cut or join and no solid.combine.
- Independent bounds, analytic volume and observed cylinder centers match throughout the edit sequence.

Verification ID: `VER-SC-REVOLVE-HUB75-PATTERN`

Verifies: [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied), [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied)

Owner: native.legacy

Test: **[TEST-SC-REVOLVE-HUB75-PATTERN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/native_legacy/test_hub75_revolve_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_hub75_revolve_native.py::test_hub75_exact_stepped_revolve_pattern&#91;locator&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/native_legacy/test_hub75_revolve_native.py::test_hub75_exact_stepped_revolve_pattern&#91;mount&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-revolve-positioned-intent" "Positioned intent" "Legacy unit" "ok" "3 passed" >}}

Inspect translated and rotated sketch intent, direct axis expressions, and invalid axes.

**Acceptance criteria**

- Principal axes retain the exact authored origin and owner-local direction.
- Explicit coplanar lines remain valid; noncoplanar and unproven symbolic coordinates or rotations are rejected.

Verification ID: `VER-REVOLVE-POSITIONED-INTENT`

Verifies: [`SPEC-REVOLVE-POSITIONED`](#spec-revolve-positioned), [`SPEC-REVOLVE-INVALID`](#spec-revolve-invalid)

Owner: unit.legacy

Test: **[TEST-REVOLVE-POSITIONED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_revolve.py#L114)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_positioned_principal_axis_retains_symbolic_origin&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |
| tests/unit/test_revolve.py::test_positioned_principal_axis_retains_symbolic_origin&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

Test: **[TEST-REVOLVE-POSITIONED-EXPLICIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/unit/test_revolve.py#L147)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_revolve.py::test_positioned_explicit_lines_and_unproven_axes | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-positioned-example" "Revolve positioned example" "Forge native" "ok" "1 passed" >}}

Execute the positioned cylinder example and compare independent analytic geometry.

**Acceptance criteria**

- Expected IR, closed body, volume and world bounds match.

Verification ID: `VER-SC-REVOLVE-POSITIONED-EXAMPLE`

Verifies: [`SPEC-REVOLVE-POSITIONED`](#spec-revolve-positioned), [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native)

Owner: integration.forge

Test: **[TEST-SC-REVOLVE-POSITIONED-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/integration/forge/test_revolve_native.py#L115)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_revolve_native.py::test_positioned_revolve_documented_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-revolve-positioned-pattern" "Revolve positioned pattern" "Forge native" "ok" "2 passed" >}}

Execute orthogonal positioned cuts and repeat each applied feature, then save, reopen and edit station and lateral coordinates.

**Acceptance criteria**

- Exactly one direct revolve cut and one feature pattern per orientation, with no separate combine.
- One closed receiver, analytic volume and both cylinder centers agree after each edit.

Verification ID: `VER-SC-REVOLVE-POSITIONED-PATTERN`

Verifies: [`SPEC-REVOLVE-POSITIONED`](#spec-revolve-positioned), [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied), [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied)

Owner: integration.forge

Test: **[TEST-SC-REVOLVE-POSITIONED-PATTERN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/baad72d8a62ee4a0f1914187513fd92164027bba/tests/integration/forge/test_revolve_native.py#L155)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_revolve_native.py::test_positioned_revolve_cut_pattern_saved_edit&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_revolve_native.py::test_positioned_revolve_cut_pattern_saved_edit&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91232896d780396b2c3b096fbb1722127f660516/current/step0137/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-REVOLVE-INTENT`](#spec-revolve-intent) | Intent | — |
| [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep) | Sweep | — |
| [`SPEC-REVOLVE-INVALID`](#spec-revolve-invalid) | Invalid | — |
| [`SPEC-REVOLVE-POSITIONED`](#spec-revolve-positioned) | Positioned | — |
| [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied) | Applied | — |
| [`BKS-SC-REVOLVE-NATIVE`](#bks-sc-revolve-native) | Native | [`SPEC-REVOLVE-INTENT`](#spec-revolve-intent), [`SPEC-REVOLVE-SWEEP`](#spec-revolve-sweep) |
| [`BKS-SC-REVOLVE-APPLIED`](#bks-sc-revolve-applied) | Applied | [`SPEC-REVOLVE-APPLIED`](#spec-revolve-applied) |

{{< /forge-details >}}

