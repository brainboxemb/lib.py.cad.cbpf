---
title: "Sweep, Pipe and Coil"
sidebar:
  exclude: true
excludeSearch: true
---

Sweep a closed section along a guide.

Snapshot **step0194** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Sweep a closed section along a guide

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-profile-path" "Path" >}} | Sweep a single closed profile with a positive end scale or carry circular stock with optional inward wall along an open line with an optional tangent arc. Wind a circular or custom section about Z with two independent positive inputs among pitch, turns and helix height. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0194**

Qualified source: `184f318ad9bf47b8ae961cd575efcee31b3a67c2`

Qualification: **passed**

### Features

#### sweep {#features-sweep}

Place one closed section at the start of a straight guide or a line followed by a tangent arc. A scale of 2 doubles both dimensions at the end. Use a constant section for curved guides.


```python
sketch.sweep(*, path, scale=1, name=None)
```

**Usage**

Sweep a closed section along a guide.

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| path | Sketch | — | Required | Completed open guide sketch.  |
| scale | Scalar | — | 1 | Ratio of final to initial linear dimensions.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Complete examples**

**Sweep a closed section along a guide**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_sweep/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/api-examples/features.sweep/1.json)

#### pipe {#features-pipe}

Use a completed sketch containing a straight line or a line followed by a tangent arc. A 10 mm diameter with a 2 mm inward wall leaves a 6 mm bore.


```python
sketch.pipe(*, d, wall=None, name=None)
```

**Usage**

Form a hollow tube or a solid rod.

```python
from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = guide.pipe(d=10, wall=2)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Outside diameter in mm.  |
| wall | Scalar &#124; None | — | None | Inward wall thickness in mm below half the diameter. Omit for a solid rod.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Complete examples**

**Form a hollow tube or a solid rod**

```python
from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = guide.pipe(d=10, wall=2)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_pipe/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_pipe/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_pipe/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/api-examples/features.pipe/1.json)

#### Coil {#features-coil}

Supply exactly two of pitch, height and turns. Height equals pitch times turns. Three turns at 8 mm pitch give a 24 mm rise and a 26 mm overall height with 2 mm wire.


```python
Coil(*, d, section_d, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)
```

**Usage**

Wind round wire about Z.

```python
from cbpf import Coil

model = Coil(d=40, section_d=2, pitch=8, turns=3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Helix centerline diameter in mm.  |
| section_d | Scalar | — | Required | Circular wire diameter in mm.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) | — | Axis.Z | Axis.Z is the supported helix axis.  |
| pitch | Scalar &#124; None | — | None | Axial rise per turn in mm.  |
| height | Scalar &#124; None | — | None | Total helix rise in mm excluding the axial extent of the section.  |
| turns | Scalar &#124; None | — | None | Positive number of revolutions. Fractions are allowed.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Complete examples**

**Wind round wire about Z**

```python
from cbpf import Coil

model = Coil(d=40, section_d=2, pitch=8, turns=3)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_coil/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_coil/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_coil/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/api-examples/features.coil/1.json)

#### coil {#features-section_coil}

Position a closed section in a radial plane clear of the axis. Choose two of pitch, turns and height. A 20 mm rise at 8 mm pitch gives 2.5 turns. The section adds its axial span to the overall height.


```python
sketch.coil(*, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)
```

**Usage**

Wind a custom radial section about Z.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Section", plane=Plane.YZ) as section:
    Rectangle2D(1, 1).move(x=10.5)
