---
title: "Typed occurrence translation"
---

Set the absolute origin; preserve orientation unless explicitly supplied.

Snapshot **step0098** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Ordered occurrence placement

```python
from forge import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/reopen-session.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-occurrence-editable-translation" "Editable translation" >}} | Preserve typed length coordinates in occurrence placement. An editable first placement of an identity occurrence retains native translation dependencies with a literal rigid orientation. Fixed length constants retain the existing numeric path. Reject copying an editable pose or composing a subsequent placement until qualified. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0098**

Qualified source: `3ae10e9d2c098ee1ea34cee33d9f3141cd362a55`

Qualification: **passed**

### Components

#### at {#components-at-component}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
component.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/api-examples/components.at-component/1.json)

#### at {#components-at-occurrence}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
occurrence.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/api-examples/components.at-occurrence/1.json)

#### move {#components-move-component}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
component.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |

**Returns:** Component. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/api-examples/components.move-component/1.json)

#### move {#components-move-occurrence}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
occurrence.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | X coordinate.  |
| y | Scalar | mm | 0 | Y coordinate.  |
| z | Scalar | mm | 0 | Z coordinate.  |

**Returns:** Occurrence. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/api-examples/components.move-occurrence/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Editable translation {#bks-sc-occurrence-editable-translation}

Lower a first editable identity placement to the native relative matrix with expression-valued translation in parent axes. Independently validate the observed initial transform. Preserve existing numeric absolute matrices.

Realizes: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

{{< /forge-details >}}

## Verification evidence

**2 verification obligations** · 1 functional specifications · 1 backend specifications

Snapshot: **step0098** · Qualification: **passed**

Qualified source: `3ae10e9d2c098ee1ea34cee33d9f3141cd362a55`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.54.1.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-occurrence-editable-ir" "Editable ir" "Legacy unit" "ok" "1 passed" >}}

Inspect typed placement intent and its initial numeric rigid pose.

**Acceptance criteria**

- Parameter is retained with length unit and initial position is exact.

Verification ID: `VER-OCCURRENCE-EDITABLE-IR`

Verifies: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

Owner: unit.legacy

Test: **[TEST-OCCURRENCE-EDITABLE-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3ae10e9d2c098ee1ea34cee33d9f3141cd362a55/tests/unit/test_placement.py#L128)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_placement.py::test_symbolic_occurrence_position_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-editable-native" "Editable native" "Forge native" "ok" "1 passed" >}}

Place a linked occurrence using a length parameter, save, reopen, edit and restore.

**Acceptance criteria**

- The native matrix retains its expression, and the original and linked occurrences preserve their shared definition and independent bounds.

Verification ID: `VER-OCCURRENCE-EDITABLE-NATIVE`

Verifies: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation), [`BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION`](#bks-sc-occurrence-editable-translation)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-EDITABLE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3ae10e9d2c098ee1ea34cee33d9f3141cd362a55/tests/integration/forge/test_mirror_occurrence_native.py#L118)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_first_editable_occurrence_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/67e2a448c802b4ca3f6487b75364c94e565156bf/step0098/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) | Editable translation | `REQ-010`, `REQ-016` |
| [`BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION`](#bks-sc-occurrence-editable-translation) | Editable translation | [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) |

{{< /forge-details >}}

