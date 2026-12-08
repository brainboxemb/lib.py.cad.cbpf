---
title: "Native plastic features"
sidebar:
  exclude: true
excludeSearch: true
---

Create a native screw boss.

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Create a native screw boss.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-plastic-receiver" "Receiver" >}} | Boss, Lip, Rest and SnapFit are typed receiver-dependent features, not independent solid tools. Apply a placed feature with + to one exact receiving body and preserve its authored identity.  |
| {{< forge-anchor "spec-plastic-placement" "Placement" >}} | Absolute placement uses a finite literal owner-frame XYZ point on the receiving surface. Lip uses a point on the actual opening rim. Reject unplaced features and symbolic support coordinates.  |
| {{< forge-anchor "spec-plastic-dimensions" "Dimensions" >}} | Feature dimensions are finite positive lengths, retaining supported symbolic expressions. A Boss bore is smaller than the boss diameter; a SnapFit catch is shorter than its arm and an explicitly directed hook is perpendicular to the feature direction.  |
| {{< forge-anchor "spec-plastic-geometry" "Geometry" >}} | Add a cylindrical boss with optional blind bore, a shell rim band, a round or elongated support pad, or a cantilever with hook. Preserve one closed receiving material body in the supported cases.  |
| {{< forge-anchor "spec-plastic-inner-floor" "Inner floor" >}} | Boss.on accepts the exact current receiver's nonlocal shell inner bottom with literal owner XY and supported upward direction. The saved native support follows shell wall edits. Other faces, other plastic features and symbolic position are outside this contract.  |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0130**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Qualification: **passed (adopted)**

### Features

#### Boss {#features-boss}

Target-dependent native feature. Apply a placed feature with + to one receiving body. Absolute support position is literal; dimensions may be symbolic. Use on() for a Boss on the explicit shell inner bottom with literal owner XY coordinates.


```python
Boss(*, d, h, hole_d=None, direction=None)
```

**Usage**

Create a native screw boss.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | d.  |
| h | Scalar | — | Required | h.  |
| hole_d | Scalar &#124; None | — | None | hole d.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native screw boss.**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/features.boss/1.json)

#### Lip {#features-lip}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Lip(*, width, height)
```

**Usage**

Create a native shell rim lip.

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native shell rim lip.**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/features.lip/1.json)

#### Rest {#features-rest}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Rest(*, width, height, length=None, along=None, direction=None)
```

**Usage**

Create a native support pad.

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |
| length | Scalar &#124; None | — | None | length.  |
| along | XYZ &#124; None | — | None | along.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native support pad.**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/features.rest/1.json)

#### SnapFit {#features-snap-fit}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

**Usage**

Create a native cantilever snap fit.

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | length.  |
| thickness | Scalar | — | Required | thickness.  |
| width | Scalar | — | Required | width.  |
| catch_depth | Scalar | — | Required | catch depth.  |
| catch_length | Scalar | — | Required | catch length.  |
| hook | XYZ | — | Required | hook.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Complete examples**

**Create a native cantilever snap fit.**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/features.snap-fit/1.json)

#### at {#features-plastic-at}

Literal XYZ point on the actual receiver surface; dimensions remain editable. For the shell inner-bottom Boss placement, use on().


```python
plasticfeature.at(x, y, z)
```

**Usage**

Add a boss.

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | — | Required | Support X coordinate in mm.  |
| y | float | — | Required | Support Y coordinate in mm.  |
| z | float | — | Required | Support Z coordinate in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply with +.

**Complete examples**

**Add a boss.**

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/features.plastic-at/1.json)

#### on {#features-plastic-on}

Select the exact receiving shell's Faces.INNER_BOTTOM. Literal X and Y are owner XY coordinates; the native floor height and unique face membership are observed at execution. The native support follows saved shell wall edits. Other faces, features and symbolic position coordinates are outside this contract.


```python
plasticfeature.on(target, *, x=0, y=0)
```

**Usage**

Place a screw boss on an enclosure floor.

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face | — | Required | Exact current receiver's inner-bottom Face.  |
| x | float | — | 0 | Literal owner X in mm.  |
| y | float | — | 0 | Literal owner Y in mm.  |

**Returns:** PlacedPlasticFeature. Placed Boss; apply with + to its exact receiver.

**Complete examples**

