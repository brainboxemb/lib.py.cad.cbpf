---
title: "Slot profiles"
sidebar:
  exclude: true
excludeSearch: true
---

Create a curved slot from its arc center, start and sweep.

Snapshot **step0185** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## SlotArcCenter2D cut in plate

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-slot-curved-width" "Constant width of a curved profile" >}} | A curved slot has the specified full width along its centerline. With a parameter-driven centerline radius, a fixed width remains unchanged when the radius changes within the valid geometric range. The closed profile may be extruded as material or used to remove material. |
| {{< forge-anchor "spec-slot-straight-edit" "Editable straight profile points" >}} | The specified cap centers, overall ends or midpoint and cap center define the slot according to the selected constructor. Each authored parameter-driven point follows its expressions independently while a fixed point retains its coordinates and the specified width is preserved. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `8ef7707adccc65cc63d5a0b824a3167aa830fe3d`

Qualification: **passed (adopted)**

### Primitives 2D

#### SlotArcCenter2D {#primitives2d-slot-arc-center}

Define the centerline of a curved slot by the center of the circular arc and a start point on the centerline. The distance between these points defines the centerline radius.

Specify exactly one of end or sweep. The end point defines a direction from the arc center; it does not have to lie on the centerline radius. The slot follows the counterclockwise arc from the start toward that direction. Alternatively, supply a positive counterclockwise sweep in degrees.

**Width and limits.** Width is the full slot width, including the diameter of each semicircular end. It must be positive. The centerline radius must exceed half the width so the inner radius remains positive. The sweep must lie strictly between 0 and 360 degrees, and the end caps must not overlap.

**Example.** A semicircular slot with a centerline radius of 20 mm and a width of 6 mm has inner and outer radii of 17 and 23 mm. These two calls define the same outline:

- SlotArcCenter2D((0, 0), (20, 0), 6, sweep=180) - SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

**Parameter changes.** With a fixed center, a start point on its positive X radius and an explicit sweep, the radius and sweep can depend on parameters. The specified width remains constant during radius changes unless the width itself is edited. Other parameter-driven point coordinates and placements are not supported.


```python
SlotArcCenter2D(center, start, width, *, end=None, sweep=None)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| center | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the arc.  |
| start | tuple&#91;Scalar, Scalar&#93; | — | Required | Start point on the centerline.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |
| end | tuple&#91;Scalar, Scalar&#93; &#124; None | — | None | Point defining the end direction from the arc center; alternative to sweep.  |
| sweep | Scalar &#124; None | deg | None | Positive counterclockwise sweep in degrees; alternative to end.  |

**Returns:** SlotArcCenter2D. One closed planar slot profile.

**Complete examples**

**SlotArcCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/arc_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/primitives2d.slot-arc-center/1.json)

#### SlotCenterToCenter2D {#primitives2d-slot-center-to-center}

Define a straight slot by the centers of its two semicircular ends. The overall length equals the distance between those centers plus the slot width.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Either or both defining points can depend on parameters, including changes in direction. A fixed point retains its authored coordinates. Keep the defining points distinct and all dimensions within their valid ranges.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)


```python
SlotCenterToCenter2D(p0, p1, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| p0 | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the first semicircular cap.  |
| p1 | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of the second semicircular cap.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotCenterToCenter2D. One closed planar slot profile.

**Complete examples**

**SlotCenterToCenter2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/center_to_center_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/center_to_center_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/center_to_center_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/primitives2d.slot-center-to-center/1.json)

#### SlotOverall2D {#primitives2d-slot-overall}

Define a straight slot by the two outermost points along its longitudinal axis. The distance between these points is the overall length, including both semicircular ends, and must exceed the slot width.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Either or both defining points can depend on parameters, including changes in direction. A fixed point retains its authored coordinates. Keep the defining points distinct and all dimensions within their valid ranges.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)


