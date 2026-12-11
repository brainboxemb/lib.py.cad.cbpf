---
title: "Body mirror"
sidebar:
  exclude: true
excludeSearch: true
---

Reflect a body across a plane.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Mirror an asymmetric body

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-bmirror-plane" "Plane" >}} | Reflect one shape across the named XY, XZ or YZ plane through its owning component origin. Do not reflect component or occurrence placements. |
| {{< forge-anchor "spec-bmirror-owner" "Owner" >}} | The reflected shape replaces the authored root and remains in the same component. Preserve the immutable source intent; reject non-plane and cross-component requests. |
| {{< forge-anchor "spec-bmirror-history" "History" >}} | The original shape remains in native feature history but not as an extra final material body. Subsequent supported transformations act on the reflected result. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Qualification: **passed (adopted)**

### Transformations

#### mirror {#transformations-mirror}

Reflect one solid across a standard Plane or a ConstructionPlane. The reflection plane is defined in the body's owning component coordinate system. For example, Plane.YZ reflects the X coordinate while leaving Y and Z unchanged.

The reflected solid replaces the source in the final model. The source remains in the SolidCraft feature history. To retain both solids, copy the source before reflecting it.

The operation reflects body geometry, not the placement of a component or occurrence.


```python
shape.mirror(plane)
```

**Usage**

Reflect an asymmetric shape across YZ.

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

Reflect an independent copy across the diagonal x=y.

