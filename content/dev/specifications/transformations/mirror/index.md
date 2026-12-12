---
title: "Body and applied feature mirror"
sidebar:
  exclude: true
excludeSearch: true
---

Reflect a body or selected applied features across a plane.

Snapshot **step0153** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Mirror an asymmetric body

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-bmirror-plane" "Plane" >}} | Reflect one shape across the named XY, XZ or YZ plane through its owning component origin. Do not reflect component or occurrence placements. |
| {{< forge-anchor "spec-bmirror-owner" "Owner" >}} | The reflected shape replaces the authored root and remains in the same component. Preserve the immutable source intent; reject non-plane and cross-component requests. |
| {{< forge-anchor "spec-bmirror-history" "History" >}} | The original shape remains in native feature history but not as an extra final material body. Subsequent supported transformations act on the reflected result. |
| {{< forge-anchor "spec-fmirror-source" "Source" >}} | With an explicit source or completed named-feature handle, reflect selected exact applied operations on the same receiver in timeline order. Retain the originals. Reject ambiguous, empty, duplicate, unavailable, foreign-owner or conflicting selections and independent body history. |
| {{< forge-anchor "spec-fmirror-ir" "Ir" >}} | Encode a feature mirror as a typed plane and nonempty distinct receiver-history offsets on the complete preceding receiver, normalized oldest first. Preserve receiver origin, name, same-body continuity and symbolic dependencies. Existing body mirror and pattern formats remain unchanged. |
| {{< forge-anchor "spec-fmirror-scope" "Scope" >}} | Direct feature mirror supports applied cuts and associated fillets or chamfers. Applied repeat sources follow SPEC-SOLPAT-RECURSIVE; supported composed cut spans and complete cylinder join/cut groups follow SPEC-SOLPAT-SPAN. Other additive groups, arbitrary multi-command sources and sheet-metal continuation remain outside the supported mirror scope. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0153**

Qualified source: `9b49b9713563a002d48ca6191a43db79a4ddf3f5`

Qualification: **passed**

### Transformations

#### mirror {#transformations-mirror}

**Whole-body mirror.** Without a source or feature selector, reflect one solid across a standard Plane or a ConstructionPlane. The reflection plane is defined in the body's owning component coordinate system. For example, Plane.YZ reflects the X coordinate while leaving Y and Z unchanged.

The reflected solid replaces the source in the final model. The source remains in the SolidCraft feature history. To retain both solids, copy the source before reflecting it.

**Applied feature mirror.** Supply the exact applied Hole, cut or modifier result, or a sequence of distinct sources. The original and reflected features remain on the same body. Use the completed named Feature handle instead of source if desired; do not combine both selectors. The selected operations are reflected in their original order.

**Limitations.** The supported feature mirror cases are applied cuts and associated fillets or chamfers. An earlier applied pattern or feature mirror can be selected as one source, referring only to its generated members. Include the original operations explicitly to mirror them as well. An explicitly selected unnamed cylinder/cone cutter union retains its complete cut span. A complete cylinder join followed by cut(s) and optional modifiers can also be reflected. Other additive groups, arbitrary composite tools and independent copied body histories are not supported. The operation reflects geometry, not component or occurrence placement.


```python
shape.mirror(plane, *, source=None, feature=None)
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

Reflect an applied hole and its upper chamfer while retaining the original.

```python
from cbpf import Box, Hole, Plane

plate = Box(120, 100, 10)
hole = Hole(d=8).on(plate.top, x=20, y=15)
cut = plate + hole
beveled = cut.chamfer(1, edges=[(24, 15, 5)])
model = beveled.mirror(Plane.YZ, source=[hole, beveled])
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) | — | Required | Reflection plane in the owning coordinate system. Standard or transformed Plane. |
| source | Shape &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied source or sequence of distinct operation sources; omit for whole-body reflection.  |
| feature | Feature &#124; None | — | None | Completed named feature handle; mutually exclusive with source.  |

