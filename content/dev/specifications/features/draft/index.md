---
title: "Selected-face Draft"
sidebar:
  exclude: true
excludeSearch: true
---

Tilt selected planar faces around a neutral plane.

Snapshot **step0185** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Selected side draft

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-draft-selected-faces" "Selected faces" >}} | Tilt only the selected cardinal planar faces about a standard or translated neutral plane, preserving the neutral section and exact receiver. |
| {{< forge-anchor "spec-draft-parameters" "Parameters" >}} | Retain signed angle, source dimensions and translated plane parameters through saved edits. |
| {{< forge-anchor "spec-draft-validation" "Validation" >}} | Reject invalid or ambiguous face selections, invalid angles and unsupported plane or pull directions without inferring another face. |
| {{< forge-anchor "spec-draft-profile-faces" "Profile faces" >}} | Resolve each selected straight authored segment of one direct finite unrounded contour extrusion to its exact planar side face, rejecting unrelated, unsupported, or repeated selections. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

Qualification: **passed (adopted)**

### Features

#### draft {#features-draft}

Apply a signed draft angle to selected planar faces of a solid. The neutral plane fixes the section where the original dimensions are retained. The selected faces lean inward for a positive angle and outward for a negative angle along the pull direction.

Select distinct cardinal faces in the owning component's coordinates, or use body.segments&#91;"name"&#93; to select the side face made by a straight profile segment. The latter is supported on a direct one-sided extrusion of one straight, unrounded contour on a standard or offset sketch plane. A segment reference must belong to that original contour. Each selection must identify one actual planar face; selecting the same face twice is rejected.

Use a standard or translated standard neutral plane; the plane position may depend on parameters. The pull direction defaults to the plane normal, or may be reversed. Angles must be finite, nonzero and strictly between -90 and 90 degrees. SolidCraft may refuse geometry that cannot be built. Named segment selection after other body operations, curved or rounded contours, multiple regions, patterned or constrained sketches, raw points, rotated neutral planes and applied Draft repetition are not supported.


```python
shape.draft(angle_deg, *, faces, neutral_plane, pull=None)
```

**Usage**

Narrow the two side faces of a rectangular block.

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

Widen only the inclined flanks of a trapezoid toward negative X.

```python
from cbpf import Axis, Direction, Plane, Polygon2D, Sketch

with Sketch("Section", plane=Plane.YZ, offset=24) as section:
    Polygon2D(
        [
            ("bottom", (-6, 0)),
            ("right_flank", (6, 0)),
            ("top", (3, 6)),
            ("left_flank", (-3, 6)),
        ]
    )
body = section.extrude(12, dir=Direction.NEGATIVE, name="Slide")
model = body.draft(
    angle_deg=-5,
    faces=(body.segments["left_flank"], body.segments["right_flank"]),
    neutral_plane=Plane.YZ.move(x=24),
    pull=-Axis.X,
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| angle_deg | Scalar | — | Required | Signed draft angle in degrees.  |
| faces | [Faces](../../../api/geometry/#geometry-faces) &#124; SegmentReference &#124; list&#91;[Faces](../../../api/geometry/#geometry-faces) &#124; SegmentReference&#93; &#124; tuple&#91;[Faces](../../../api/geometry/#geometry-faces) &#124; SegmentReference, ...&#93; | — | Required | Distinct cardinal faces or original straight profile segment references.  |
| neutral_plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) | — | Required | Standard or translated standard plane retaining its section.  |
| pull | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; None | — | None | Direction parallel or opposite to the neutral plane normal; defaults to that normal.  |

**Returns:** Shape. The same solid with its selected faces drafted.

**Complete examples**

**Selected side draft**

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

**Inclined profile flank Draft**

```python
from cbpf import Axis, Direction, Plane, Polygon2D, Sketch

with Sketch("Section", plane=Plane.YZ, offset=24) as section:
    Polygon2D(
        [
            ("bottom", (-6, 0)),
            ("right_flank", (6, 0)),
            ("top", (3, 6)),
            ("left_flank", (-3, 6)),
        ]
    )
body = section.extrude(12, dir=Direction.NEGATIVE, name="Slide")
model = body.draft(
    angle_deg=-5,
    faces=(body.segments["left_flank"], body.segments["right_flank"]),
    neutral_plane=Plane.YZ.move(x=24),
    pull=-Axis.X,
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/examples/draft_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/features.draft/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/api-examples/features.draft/2.json)


{{< /forge-details >}}

## Verification evidence

**13 verification obligations** · 4 functional specifications · 0 backend specifications

Snapshot: **step0185** · Qualification: **passed (adopted)**

