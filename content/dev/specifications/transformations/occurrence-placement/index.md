---
title: "Typed occurrence translation"
sidebar:
  exclude: true
excludeSearch: true
---

Set the absolute origin; preserve orientation unless explicitly supplied.

Snapshot **step0119** · passed (stale)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Ordered occurrence placement

```python
from cbpf import Axis, Box, Component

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-occurrence-editable-translation" "Editable translation" >}} | Preserve typed length coordinates in occurrence placement. An editable first placement of an identity occurrence retains native translation dependencies with a literal rigid orientation. Fixed length constants retain the existing numeric path. Reject copying an editable pose or composing a subsequent placement until qualified. |
| {{< forge-anchor "spec-occurrence-copy-pose" "Copy pose" >}} | A linked copy retains the source's logical parent-local pose at its authored copy point, with independent subsequent placement. Native execution order need not match authoring order; preserve relative/absolute actions and existing symbolic capability limits. |
| {{< forge-anchor "spec-occurrence-ownership" "Ownership" >}} | A linked occurrence references the same component definition, retaining its exact owned bodies and distinct parent-local occurrence identity throughout realization and placement. |
| {{< forge-anchor "spec-occurrence-instance" "Instance" >}} | Explicit factory instantiation reuses a compatible completed definition within one authoring owner; every fresh occurrence starts at identity regardless of an earlier occurrence's pose, while copy retains its source pose. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0119**

Qualified source: `180869b7b147f2b4247e4c398eb98d3f3ceeaf30`

Qualification: **passed (stale)**

### Components

#### at {#components-at-component}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
component.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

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
from cbpf import Axis, Box, Component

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/api-examples/components.at-component/1.json)

#### at {#components-at-occurrence}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
occurrence.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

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
from cbpf import Axis, Box, Component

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/api-examples/components.at-occurrence/1.json)

#### move {#components-move-component}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
component.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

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
from cbpf import Axis, Box, Component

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/api-examples/components.move-component/1.json)

#### move {#components-move-occurrence}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle. Editable length expressions require the first placement of an identity occurrence. Fixed dimensioned constants are also accepted; later symbolic composition is deferred.


```python
occurrence.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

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
from cbpf import Axis, Box, Component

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/api-examples/components.move-occurrence/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Editable translation {#bks-sc-occurrence-editable-translation}

Lower a first editable identity placement to the native relative matrix with expression-valued translation in parent axes. Independently validate the observed initial transform. Preserve existing numeric absolute matrices.

Realizes: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

#### solidcraft · Realization order {#bks-sc-occurrence-realization-order}

Realize all component definitions across the complete assembly tree, then all linked occurrence IDs in source-dependency order, then captured occurrence moves. Replay absolute authored poses with copy-time inheritance and retain first editable translation expressions. Materialize inherited nonidentity pose for an untouched copy.

Realizes: [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose), [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

#### solidcraft · Ownership {#bks-sc-occurrence-ownership}

Independently observe component.list membership before and after placement of assemblies containing linked copies; reject mismatched definition bodies, occurrence identities or parent membership even when copy replies appear valid.

Realizes: [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership)

#### solidcraft · Instance {#bks-sc-occurrence-instance}

Realize fresh linked occurrences before captured placements; preserve exact native definition membership and identity pose without a synthetic reset. First editable translations retain their independent expressions.

Realizes: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance)

{{< /forge-details >}}

## Verification evidence

**10 verification obligations** · 4 functional specifications · 4 backend specifications

Snapshot: **step0119** · Qualification: **passed (stale)**

Qualified source: `180869b7b147f2b4247e4c398eb98d3f3ceeaf30`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-occurrence-editable-ir" "Editable ir" "Legacy unit" "ok" "1 passed" >}}

Inspect typed placement intent and its initial numeric rigid pose.

**Acceptance criteria**

- Parameter is retained with length unit and initial position is exact.

Verification ID: `VER-OCCURRENCE-EDITABLE-IR`

Verifies: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

Owner: unit.legacy

Test: **[TEST-OCCURRENCE-EDITABLE-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/unit/test_placement.py#L128)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_placement.py::test_symbolic_occurrence_position_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-editable-native" "Editable native" "Forge native" "ok" "1 passed" >}}

Place a linked occurrence using a length parameter, save, reopen, edit and restore.

**Acceptance criteria**

- The native matrix retains its expression, and the original and linked occurrences preserve their shared definition and independent bounds.

Verification ID: `VER-OCCURRENCE-EDITABLE-NATIVE`

Verifies: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation), [`BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION`](#bks-sc-occurrence-editable-translation)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-EDITABLE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/integration/forge/test_mirror_occurrence_native.py#L118)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_first_editable_occurrence_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-copy-pose" "Copy pose" "Backend unit" "ok" "1 passed" >}}

Plan an authored placed/rotated component, linked copy and copy-of-copy with subsequent independent source moves.

**Acceptance criteria**

- Exact copy-time pose snapshots and original authored actions survive; the untouched copy has a derived placement.

Verification ID: `VER-OCCURRENCE-COPY-POSE`

Verifies: [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose)

Owner: unit.backend

Test: **[TEST-OCCURRENCE-COPY-POSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/unit/backend/test_assembly_execution_planning.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_assembly_execution_planning.py::test_copy_pose_is_snapshotted_before_later_source_motion | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-ownership" "Ownership" "Backend unit" "ok" "4 passed" >}}

Verify observed component membership with independently corrupted tree snapshots.

**Acceptance criteria**

- Reject reparented or duplicate bodies, missing linked IDs and wrong parent membership with BACKEND_INVALID_RESPONSE.

Verification ID: `VER-OCCURRENCE-OWNERSHIP`

Verifies: [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership), [`BKS-SC-OCCURRENCE-OWNERSHIP`](#bks-sc-occurrence-ownership)

Owner: unit.backend

Test: **[TEST-OCCURRENCE-OWNERSHIP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/unit/backend/test_assembly_ownership.py#L63)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;duplicate-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;lost-copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;parent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;reparent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-deferred-native" "Deferred native" "Forge native" "ok" "1 passed" >}}

Execute the nested interleaved #487 mirror/copy reproduction; save, reopen, edit and restore height.

**Acceptance criteria**

- All definitions and copies precede captured moves; the two exact definitions retain their bodies and all three occurrences have expected bounds, volume and placement.

Verification ID: `VER-OCCURRENCE-DEFERRED-NATIVE`

Verifies: [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership), [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order), [`BKS-SC-OCCURRENCE-OWNERSHIP`](#bks-sc-occurrence-ownership)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-DEFERRED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/integration/forge/test_mirror_occurrence_native.py#L172)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_interleaved_nested_mirror_copy | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-copy-inherited-native" "Copy inherited native" "Forge native" "ok" "1 passed" >}}

Copy a placed/rotated mirrored occurrence, copy its copy, then move the earlier occurrences; save and reopen.

**Acceptance criteria**

- All three share one definition; independent copy-time positions and rotations persist, and only authored moves appear in placement results.

Verification ID: `VER-OCCURRENCE-COPY-INHERITED-NATIVE`

Verifies: [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose), [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-COPY-INHERITED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/integration/forge/test_mirror_occurrence_native.py#L281)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_untouched_linked_copy_keeps_earlier_pose | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-copy-order" "Copy order" "Forge native" "ok" "3 passed" >}}

Build two small box definitions, one mirrored, and two linked copies in three authoring orders.

**Acceptance criteria**

- All definitions and mirror commands precede linked copies, which precede captured moves; both definitions retain their bodies and all four occurrences have independent expected bounds and volume.

Verification ID: `VER-OCCURRENCE-COPY-ORDER`

Verifies: [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order), [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-COPY-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/integration/forge/test_mirror_occurrence_native.py#L352)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_unrelated_copy_order_preserves_mirrored_definition&#91;after-copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_mirror_occurrence_native.py::test_unrelated_copy_order_preserves_mirrored_definition&#91;before-copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_mirror_occurrence_native.py::test_unrelated_copy_order_preserves_mirrored_definition&#91;before-definition&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-reuse" "Instance reuse" "Frontend unit" "ok" "1 passed" >}}

Instantiate equivalent and distinct arguments after placing the first component and compare ordinary calls and copies.

**Acceptance criteria**

- Equivalent explicit instances share exact definition identity; fresh pose intent differs from copy and ordinary calls create independent definitions.

Verification ID: `VER-OCCURRENCE-INSTANCE-REUSE`

Verifies: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance)

Owner: unit.frontend

Test: **[TEST-OCCURRENCE-INSTANCE-REUSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/unit/frontend/test_component_instances.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_instances.py::test_instances_share_canonical_arguments_but_not_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-native" "Instance native" "Forge native" "ok" "1 passed" >}}

Instantiate a mirrored offset box twice, copy the rotated first occurrence and instantiate a distinct blue variant; save, reopen and edit shared height.

**Acceptance criteria**

- Four closed physical bodies occupy independently derived bounds and volumes with exact shared and separate definition memberships, RGB and material.

Verification ID: `VER-OCCURRENCE-INSTANCE-NATIVE`

Verifies: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance), [`BKS-SC-OCCURRENCE-INSTANCE`](#bks-sc-occurrence-instance), `SPEC-PRES-IMMUTABLE-FACTORY`

Owner: integration.forge

Test: **[TEST-OCCURRENCE-INSTANCE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/integration/forge/test_component_instances_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_instances_native.py::test_fresh_mirrored_instances_and_variants | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-editable" "Instance editable" "Forge native" "ok" "1 passed" >}}

Instantiate after an editable first pose; change height and spacing singly and atomically, reverse, restore and reopen.

**Acceptance criteria**

- Independent native parameter values, three shared-definition placements, exact transforms and measured geometry remain correct; native telemetry is recorded unmodified.

Verification ID: `VER-OCCURRENCE-INSTANCE-EDITABLE`

Verifies: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance), [`BKS-SC-OCCURRENCE-INSTANCE`](#bks-sc-occurrence-instance), [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-INSTANCE-EDITABLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/180869b7b147f2b4247e4c398eb98d3f3ceeaf30/tests/integration/forge/test_component_instances_native.py#L70)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_instances_native.py::test_fresh_instances_after_editable_pose_and_atomic_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d0675730c86f391167a6c411414fe3b9541fbf38/step0119/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) | Editable translation | `REQ-010`, `REQ-016` |
| [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose) | Copy pose | `REQ-010`, `REQ-016` |
| [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership) | Ownership | `REQ-009`, `REQ-016` |
| [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance) | Instance | `REQ-010`, `REQ-016` |
| [`BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION`](#bks-sc-occurrence-editable-translation) | Editable translation | [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) |
| [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order) | Realization order | [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose), [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) |
| [`BKS-SC-OCCURRENCE-OWNERSHIP`](#bks-sc-occurrence-ownership) | Ownership | [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership) |
| [`BKS-SC-OCCURRENCE-INSTANCE`](#bks-sc-occurrence-instance) | Instance | [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance) |

{{< /forge-details >}}