**Returns:** Shape. Reflected body or the same receiver with reflected applied features; source history is preserved.

**Complete examples**

**Mirror an asymmetric body**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

**Mirror an applied cutter on the same body**

```python
from cbpf import Box, Cylinder, Plane

plate = Box(60, 40, 10)
cutter = Cylinder(d=8, h=20).move(x=15, y=8)
cut = plate - cutter
model = cut.mirror(Plane.YZ, source=cutter)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/mirror_shape/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/examples/stub_mirror_shape/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/api-examples/transformations.mirror/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/api-examples/transformations.mirror/2.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · History {#bks-sc-bmirror-history}

Create the native reflected body from the observed source, remove the source from final material and retain the mirror and remove features. Reject invalid or ambiguous observed result identities. Only the exact live result of the immediately preceding mirror of the removed source may also be reported changed, with no new body and no unrelated change.

Realizes: [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane)

#### solidcraft · Effect {#bks-sc-fmirror-effect}

Bind exact observed feature identities in timeline order to solid.mirror feature mode with the authored owner-local plane. Require one changed receiver, no created or removed body, and a valid mirror feature identity. If every selected repeat has an initially empty generated set, require unchanged geometry inventory and a valid editable mirror history feature instead. Do not copy or remove the receiver or reconstruct independent tool bodies.

Realizes: [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source), [`SPEC-FMIRROR-IR`](#spec-fmirror-ir), [`SPEC-FMIRROR-SCOPE`](#spec-fmirror-scope)

{{< /forge-details >}}

## Verification evidence

**19 verification obligations** · 6 functional specifications · 2 backend specifications

Snapshot: **step0153** · Qualification: **passed**

Qualified source: `9b49b9713563a002d48ca6191a43db79a4ddf3f5`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-bmirror-intent" "Intent" "Frontend unit" "ok" "3 passed" >}}

Reflect a translated Box across each named plane.

**Acceptance criteria**

- The neutral mirror intent, three independently expected origins, unchanged source and later move IR agree.

Verification ID: `VER-BMIRROR-INTENT`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane), [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner)

Owner: unit.frontend

Test: **[TEST-BMIRROR-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_body_mirror_intent.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_origin_and_immutable_source&#91;XY-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_origin_and_immutable_source&#91;XZ-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_origin_and_immutable_source&#91;YZ-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-root" "Root" "Frontend unit" "ok" "1 passed" >}}

Author a Box and mirror it in root collection.

**Acceptance criteria**

- Only the reflected root remains.

Verification ID: `VER-BMIRROR-ROOT`

Verifies: [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner)

Owner: unit.frontend

Test: **[TEST-BMIRROR-ROOT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_body_mirror_intent.py#L33)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_mirror_replaces_root | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-invalid-plane" "Invalid plane" "Frontend unit" "ok" "1 passed" >}}

Request a string instead of a named Plane.

**Acceptance criteria**

- ForgeError names the named-plane requirement.

Verification ID: `VER-BMIRROR-INVALID-PLANE`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane)

Owner: unit.frontend

Test: **[TEST-BMIRROR-INVALID-PLANE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_body_mirror_intent.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_invalid_mirror_plane | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-foreign-owner" "Foreign owner" "Frontend unit" "ok" "1 passed" >}}

Try to mirror a body from another component.

**Acceptance criteria**

- ForgeError names the same-component requirement.

Verification ID: `VER-BMIRROR-FOREIGN-OWNER`

Verifies: [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner)

Owner: unit.frontend

Test: **[TEST-BMIRROR-FOREIGN-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_body_mirror_intent.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_body_mirror_intent.py::test_cross_component_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-bmirror-invalid-result" "Bmirror invalid result" "Source integration" "ok" "4 passed" >}}

Execute four modified scripted native response fixtures.

**Acceptance criteria**

- ForgeError is raised for invalid created or removed body identities. This is simulated connector evidence, not native execution.

Verification ID: `VER-SC-BMIRROR-INVALID-RESULT`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: integration.source

Test: **[TEST-SC-BMIRROR-INVALID-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/integration/source/test_body_transformations.py#L27)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;4-changes0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/integration.xml) |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;4-changes1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/integration.xml) |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;5-changes2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/integration.xml) |
| tests/integration/source/test_body_transformations.py::test_invalid_mirror_results&#91;5-changes3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-bmirror-native-examples" "Bmirror native examples" "Legacy native" "ok" "5 passed" >}}

Execute the five retained native mirror examples, including asymmetric hole and downstream probe.

**Acceptance criteria**

- One closed body, exact independent bounds and volume, returned body identity and expected native mirror/remove command sequence agree. Two created native feature identities and exact command trace are retained.

Verification ID: `VER-SC-BMIRROR-NATIVE-EXAMPLES`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane), [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: native.legacy

Test: **[TEST-SC-BMIRROR-NATIVE-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/native_legacy/test_solidcraft.py#L459)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_hole_probe-mirror_hole_probe/model.py-23497.345175425635-minimum10-maximum10-5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_move-mirror_move/model.py-6000-minimum8-maximum8-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_shape-mirror_shape/model.py-23497.345175425635-minimum9-maximum9-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_xy-mirror_xy/model.py-6000-minimum6-maximum6-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |
| tests/native_legacy/test_solidcraft.py::test_real_solidcraft_mirror&#91;mirror_xz-mirror_xz/model.py-6000-minimum7-maximum7-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-occurrence-placement" "Occurrence placement" "Forge native" "ok" "1 passed" >}}

Observe an independently placed component occurrence and reflect an owned body.

**Acceptance criteria**

- Occurrence placement stays unchanged and reflected local geometry is measured. No mapped existing test proves this independently.

Verification ID: `VER-BMIRROR-OCCURRENCE-PLACEMENT`

Verifies: [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane)

Owner: integration.forge

Test: **[TEST-BMIRROR-OCCURRENCE-PLACEMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/integration/forge/test_mirror_occurrence_native.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_mirror_inside_independently_placed_occurrences | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-dependent-result" "Dependent result" "Backend unit" "ok" "1 passed" >}}

Validate a native remove observation with an exact surviving dependent mirror.

**Acceptance criteria**

- Accept only the known live mirror change; reject unrelated changed, removed or newly created bodies and invalid dependencies.

Verification ID: `VER-BMIRROR-DEPENDENT-RESULT`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: unit.backend

Test: **[TEST-BMIRROR-DEPENDENT-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/backend/test_native_result_contracts.py#L318)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_native_result_contracts.py::test_exact_dependent_mirror_remove_observation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-dependent-native" "Dependent native" "Forge native" "ok" "1 passed" >}}

Reflect an offset parametric solid in a nested component with another live body and explicit appearance; reopen and edit thickness.

**Acceptance criteria**

- The original source is removed, mirrored identity remains live, unrelated body is unchanged and independent volume and bounds agree after saved edits.

Verification ID: `VER-BMIRROR-DEPENDENT-NATIVE`

Verifies: [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: integration.forge

Test: **[TEST-BMIRROR-DEPENDENT-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/integration/forge/test_mirror_occurrence_native.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_dependent_mirror_removal_with_appearance | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-exact-plan" "Exact plan" "Backend unit" "ok" "1 passed" >}}

Plan a named box, its mirror and a later relative move using neutral IR.

**Acceptance criteria**

- The independent expected typed plan retains the historical rename, exact native mirror/remove adjacency, expected physical name, source index and survivor index.

Verification ID: `VER-BMIRROR-EXACT-PLAN`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: unit.backend

Test: **[TEST-BMIRROR-EXACT-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/backend/test_operation_plan_values.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_operation_plan_values.py::test_named_mirror_plan_preserves_exact_source_and_survivor | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-bmirror-pure-result" "Pure result" "Backend unit" "ok" "1 passed" >}}

Supply a native removal response that changes an unrelated body despite a known mirror survivor.

**Acceptance criteria**

- Pure validation rejects the unexplained native effect without any runtime query.

Verification ID: `VER-BMIRROR-PURE-RESULT`

Verifies: [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history)

Owner: unit.backend

Test: **[TEST-BMIRROR-PURE-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/backend/test_native_result_contracts.py#L127)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_native_result_contracts.py::test_dependent_mirror_removal_cannot_change_an_unrelated_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-source" "Source" "Frontend unit" "ok" "4 passed" >}}

Reflect the exact hole and dependent modifier using both selection orders.

**Acceptance criteria**

- Exact receiver snapshots and canonical offsets agree; source origin and same-body continuity are preserved; one authored root remains.

Verification ID: `VER-FMIRROR-SOURCE`

Verifies: [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source), [`SPEC-FMIRROR-IR`](#spec-fmirror-ir)

Owner: unit.frontend

Test: **[TEST-FMIRROR-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_applied_feature_mirror.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_preserves_exact_operation_group&#91;False-chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_preserves_exact_operation_group&#91;False-fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_preserves_exact_operation_group&#91;True-chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_preserves_exact_operation_group&#91;True-fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-named" "Named" "Frontend unit" "ok" "3 passed" >}}

Select an earlier cut by operand, exact result or completed named handle.

**Acceptance criteria**

- All three select only the cut at its exact receiver-history offset, not the later modifier.

Verification ID: `VER-FMIRROR-NAMED`

Verifies: [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source)

Owner: unit.frontend

Test: **[TEST-FMIRROR-NAMED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_applied_feature_mirror.py#L54)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_selects_one_exact_earlier_cut&#91;named&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_selects_one_exact_earlier_cut&#91;operand&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_direct_mirror_selects_one_exact_earlier_cut&#91;result&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-invalid" "Invalid" "Frontend unit" "ok" "4 passed" >}}

Select empty, duplicate, unapplied or conflicting sources.

**Acceptance criteria**

- INVALID_FEATURE is raised and the authored roots are unchanged.

Verification ID: `VER-FMIRROR-INVALID`

Verifies: [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source)

Owner: unit.frontend

Test: **[TEST-FMIRROR-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/frontend/test_applied_feature_mirror.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_applied_feature_mirror.py::test_invalid_mirror_selection_preserves_roots&#91;alias&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_invalid_mirror_selection_preserves_roots&#91;conflict&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_invalid_mirror_selection_preserves_roots&#91;empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/frontend/test_applied_feature_mirror.py::test_invalid_mirror_selection_preserves_roots&#91;unapplied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-ir" "Ir" "IR unit" "ok" "2 passed" >}}

Construct direct feature mirror IR with both source orders and inspect the serialized geometry.

**Acceptance criteria**

- The exact selected snapshots, same-receiver continuity, unchanged origin and canonical offsets agree.

Verification ID: `VER-FMIRROR-IR`

Verifies: [`SPEC-FMIRROR-IR`](#spec-fmirror-ir)

Owner: unit.ir

Test: **[TEST-FMIRROR-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/ir/test_feature_mirror_ir.py#L30)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_normalizes_exact_operations&#91;refs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_normalizes_exact_operations&#91;refs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-ir-invalid" "Ir invalid" "IR unit" "ok" "7 passed" >}}

Construct invalid direct mirror offset tuples.

**Acceptance criteria**

- Malformed, duplicate and unavailable references raise INVALID_FEATURE before backend use.

Verification ID: `VER-FMIRROR-IR-INVALID`

Verifies: [`SPEC-FMIRROR-IR`](#spec-fmirror-ir)

Owner: unit.ir

Test: **[TEST-FMIRROR-IR-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/ir/test_feature_mirror_ir.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/ir/test_feature_mirror_ir.py::test_feature_mirror_ir_rejects_malformed_refs&#91;refs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-response" "Response" "Backend unit" "ok" "6 passed" >}}

Execute direct cut mirror through independently scripted transport replies.

**Acceptance criteria**

- The observed cut name is bound exactly; valid result retains one receiver; unexpected new/removed/foreign/unchanged body effects and invalid feature identity are rejected. Simulated evidence only.

Verification ID: `VER-FMIRROR-RESPONSE`

Verifies: [`BKS-SC-FMIRROR-EFFECT`](#bks-sc-fmirror-effect)

Owner: unit.backend

Test: **[TEST-FMIRROR-RESPONSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/unit/backend/test_feature_mirror_response.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_feature_mirror_response.py::test_direct_cut_mirror_uses_observed_feature_identity&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/backend/test_feature_mirror_response.py::test_direct_cut_mirror_uses_observed_feature_identity&#91;created&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/backend/test_feature_mirror_response.py::test_direct_cut_mirror_uses_observed_feature_identity&#91;feature-id&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/backend/test_feature_mirror_response.py::test_direct_cut_mirror_uses_observed_feature_identity&#91;foreign&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/backend/test_feature_mirror_response.py::test_direct_cut_mirror_uses_observed_feature_identity&#91;removed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |
| tests/unit/backend/test_feature_mirror_response.py::test_direct_cut_mirror_uses_observed_feature_identity&#91;unchanged&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-geometry" "Geometry" "SolidCraft native" "ok" "2 passed" >}}

Execute and reopen a mirrored through hole with chamfer or fillet; edit the saved dimensions.

**Acceptance criteria**

- One closed plate has the two exact bore stations, independent volume and bounds, modified upper rings and sharp lower rings. One seed hole and one mirror use the observed feature identities. No body removal. Saved edits and restoration agree.

Verification ID: `VER-FMIRROR-GEOMETRY`

Verifies: [`SPEC-FMIRROR-SCOPE`](#spec-fmirror-scope), [`BKS-SC-FMIRROR-EFFECT`](#bks-sc-fmirror-effect)

Owner: integration.backend.solidcraft

Test: **[TEST-FMIRROR-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_direct_feature_mirror&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_direct_feature_mirror&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-fmirror-public-example" "Public example" "Forge native" "ok" "1 passed" >}}

Load the documented cutter mirror example through Forge and execute it.

**Acceptance criteria**

- Expected IR, one closed plate, two exact cylindrical bores, independent volume and bounds agree; one feature-mode mirror and no body removal. Retain IR, execution, measurement and preview evidence.

Verification ID: `VER-FMIRROR-PUBLIC-EXAMPLE`

Verifies: [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source), [`SPEC-FMIRROR-IR`](#spec-fmirror-ir), [`BKS-SC-FMIRROR-EFFECT`](#bks-sc-fmirror-effect)

Owner: integration.forge

Test: **[TEST-FMIRROR-PUBLIC-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9b49b9713563a002d48ca6191a43db79a4ddf3f5/tests/integration/forge/test_shape_patterns_native.py#L73)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_feature_mirror_example | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/515867ddbec5ba11fdd71c511fa670af176ff57e/current/step0153/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane) | Plane | — |
| [`SPEC-BMIRROR-OWNER`](#spec-bmirror-owner) | Owner | — |
| [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history) | History | — |
| [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source) | Source | — |
| [`SPEC-FMIRROR-IR`](#spec-fmirror-ir) | Ir | — |
| [`SPEC-FMIRROR-SCOPE`](#spec-fmirror-scope) | Scope | — |
| [`BKS-SC-BMIRROR-HISTORY`](#bks-sc-bmirror-history) | History | [`SPEC-BMIRROR-HISTORY`](#spec-bmirror-history), [`SPEC-BMIRROR-PLANE`](#spec-bmirror-plane) |
| [`BKS-SC-FMIRROR-EFFECT`](#bks-sc-fmirror-effect) | Effect | [`SPEC-FMIRROR-SOURCE`](#spec-fmirror-source), [`SPEC-FMIRROR-IR`](#spec-fmirror-ir), [`SPEC-FMIRROR-SCOPE`](#spec-fmirror-scope) |

{{< /forge-details >}}