**Face-relative boss**

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/api-examples/features.plastic-on/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Native {#bks-sc-plastic-native}

Execute the corresponding native plastic command against one live receiver, preserving dimension expressions and native feature history without creating an independent tool solid. Native lip uses the rim pick as its face argument. 

Realizes: [`SPEC-PLASTIC-RECEIVER`](#spec-plastic-receiver), [`SPEC-PLASTIC-DIMENSIONS`](#spec-plastic-dimensions), [`SPEC-PLASTIC-GEOMETRY`](#spec-plastic-geometry), [`SPEC-PLASTIC-PLACEMENT`](#spec-plastic-placement)

#### solidcraft · Floor {#bks-sc-plastic-floor}

Resolve exact shell-floor lineage and point membership before issuing the native Boss request. Fail for missing or invalid lineage and do not weaken ambiguity detection for an unqualified standalone face. 

Realizes: [`SPEC-PLASTIC-INNER-FLOOR`](#spec-plastic-inner-floor)

{{< /forge-details >}}

## Verification evidence

**8 verification obligations** · 5 functional specifications · 2 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `8b8e352201b5e99abaa113c49751a638c26ce8a0`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-plastic-receiver" "Receiver" "Frontend unit" "ok" "4 passed" >}}

Apply each of the four typed features to a named receiving plate.

**Acceptance criteria**

- Exact receiver object, literal position and authored body name are retained in neutral IR.

Verification ID: `VER-PLASTIC-RECEIVER`

Verifies: [`SPEC-PLASTIC-RECEIVER`](#spec-plastic-receiver), `features.plastic-at`

Owner: unit.frontend

Test: **[TEST-PLASTIC-RECEIVER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_plastic.py#L26)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_plastic.py::test_placed_plastic_retains_receiver&#91;feature0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_placed_plastic_retains_receiver&#91;feature1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_placed_plastic_retains_receiver&#91;feature2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_placed_plastic_retains_receiver&#91;feature3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-plastic-symbolic" "Symbolic" "Frontend unit" "ok" "1 passed" >}}

Construct a symbolic-height Boss and exercise invalid applications.

**Acceptance criteria**

- The exact height parameter IR survives.
- Symbolic support Z, unplaced application and a bore equal to the boss diameter each raise ForgeError.

Verification ID: `VER-PLASTIC-SYMBOLIC`

Verifies: [`SPEC-PLASTIC-DIMENSIONS`](#spec-plastic-dimensions), [`SPEC-PLASTIC-PLACEMENT`](#spec-plastic-placement), `features.boss`

Owner: unit.frontend

Test: **[TEST-PLASTIC-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_plastic.py#L41)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_plastic.py::test_symbolic_boss_dimension_and_literal_position | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-plastic-inner-floor" "Inner floor" "Frontend unit" "ok" "1 passed" >}}

Apply a Boss on the exact shell inner-bottom Face.

**Acceptance criteria**

- The exact face object, literal owner XY and serialized inner-bottom selector survive.
- A different receiver, Lip on the face and Boss on rim-top each raise ForgeError.

Verification ID: `VER-PLASTIC-INNER-FLOOR`

Verifies: [`SPEC-PLASTIC-INNER-FLOOR`](#spec-plastic-inner-floor), `features.plastic-on`

Owner: unit.frontend

Test: **[TEST-PLASTIC-INNER-FLOOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_plastic.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_plastic.py::test_boss_exact_inner_bottom_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-plastic-dimensions" "Dimensions" "Frontend unit" "ok" "6 passed" >}}

Construct each feature with one invalid dimension and exercise two SnapFit cross-field violations.

**Acceptance criteria**

- Four nonpositive, nonfinite or boolean dimension inputs raise INVALID_DIMENSION.
- An equal catch and arm length or nonperpendicular hook raises INVALID_PLASTIC_FEATURE.
- All six errors are reported in model_definition before native execution.

Verification ID: `VER-PLASTIC-DIMENSIONS`

Verifies: [`SPEC-PLASTIC-DIMENSIONS`](#spec-plastic-dimensions)

Owner: unit.frontend

Test: **[TEST-PLASTIC-DIMENSIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/frontend/test_plastic.py#L130)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_plastic.py::test_invalid_plastic_dimensions&#91;Boss-kwargs0-INVALID_DIMENSION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_invalid_plastic_dimensions&#91;Lip-kwargs1-INVALID_DIMENSION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_invalid_plastic_dimensions&#91;Rest-kwargs2-INVALID_DIMENSION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_invalid_plastic_dimensions&#91;SnapFit-kwargs3-INVALID_DIMENSION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_invalid_plastic_dimensions&#91;SnapFit-kwargs4-INVALID_PLASTIC_FEATURE&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_plastic.py::test_invalid_plastic_dimensions&#91;SnapFit-kwargs5-INVALID_PLASTIC_FEATURE&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-plastic-point-lineage" "Plastic point lineage" "Backend unit" "ok" "1 passed" >}}

Resolve two exact floor descendants and an unrelated coplanar face using controlled native observations.

**Acceptance criteria**

- Only the two exact descendants are candidates.
- Standalone selection is ambiguous, while a point with observed face identity selects its exact descendant.

Verification ID: `VER-SC-PLASTIC-POINT-LINEAGE`

Verifies: [`BKS-SC-PLASTIC-FLOOR`](#bks-sc-plastic-floor)

Owner: unit.backend

Test: **[TEST-SC-PLASTIC-POINT-LINEAGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/backend/test_plastic_binding.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_plastic_binding.py::test_plastic_point_selects_exact_coplanar_descendant | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-plastic-invalid-lineage" "Plastic invalid lineage" "Backend unit" "ok" "2 passed" >}}

Supply absent or duplicated exact floor identities.

**Acceptance criteria**

- Missing lineage raises FACE_NOT_FOUND and duplicate identity raises BACKEND_INVALID_RESPONSE.

Verification ID: `VER-SC-PLASTIC-INVALID-LINEAGE`

Verifies: [`BKS-SC-PLASTIC-FLOOR`](#bks-sc-plastic-floor)

Owner: unit.backend

Test: **[TEST-SC-PLASTIC-INVALID-LINEAGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/unit/backend/test_plastic_binding.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_plastic_binding.py::test_invalid_plastic_support&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_plastic_binding.py::test_invalid_plastic_support&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-plastic-saved-edit" "Plastic saved edit" "Forge native" "ok" "4 passed" >}}

Execute four representative plastic feature models and edit one saved dimension after reopening.

**Acceptance criteria**

- Exactly one named receiver is created and the corresponding native plastic command targets it.
- The body remains closed with independent expected maximum Z and volume before and after the saved edit.
- The native edit reports no errors.

Verification ID: `VER-SC-PLASTIC-SAVED-EDIT`

Verifies: [`SPEC-PLASTIC-GEOMETRY`](#spec-plastic-geometry), [`SPEC-PLASTIC-DIMENSIONS`](#spec-plastic-dimensions), [`BKS-SC-PLASTIC-NATIVE`](#bks-sc-plastic-native)

Owner: integration.forge

Test: **[TEST-SC-PLASTIC-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_plastic_native.py#L63)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_plastic_native.py::test_native_plastic_saved_edit&#91;boss&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_plastic_native.py::test_native_plastic_saved_edit&#91;lip&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_plastic_native.py::test_native_plastic_saved_edit&#91;rest&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_plastic_native.py::test_native_plastic_saved_edit&#91;snap_fit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-plastic-shell-support" "Plastic shell support" "Forge native" "ok" "2 passed" >}}

Apply four bosses to a rounded shell using both literal and face-relative placement, then save, reopen and edit.

**Acceptance criteria**

- Exactly four native Boss requests target the one named tray with the expected initial floor points.
- Independent outer bounds and analytic material volume agree.
- Eight rays measure each blind bore floor and annular top at the expected heights through wall and height edits and restoration.

Verification ID: `VER-SC-PLASTIC-SHELL-SUPPORT`

Verifies: [`SPEC-PLASTIC-INNER-FLOOR`](#spec-plastic-inner-floor), [`BKS-SC-PLASTIC-FLOOR`](#bks-sc-plastic-floor)

Owner: integration.forge

Test: **[TEST-SC-PLASTIC-SHELL-SUPPORT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8b8e352201b5e99abaa113c49751a638c26ce8a0/tests/integration/forge/test_plastic_native.py#L108)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_plastic_native.py::test_boss_shell_support_saved_edit&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_plastic_native.py::test_boss_shell_support_saved_edit&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d8d2e9b36be72d4f1c2384619e9641643394fbe3/current/step0130/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-PLASTIC-RECEIVER`](#spec-plastic-receiver) | Receiver | `REQ-014` |
| [`SPEC-PLASTIC-PLACEMENT`](#spec-plastic-placement) | Placement | `REQ-012` |
| [`SPEC-PLASTIC-DIMENSIONS`](#spec-plastic-dimensions) | Dimensions | `REQ-013` |
| [`SPEC-PLASTIC-GEOMETRY`](#spec-plastic-geometry) | Geometry | — |
| [`SPEC-PLASTIC-INNER-FLOOR`](#spec-plastic-inner-floor) | Inner floor | `REQ-012`, `REQ-013`, `REQ-014` |
| [`BKS-SC-PLASTIC-NATIVE`](#bks-sc-plastic-native) | Native | [`SPEC-PLASTIC-RECEIVER`](#spec-plastic-receiver), [`SPEC-PLASTIC-DIMENSIONS`](#spec-plastic-dimensions), [`SPEC-PLASTIC-GEOMETRY`](#spec-plastic-geometry), [`SPEC-PLASTIC-PLACEMENT`](#spec-plastic-placement) |
| [`BKS-SC-PLASTIC-FLOOR`](#bks-sc-plastic-floor) | Floor | [`SPEC-PLASTIC-INNER-FLOOR`](#spec-plastic-inner-floor) |

{{< /forge-details >}}