Qualified source: `28218f459fd9ce18d924a644c13a6a0638bb63b9`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-draft-intent" "Intent" "Frontend unit" "ok" "1 passed" >}}

Inspect exact receiver and symbolic angle and plane intent.

**Acceptance criteria**

- Source and angle identity, angle unit and translated plane parameter are retained.

Verification ID: `VER-DRAFT-INTENT`

Verifies: `features.draft`, [`SPEC-DRAFT-PARAMETERS`](#spec-draft-parameters)

Owner: unit.frontend

Test: **[TEST-DRAFT-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_draft.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_draft.py::test_draft_retains_angle_and_neutral_plane | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-invalid" "Invalid" "Frontend unit" "ok" "12 passed" >}}

Author invalid selections, angles, planes and directions.

**Acceptance criteria**

- ForgeError prevents invalid intent before execution.

Verification ID: `VER-DRAFT-INVALID`

Verifies: [`SPEC-DRAFT-VALIDATION`](#spec-draft-validation)

Owner: unit.frontend

Test: **[TEST-DRAFT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_draft.py#L64)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;-90-Faces.FRONT-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;0-Faces.FRONT-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-Faces.FRONT-YZ-Y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-Faces.FRONT-YZ-pull11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-Faces.FRONT-plane9-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-Faces.INNER_FRONT-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-faces5-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-faces6-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;5-front-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;90-Faces.FRONT-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;True-Faces.FRONT-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_invalid_draft&#91;nan-Faces.FRONT-YZ-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-wire" "Wire" "Backend unit" "ok" "1 passed" >}}

Translate neutral Draft intent and bind observed face and plane identities.

**Acceptance criteria**

- Exactly one solid.draft command retains its angle expression and body, face, plane and direction bindings.

Verification ID: `VER-DRAFT-WIRE`

Verifies: [`SPEC-DRAFT-SELECTED-FACES`](#spec-draft-selected-faces)

Owner: unit.backend

Test: **[TEST-DRAFT-WIRE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/backend/solidcraft/test_draft_binding.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_draft_binds_exact_receiver_faces_and_plane | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-geometry" "Geometry" "SolidCraft native" "ok" "5 passed" >}}

Measure independent rectangular prism sections and volume through saved edits.

**Acceptance criteria**

- Both selected sides change, the four other planes and receiver remain unchanged, and the neutral section retains its dimensions.
- The default pull follows the documented normal of XY, XZ and YZ.

Verification ID: `VER-DRAFT-GEOMETRY`

Verifies: [`SPEC-DRAFT-SELECTED-FACES`](#spec-draft-selected-faces), [`SPEC-DRAFT-PARAMETERS`](#spec-draft-parameters)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAFT-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_draft.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_saved_geometry&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_saved_geometry&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-DRAFT-STANDARD-PLANES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_draft.py#L164)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_standard_plane_default_pull&#91;XY-position0-faces0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_standard_plane_default_pull&#91;XZ-position1-faces1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_standard_plane_default_pull&#91;YZ-position2-faces2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-ambiguous" "Ambiguous" "SolidCraft native" "ok" "1 passed" >}}

Request a cardinal face absent on a trapezoid.

**Acceptance criteria**

- The exact face resolver refuses the absent face rather than selecting a sloping flank.

Verification ID: `VER-DRAFT-AMBIGUOUS`

Verifies: [`SPEC-DRAFT-VALIDATION`](#spec-draft-validation)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAFT-ABSENT-FACE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_draft.py#L128)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_refuses_absent_cardinal_face | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-example" "Example" "Forge native" "ok" "1 passed" >}}

Execute the documented block example and inspect its neutral IR and volume.

**Acceptance criteria**

- The closed Slide matches the independently calculated drafted volume and the committed example intent.

Verification ID: `VER-DRAFT-EXAMPLE`

Verifies: `features.draft`, [`SPEC-DRAFT-SELECTED-FACES`](#spec-draft-selected-faces)

Owner: integration.forge

Test: **[TEST-DRAFT-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_public_draft.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_draft.py::test_documented_draft_box | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-intent" "Profile intent" "Frontend unit" "ok" "1 passed" >}}

Inspect authored segment identity, serialized selection and parameter dependencies.

**Acceptance criteria**

- The exact receiver, segment names, angle, length and plane dependencies are retained.

Verification ID: `VER-DRAFT-PROFILE-INTENT`

Verifies: [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces), [`SPEC-DRAFT-PARAMETERS`](#spec-draft-parameters)

Owner: unit.frontend

Test: **[TEST-DRAFT-PROFILE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_draft.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_draft.py::test_draft_profile_references_preserve_exact_source_and_serialization | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-invalid" "Profile invalid" "Frontend unit" "ok" "7 passed" >}}

Author foreign, duplicate, raw and unsupported contour selections.

**Acceptance criteria**

- ForgeError prevents invalid intent before execution.

Verification ID: `VER-DRAFT-PROFILE-INVALID`

Verifies: [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces), [`SPEC-DRAFT-VALIDATION`](#spec-draft-validation)

Owner: unit.frontend

Test: **[TEST-DRAFT-PROFILE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/frontend/test_draft.py#L112)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;both&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;foreign&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;history&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;raw&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;rounded&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_draft.py::test_draft_invalid_profile_references&#91;vertex&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-wire" "Profile wire" "Backend unit" "ok" "1 passed" >}}

Inspect the demanded cap observations and bound Draft request.

**Acceptance criteria**

- Each selected segment demands both cap boundaries of the exact extrusion.

Verification ID: `VER-DRAFT-PROFILE-WIRE`

Verifies: [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces)

Owner: unit.backend

Test: **[TEST-DRAFT-PROFILE-WIRE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/backend/solidcraft/test_draft_binding.py#L55)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_plans_exact_cap_observations | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-observed" "Profile observed" "Backend unit" "ok" "6 passed" >}}

Resolve exact measured planar face identity and reject bad observations.

**Acceptance criteria**

- Only one exact planar face on the requested receiver is accepted.

Verification ID: `VER-DRAFT-PROFILE-OBSERVED`

Verifies: [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces), [`SPEC-DRAFT-VALIDATION`](#spec-draft-validation)

Owner: unit.backend

Test: **[TEST-DRAFT-PROFILE-OBSERVED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/unit/backend/solidcraft/test_draft_binding.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_observed_planar_face&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_observed_planar_face&#91;ambiguous&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_observed_planar_face&#91;curved&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_observed_planar_face&#91;foreign&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_observed_planar_face&#91;inexact&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_draft_binding.py::test_named_draft_observed_planar_face&#91;missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-geometry" "Profile geometry" "SolidCraft native" "ok" "2 passed" >}}

Measure negative-offset trapezoid sections and volume through saved edits.

**Acceptance criteria**

- Both selected sides change, the four other planes and unrelated solid remain unchanged.
- Length, angle and neutral plane edits preserve the independently predicted geometry.
- Four distinct named flanks and neck faces preserve the nominal key shoulder below the edge land and the independently calculated closed volume.

Verification ID: `VER-DRAFT-PROFILE-GEOMETRY`

Verifies: [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces), [`SPEC-DRAFT-PARAMETERS`](#spec-draft-parameters)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAFT-PROFILE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_draft.py#L184)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_named_negative_profile | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-DRAFT-KEY-FOUR-FACES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_draft.py#L347)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_draft_four_named_key_faces | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-example" "Profile example" "Forge native" "ok" "1 passed" >}}

Execute the documented inclined flank example and inspect its neutral IR and volume.

**Acceptance criteria**

- The closed Slide matches the committed intent and independently calculated volume.

Verification ID: `VER-DRAFT-PROFILE-EXAMPLE`

Verifies: `features.draft`, [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces)

Owner: integration.forge

Test: **[TEST-DRAFT-PROFILE-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/forge/test_public_draft.py#L38)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_draft.py::test_documented_draft_profile | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-profile-mixed" "Profile mixed" "SolidCraft native" "ok" "2 passed" >}}

Mix one named side and one distinct or identical cardinal face.

**Acceptance criteria**

- Distinct sides produce the independently calculated closed volume.
- Selecting the same actual face twice is refused before Draft.

Verification ID: `VER-DRAFT-PROFILE-MIXED`

Verifies: [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces), [`SPEC-DRAFT-VALIDATION`](#spec-draft-validation)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAFT-PROFILE-MIXED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/28218f459fd9ce18d924a644c13a6a0638bb63b9/tests/integration/backend/solidcraft/test_adapter_draft.py#L311)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_named_and_cardinal_draft&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_draft.py::test_named_and_cardinal_draft&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/31cbf7df492adb18872075631fdc0bab0226e3a0/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-DRAFT-SELECTED-FACES`](#spec-draft-selected-faces) | Selected faces | — |
| [`SPEC-DRAFT-PARAMETERS`](#spec-draft-parameters) | Parameters | — |
| [`SPEC-DRAFT-VALIDATION`](#spec-draft-validation) | Validation | — |
| [`SPEC-DRAFT-PROFILE-FACES`](#spec-draft-profile-faces) | Profile faces | — |

{{< /forge-details >}}