```python
SlotOverall2D(p0, p1, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| p0 | tuple&#91;Scalar, Scalar&#93; | — | Required | First outermost axial endpoint, including the cap radius.  |
| p1 | tuple&#91;Scalar, Scalar&#93; | — | Required | Second outermost axial endpoint, including the cap radius.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotOverall2D. One closed planar slot profile.

**Complete examples**

**SlotOverall2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/overall_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/overall_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/overall_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/primitives2d.slot-overall/1.json)

#### SlotCenterPoint2D {#primitives2d-slot-center-point}

Define a straight slot by its overall midpoint and the center of one semicircular end. The opposite semicircle center is the reflection of the supplied end center about the midpoint. The end parameter does not specify the outermost endpoint.

**Dimensions.** Width is the full diameter of each semicircular end, in millimeters. The defining points are expressed in local sketch coordinates and must be distinct.

**Parameter changes.** Fixed points can define a slot in any direction. Either or both defining points can depend on parameters, including changes in direction. A fixed point retains its authored coordinates. Keep the defining points distinct and all dimensions within their valid ranges.

**Equivalent definitions.** For a slot 28 mm long and 8 mm wide, the end radii are 4 mm, the semicircle centers are (-10, 0) and (10, 0), and the outermost points are (-14, 0) and (14, 0). The following three calls produce the same outline:

- SlotCenterPoint2D((0, 0), (10, 0), 8) - SlotCenterToCenter2D((-10, 0), (10, 0), 8) - SlotOverall2D((-14, 0), (14, 0), 8)


```python
SlotCenterPoint2D(center, end, width)
```

**Usage**

Cut a slot through a plate.

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| center | tuple&#91;Scalar, Scalar&#93; | — | Required | Midpoint of the entire slot, in local sketch coordinates.  |
| end | tuple&#91;Scalar, Scalar&#93; | — | Required | Center of one semicircular cap, not the outer axial endpoint.  |
| width | Scalar | mm | Required | Positive full slot width in mm.  |

**Returns:** SlotCenterPoint2D. One closed planar slot profile.

**Complete examples**

**SlotCenterPoint2D cut in plate**

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/center_point_slot/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/center_point_slot/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/center_point_slot/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/primitives2d.slot-center-point/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Retain the width of an editable arc slot {#bks-sc-slot-curved-width}

The saved sketch retains the authored radius expression, width and sweep. Changing the radius input after reopening updates the centerline and both boundary arcs without changing cap radii or rotating the profile.

Realizes: [`SPEC-SLOT-CURVED-WIDTH`](#spec-slot-curved-width)

#### solidcraft · Direct parameter-driven slot placement {#bks-sc-slot-direct-edit}

Use expression-valued cap centers or midpoint and cap center in the SolidCraft slot creator. For overall ends, derive the cap centers from the signed direction and half width before creating the slot. Drive a literal width explicitly and retain a parameter-driven width without duplicating dimensions. Do not add a separate orientation, length or midpoint dimension to placed points. For a wholly fixed cap or midpoint, fix only its returned point identity.

Realizes: [`SPEC-SLOT-STRAIGHT-EDIT`](#spec-slot-straight-edit)

{{< /forge-details >}}

## Verification evidence

**2 verification obligations** · 2 functional specifications · 2 backend specifications

Snapshot: **step0185** · Qualification: **passed (adopted)**

Qualified source: `8ef7707adccc65cc63d5a0b824a3167aa830fe3d`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-sc-slot-curved-width" "Slot curved width" "integration.backend" "ok" "1 passed" >}}

Extrude a neutral arc slot with a derived 5.8 mm centerline radius, 2 mm literal width and 270 degree sweep by 12 mm. Save, reopen and change the interference parameter to increase the radius to 5.85 mm.

**Acceptance criteria**

- The sketch is fully constrained and has no failing constraints at both radii.
- The centerline stays centered at the origin with endpoints on positive X and negative Y.
- The four boundary arcs have radii 1, 1, 4.8, 6.8 mm initially and 1, 1, 4.85, 6.85 mm after the edit.
- The cap centers coincide with the corresponding centerline endpoints.
- Exactly one closed body has volume 12 times the sum of the 270 degree centerline length times width and the area of a 1 mm radius circle.
- Only the two authored length parameters appear in the user parameter table; the edit reports no errors.

Verification ID: `VER-SC-SLOT-CURVED-WIDTH`

Verifies: [`BKS-SC-SLOT-CURVED-WIDTH`](#bks-sc-slot-curved-width)

Owner: integration.backend

Test: **[TEST-SC-SLOT-CURVED-WIDTH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_slot_edits.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_curved_slot_literal_width_after_reopen | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-slot-direct-edit" "Slot direct edit" "integration.backend" "ok" "18 passed" >}}

Extrude all three slot conventions with independently parameter-driven points or one fixed and one parameter-driven point, with either literal or parameter-driven width. Reopen, edit the coordinates through positive and negative values and edit the parameter-driven width.

**Acceptance criteria**

- One dimensioned draw command, with at most one fix for a wholly literal cap or midpoint; no separate orientation or length command.
- Both cap centers, radii and tangent-line lengths follow the authored convention at every edit.
- The sketch has zero degrees of freedom and no failing constraints; all four boundary identities survive reopening and edits.
- One closed body has the analytic stadium area times 5 mm extrusion depth.
- The user parameter inventory contains only the authored point and width inputs; edits report no errors.

Verification ID: `VER-SC-SLOT-DIRECT-EDIT`

Verifies: [`BKS-SC-SLOT-DIRECT-EDIT`](#bks-sc-slot-direct-edit)

Owner: integration.backend

Test: **[TEST-SC-SLOT-DIRECT-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_slot_edits.py#L57)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;both-False-center_point&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;both-False-center_to_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;both-False-overall&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;both-True-center_point&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;both-True-center_to_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;both-True-overall&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;first-False-center_point&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;first-False-center_to_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;first-False-overall&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;first-True-center_point&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;first-True-center_to_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;first-True-overall&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;second-False-center_point&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;second-False-center_to_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;second-False-overall&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;second-True-center_point&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;second-True-center_to_center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_slot_edits.py::test_direct_slot_points_after_reopen&#91;second-True-overall&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SLOT-CURVED-WIDTH`](#spec-slot-curved-width) | Constant width of a curved profile | — |
| [`SPEC-SLOT-STRAIGHT-EDIT`](#spec-slot-straight-edit) | Editable straight profile points | — |
| [`BKS-SC-SLOT-CURVED-WIDTH`](#bks-sc-slot-curved-width) | Retain the width of an editable arc slot | [`SPEC-SLOT-CURVED-WIDTH`](#spec-slot-curved-width) |
| [`BKS-SC-SLOT-DIRECT-EDIT`](#bks-sc-slot-direct-edit) | Direct parameter-driven slot placement | [`SPEC-SLOT-STRAIGHT-EDIT`](#spec-slot-straight-edit) |

{{< /forge-details >}}