model = section.coil(axis=Axis.Z, pitch=8, height=20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../../../api/geometry/#geometry-axis) | — | Axis.Z | Axis.Z is the supported helix axis.  |
| pitch | Scalar &#124; None | — | None | Axial rise per turn in mm.  |
| height | Scalar &#124; None | — | None | Total helix rise in mm excluding the axial extent of the section.  |
| turns | Scalar &#124; None | — | None | Positive number of revolutions. Fractions are allowed.  |
| name | str &#124; None | — | None | Optional body name.  |

**Returns:** Shape3D. One closed solid.

**Complete examples**

**Wind a custom radial section about Z**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Section", plane=Plane.YZ) as section:
    Rectangle2D(1, 1).move(x=10.5)
model = section.coil(axis=Axis.Z, pitch=8, height=20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_section_coil/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_section_coil/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/examples/profile_section_coil/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/api-examples/features.section_coil/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Path {#bks-sc-profile-path}

Bind the observed profile when supplied, the exact ordered guide curves for Sweep and Pipe, and only the two independent helix quantities for Coil.

Realizes: [`SPEC-PROFILE-PATH`](#spec-profile-path)

{{< /forge-details >}}

## Verification evidence

**4 verification obligations** · 1 functional specifications · 1 backend specifications

Snapshot: **step0194** · Qualification: **passed**

Qualified source: `184f318ad9bf47b8ae961cd575efcee31b3a67c2`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.79.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-profile-path-replay" "Path replay" "Forge native" "ok" "16 passed" >}}

Save and reopen public solids and edit each independent quantity.

**Acceptance criteria**

- Check volume by section area and guide length or screw displacement, axial reach, feature identity, witness and recovery.

Verification ID: `VER-PROFILE-PATH-REPLAY`

Verifies: [`SPEC-PROFILE-PATH`](#spec-profile-path), [`BKS-SC-PROFILE-PATH`](#bks-sc-profile-path), `features.sweep`, `features.pipe`, `features.coil`, `features.section_coil`

Owner: integration.forge

Test: **[TEST-GUIDE-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/184f318ad9bf47b8ae961cd575efcee31b3a67c2/tests/integration/forge/test_public_profile_path.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;rod-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;rod-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;scale-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;sweep-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;sweep-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;tube-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_guide_replay&#91;tube-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-COIL-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/184f318ad9bf47b8ae961cd575efcee31b3a67c2/tests/integration/forge/test_public_profile_path.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_profile_path.py::test_coil_replay&#91;height-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_coil_replay&#91;height-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_coil_replay&#91;pitch-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_coil_replay&#91;pitch-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_coil_replay&#91;turns-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_coil_replay&#91;turns-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-PROFILE-PATH-MOVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/184f318ad9bf47b8ae961cd575efcee31b3a67c2/tests/integration/forge/test_public_profile_path.py#L150)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_profile_path.py::test_move_profile_path&#91;coil&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_move_profile_path&#91;pipe&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_move_profile_path&#91;sweep&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profile-path-examples" "Path examples" "Forge native" "ok" "4 passed" >}}

Execute each documented model and save its evidence.

**Acceptance criteria**

- Exact neutral intent, closed volume and actual sketch count agree.

Verification ID: `VER-PROFILE-PATH-EXAMPLES`

Verifies: [`SPEC-PROFILE-PATH`](#spec-profile-path), [`BKS-SC-PROFILE-PATH`](#bks-sc-profile-path), `features.sweep`, `features.pipe`, `features.coil`, `features.section_coil`

Owner: integration.forge

Test: **[TEST-PROFILE-PATH-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/184f318ad9bf47b8ae961cd575efcee31b3a67c2/tests/integration/forge/test_public_profile_path.py#L121)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_profile_path.py::test_profile_path_examples&#91;profile_coil-1184.352528130723-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_profile_path_examples&#91;profile_pipe-1005.3096491487338-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_profile_path_examples&#91;profile_section_coil-164.93361431346415-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_public_profile_path.py::test_profile_path_examples&#91;profile_sweep-373.3333333333333-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profile-path-intent" "Path intent" "Frontend unit" "ok" "1 passed" >}}

Check invalid authoring before consuming the section and guide.

**Acceptance criteria**

- Invalid dimensions and input pairs fail and only supplied quantities persist.

Verification ID: `VER-PROFILE-PATH-INTENT`

Verifies: [`SPEC-PROFILE-PATH`](#spec-profile-path)

Owner: unit.frontend

Test: **[TEST-PROFILE-PATH-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/184f318ad9bf47b8ae961cd575efcee31b3a67c2/tests/unit/frontend/test_profile_path.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_profile_path.py::test_section_and_guide_inputs | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-profile-path-wire" "Path wire" "Backend unit" "ok" "1 passed" >}}

Bind known profile and guide identities without CAD execution.

**Acceptance criteria**

- Exact ordered curve references and supplied quantities, with no synthetic sections.

Verification ID: `VER-PROFILE-PATH-WIRE`

Verifies: [`SPEC-PROFILE-PATH`](#spec-profile-path), [`BKS-SC-PROFILE-PATH`](#bks-sc-profile-path)

Owner: unit.backend

Test: **[TEST-PROFILE-PATH-WIRE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/184f318ad9bf47b8ae961cd575efcee31b3a67c2/tests/unit/backend/solidcraft/test_profile_path_commands.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_profile_path_commands.py::test_section_and_guide_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4dab3e94b90a4481a1000eeef00fd2f44e882887/step0194/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-PROFILE-PATH`](#spec-profile-path) | Path | — |
| [`BKS-SC-PROFILE-PATH`](#bks-sc-profile-path) | Path | [`SPEC-PROFILE-PATH`](#spec-profile-path) |

{{< /forge-details >}}