```python
from cbpf import Box, Plane

seed = Box(4, 2, 6, name="Seed").move(x=10, y=2)
diagonal = Plane.XZ.rotate(z=45)
model = seed.copy(name="Reflected").mirror(diagonal)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) | — | Required | Reflection plane in the owning coordinate system. Standard or transformed Plane. |

**Returns:** Shape. The reflected shape with source history preserved.

**Complete examples**

**Mirror an asymmetric body**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/transformations.mirror/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · History {#bks-sc-bmirror-history}

Create the native reflected body from the observed source, remove the source from final material and retain the mirror and remove features. Reject invalid or ambiguous observed result identities. Only the exact live result of the immediately preceding mirror of the removed source may also be reported changed, with no new body and no unrelated change.

Realizes: [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane)

{{< /forge-details >}}

## Verification evidence

**11 verification obligations** · 3 functional specifications · 1 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-bmirror-intent" "Intent" "Frontend unit" "ok" "3 passed" >}}

Reflect a translated Box across each named plane.

**Acceptance criteria**

- The neutral mirror intent, three independently expected origins, unchanged source and later move IR agree.

Verification ID: `VER-BMIRROR-INTENT`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane), [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner)

Owner: unit.frontend

Test: **[TEST-BMIRROR-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_body_mirror_intent.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_origin_and_immutable_source&#91;XY-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_origin_and_immutable_source&#91;XZ-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_origin_and_immutable_source&#91;YZ-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-root" "Root" "Frontend unit" "ok" "1 passed" >}}

Author a Box and mirror it in root collection.

**Acceptance criteria**

- Only the reflected root remains.

Verification ID: `VER-BMIRROR-ROOT`

Verifies: [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner)

Owner: unit.frontend

Test: **[TEST-BMIRROR-ROOT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_body_mirror_intent.py#L33)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_replaces_root | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-invalid-plane" "Invalid plane" "Frontend unit" "ok" "1 passed" >}}

Request a string instead of a named Plane.

**Acceptance criteria**

- ForgeError names the named-plane requirement.

Verification ID: `VER-BMIRROR-INVALID-PLANE`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane)

Owner: unit.frontend

Test: **[TEST-BMIRROR-INVALID-PLANE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_body_mirror_intent.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_invalid_mirror_plane | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-foreign-owner" "Foreign owner" "Frontend unit" "ok" "1 passed" >}}

Try to mirror a body from another component.

**Acceptance criteria**

- ForgeError names the same-component requirement.

Verification ID: `VER-BMIRROR-FOREIGN-OWNER`

Verifies: [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner)

Owner: unit.frontend

Test: **[TEST-BMIRROR-FOREIGN-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_body_mirror_intent.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_cross_component_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-bmirror-invalid-result" "Bmirror invalid result" "Source integration" "ok" "4 passed" >}}

Execute four modified scripted native response fixtures.

**Acceptance criteria**

- ForgeError is raised for invalid created or removed body identities. This is simulated connector evidence, not native execution.

Verification ID: `VER-SC-BMIRROR-INVALID-RESULT`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: integration.source

Test: **[TEST-SC-BMIRROR-INVALID-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/source/test_body_transformations.py#L27)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;4-changes0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;4-changes1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;5-changes2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;5-changes3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-bmirror-native-examples" "Bmirror native examples" "Legacy native" "ok" "5 passed" >}}

Execute the five retained native mirror examples, including asymmetric hole and downstream probe.

**Acceptance criteria**

- One closed body, exact independent bounds and volume, returned body identity and expected native mirror/remove command sequence agree. Two created native feature identities and exact command trace are retained.

Verification ID: `VER-SC-BMIRROR-NATIVE-EXAMPLES`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane), [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: native.legacy

Test: **[TEST-SC-BMIRROR-NATIVE-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/native_legacy/test_solidcraft.py#L459)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_hole_probe-mirror_hole_probe/model.py-23497.345175425635-minimum10-maximum10-5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_move-mirror_move/model.py-6000-minimum8-maximum8-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_shape-mirror_shape/model.py-23497.345175425635-minimum9-maximum9-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_xy-mirror_xy/model.py-6000-minimum6-maximum6-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_xz-mirror_xz/model.py-6000-minimum7-maximum7-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-occurrence-placement" "Occurrence placement" "Forge native" "ok" "1 passed" >}}

Observe an independently placed component occurrence and reflect an owned body.

**Acceptance criteria**

- Occurrence placement stays unchanged and reflected local geometry is measured. No mapped existing test proves this independently.

Verification ID: `VER-BMIRROR-OCCURRENCE-PLACEMENT`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane)

Owner: integration.forge

Test: **[TEST-BMIRROR-OCCURRENCE-PLACEMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_mirror_occurrence_native.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_mirror_inside_independently_placed_occurrences | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-dependent-result" "Dependent result" "Backend unit" "ok" "1 passed" >}}

Validate a native remove observation with an exact surviving dependent mirror.

**Acceptance criteria**

- Accept only the known live mirror change; reject unrelated changed, removed or newly created bodies and invalid dependencies.

Verification ID: `VER-BMIRROR-DEPENDENT-RESULT`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: unit.backend

Test: **[TEST-BMIRROR-DEPENDENT-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/backend/test_native_result_contracts.py#L317)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_native_result_contracts.py::test_exact_dependent_mirror_remove_observation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-dependent-native" "Dependent native" "Forge native" "ok" "1 passed" >}}

Reflect an offset parametric solid in a nested component with another live body and explicit appearance; reopen and edit thickness.

**Acceptance criteria**

- The original source is removed, mirrored identity remains live, unrelated body is unchanged and independent volume and bounds agree after saved edits.

Verification ID: `VER-BMIRROR-DEPENDENT-NATIVE`

Verifies: [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: integration.forge

Test: **[TEST-BMIRROR-DEPENDENT-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/integration/forge/test_mirror_occurrence_native.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_dependent_mirror_removal_with_appearance | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-exact-plan" "Exact plan" "Backend unit" "ok" "1 passed" >}}

Plan a named box, its mirror and a later relative move using neutral IR.

**Acceptance criteria**

- The independent expected typed plan retains the historical rename, exact native mirror/remove adjacency, expected physical name, source index and survivor index.

Verification ID: `VER-BMIRROR-EXACT-PLAN`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: unit.backend

Test: **[TEST-BMIRROR-EXACT-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/backend/test_operation_plan_values.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_operation_plan_values.py::test_named_mirror_plan_preserves_exact_source_and_survivor | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-pure-result" "Pure result" "Backend unit" "ok" "1 passed" >}}

Supply a native removal response that changes an unrelated body despite a known mirror survivor.

**Acceptance criteria**

- Pure validation rejects the unexplained native effect without any runtime query.

Verification ID: `VER-BMIRROR-PURE-RESULT`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: unit.backend

Test: **[TEST-BMIRROR-PURE-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/backend/test_native_result_contracts.py#L126)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_native_result_contracts.py::test_dependent_mirror_removal_cannot_change_an_unrelated_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane) | Plane | — |
| [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner) | Owner | — |
| [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history) | History | — |
| [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history) | History | [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane) |

{{< /forge-details >}}

