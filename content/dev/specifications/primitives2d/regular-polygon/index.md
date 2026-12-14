---
title: "Regular polygon placement"
sidebar:
  exclude: true
excludeSearch: true
---

Create a regular polygon from a flat-to-flat or corner-to-corner dimension.

Snapshot **step0161** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## RegularPolygon2D

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-polygon-center-edit" "Editable center and size" >}} | A regular polygon follows the specified center coordinates and retains its selected flat-to-flat or corner-to-corner size. Each parameter-driven center coordinate and size follows its authored expression. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0161**

Qualified source: `7b177e6d655ae8ccb9b2839d631ab430e3983e0e`

Qualification: **passed (adopted)**

### Primitives 2D

#### RegularPolygon2D {#primitives2d-regular-polygon}

Create a centered polygon with equal side lengths and equal angles. Specify an even number of sides from 4 to 200. The midpoint of the first side lies along positive Y.

**Size.** Supply exactly one positive dimension: across_flats is the distance between opposite parallel sides; across_corners is the distance between opposite vertices. For example, a six-sided profile with across_flats=13 has a 13 mm distance between opposite flats. The selected size remains an editable dimension, including when a corner-to-corner size is converted to the distance from the center to a side.

**Use in a model.** Create the profile independently or inside a Sketch. Independent profiles can be reused. A curve created in a sketch can be changed only while that sketch is active; leaving the sketch completes its definition. Coordinates are relative to the selected sketch plane. The profile itself does not create a solid.

**Limitations.** The side count must be a fixed integer. Parameter-driven center coordinates and size remain editable after saving, retaining the selected size convention and orientation. Named contour references are not supported by this definition.


```python
RegularPolygon2D(*, sides, across_flats=None, across_corners=None)
```

**Usage**

Create a 10 mm extrusion.

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| sides | int | — | Required | Fixed even integer from 4 to 200.  |
| across_flats | Scalar &#124; None | — | None | Opposing flat-to-flat distance; mutually exclusive with across_corners.  |
| across_corners | Scalar &#124; None | — | None | Opposing vertex-to-vertex distance; mutually exclusive with across_flats.  |

**Returns:** RegularPolygon2D. A planar profile that can be used in a sketch or extruded.

**Complete examples**

**RegularPolygon2D**

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/examples/regular_polygon2d/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/api-examples/primitives2d.regular-polygon/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Expression-valued polygon center {#bks-sc-polygon-center-edit}

Pass the center expressions to SolidCraft and retain the selected size convention. Saved edits preserve the authored center, boundary and construction curve identities and geometric size.

Realizes: [`SPEC-POLYGON-CENTER-EDIT`](#spec-polygon-center-edit)

{{< /forge-details >}}

## Verification evidence

**1 verification obligations** · 1 functional specifications · 1 backend specifications

Snapshot: **step0161** · Qualification: **passed (adopted)**

Qualified source: `7b177e6d655ae8ccb9b2839d631ab430e3983e0e`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-sc-polygon-center-edit" "Polygon center edit" "integration.backend" "ok" "12 passed" >}}

Extrude four-, six- and eight-sided polygons by 5 mm using each size convention with a fixed or parameter-driven size of 13 mm. Save, reopen, edit both center coordinates for the hexagon, or the X or Y coordinate for the other polygons, and change a parameter-driven size to 16 mm.

**Acceptance criteria**

- All measured vertices and two construction circles agree with the analytic geometry at every edit.
- The sketch retains zero degrees of freedom and the positive-Y flat remains horizontal.
- Boundary and construction identities remain unchanged.
- The closed body's volume and bounds agree with the analytic regular polygon and extrusion depth.
- Only the authored parameters appear in the user table; edits report no errors.

Verification ID: `VER-SC-POLYGON-CENTER-EDIT`

Verifies: [`BKS-SC-POLYGON-CENTER-EDIT`](#bks-sc-polygon-center-edit)

Owner: integration.backend

Test: **[TEST-SC-POLYGON-CENTER-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/7b177e6d655ae8ccb9b2839d631ab430e3983e0e/tests/integration/backend/solidcraft/test_adapter_polygon_edits.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;False-corners-4-x&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;False-corners-6-both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;False-corners-8-y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;False-flats-4-x&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;False-flats-6-both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;False-flats-8-y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;True-corners-4-x&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;True-corners-6-both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;True-corners-8-y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;True-flats-4-x&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;True-flats-6-both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_polygon_edits.py::test_polygon_center_after_reopen&#91;True-flats-8-y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/00ed1a9ce5d9b7ed88c31af77917feb8cc3481e6/current/step0161/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-POLYGON-CENTER-EDIT`](#spec-polygon-center-edit) | Editable center and size | — |
| [`BKS-SC-POLYGON-CENTER-EDIT`](#bks-sc-polygon-center-edit) | Expression-valued polygon center | [`SPEC-POLYGON-CENTER-EDIT`](#spec-polygon-center-edit) |

{{< /forge-details >}}

