---
title: "Tube family"
sidebar:
  exclude: true
excludeSearch: true
---

Create a native round hollow section.

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Tube example

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-tube-round" "Round" >}} | Round Tube composes a cylinder with an inward shell, opens both axial ends along the chosen principal axis and retains the authored outer bounds datum and symbolic dimensions. |
| {{< forge-anchor "spec-tube-rect" "Rect" >}} | RectTube composes a sharp-corner box with an inward shell opening both Z ends, preserving the outer dimensions, symbolic wall and selected datum. |
| {{< forge-anchor "spec-tube-oval" "Oval" >}} | OvalTube composes a true ellipse extrusion with a constant inward wall. The selected bounds datum remains at the authored origin and the signed extrusion and profile placement follow that datum. |
| {{< forge-anchor "spec-tube-validation" "Validation" >}} | Outer dimensions, height and wall must be positive. Round and rectangular wall thickness is below half the smallest outer section dimension. Oval width exceeds depth and wall is below the minimum radius of curvature. |
| {{< forge-anchor "spec-tube-saved-geometry" "Saved geometry" >}} | The closed material of a hollow section retains its outer bounds datum and correct wall geometry after supported saved parameter edits. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0130**

Qualified source: `01f99a81078541a8e6ada2319633df8e18f414a5`

Qualification: **passed (adopted)**

### Primitives 3D

#### Tube {#primitives3d-tube}

Compose one existing solid primitive with a native inward shell, opening both axial ends. Keep the original bounds datum.


```python
Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)
```

**Usage**

Create a hollow section.

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | mm | Required | Outer diameter.  |
| wall | Scalar | mm | Required | Radial wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) | — | Axis.Z | Principal cylinder axis.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Complete examples**

**Tube example**

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/api-examples/primitives3d.tube/1.json)

#### RectTube {#primitives3d-rect-tube}

Compose one existing solid primitive with a native inward shell, opening both axial ends. Keep the original bounds datum.


```python
RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create a hollow section.

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | mm | Required | Outer X dimension.  |
| depth | Scalar | mm | Required | Outer Y dimension.  |
| wall | Scalar | mm | Required | Positive wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Complete examples**

**RectTube example**

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/api-examples/primitives3d.rect-tube/1.json)

#### OvalTube {#primitives3d-oval-tube}

Compose an exact ellipse extrusion with an inward native shell. Width must exceed depth, and wall must be below the minimum radius of curvature. Use Tube for equal diameters.


```python
OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create a hollow section.

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | mm | Required | Outer X dimension.  |
| depth | Scalar | mm | Required | Outer Y dimension.  |
| wall | Scalar | mm | Required | Positive wall thickness.  |
| h | Scalar | mm | Required | Axial length.  |
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Outer bounds datum at the authored origin.  |

**Returns:** Shape. One hollow solid with editable native history.

**Complete examples**

**OvalTube example**

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/api-examples/primitives3d.oval-tube/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Shell {#bks-sc-tube-shell}

Use the existing exact primitive or ellipse extrusion followed by native inward solid.shell, not an approximate scaled inner ellipse or sampled polygon. Preserve the parameterized source and axial opening identities.

Realizes: [`SPEC-TUBE-ROUND`](#spec-tube-round), [`SPEC-TUBE-RECT`](#spec-tube-rect), [`SPEC-TUBE-OVAL`](#spec-tube-oval), [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry)

{{< /forge-details >}}

## Verification evidence

**6 verification obligations** · 5 functional specifications · 1 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `01f99a81078541a8e6ada2319633df8e18f414a5`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-tube-round-intent" "Round intent" "Frontend unit" "ok" "3 passed" >}}

Construct round tube on each principal axis with named dimensions and bottom datum.

**Acceptance criteria**

- ShellIR retains the correct pair of axial openings and source anchor.
- All three driving parameter names are retained.

Verification ID: `VER-TUBE-ROUND-INTENT`

Verifies: [`SPEC-TUBE-ROUND`](#spec-tube-round)

Owner: unit.frontend

Test: **[TEST-TUBE-ROUND-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/01f99a81078541a8e6ada2319633df8e18f414a5/tests/unit/frontend/test_tube_family.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_round_tube_axis_and_parameter_dependencies&#91;X-faces0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_round_tube_axis_and_parameter_dependencies&#91;Y-faces1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_round_tube_axis_and_parameter_dependencies&#91;Z-faces2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tube-rect-intent" "Rect intent" "Frontend unit" "ok" "1 passed" >}}

Inspect one rectangular tube with symbolic dimensions and noncentral datum.

**Acceptance criteria**

- ShellIR opens the two Z ends on a BoxIR retaining the exact source datum.
- Independent outer dimensions, wall and all four parameter names are retained.

Verification ID: `VER-TUBE-RECT-INTENT`

Verifies: [`SPEC-TUBE-RECT`](#spec-tube-rect)

Owner: unit.frontend

Test: **[TEST-TUBE-RECT-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/01f99a81078541a8e6ada2319633df8e18f414a5/tests/unit/frontend/test_tube_family.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_rect_tube_keeps_box_anchor_and_parameters | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tube-oval-anchor" "Oval anchor" "Frontend unit" "ok" "1 passed" >}}

Inspect one symbolic oval tube with FRONT_TOP_RIGHT datum.

**Acceptance criteria**

- The origin stays at zero and the extrusion direction is negative.
- The profile has independent expected signed X and Y offsets.

Verification ID: `VER-TUBE-OVAL-ANCHOR`

Verifies: [`SPEC-TUBE-OVAL`](#spec-tube-oval)

Owner: unit.frontend

Test: **[TEST-TUBE-OVAL-ANCHOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/01f99a81078541a8e6ada2319633df8e18f414a5/tests/unit/frontend/test_tube_family.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_oval_keeps_own_origin_and_symbolic_anchor | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tube-invalid" "Invalid" "Frontend unit" "ok" "6 passed" >}}

Exercise six invalid hollow-section requests.

**Acceptance criteria**

- Round and rectangular wall limits, oval curvature and axis limits, and zero height raise ForgeError.

Verification ID: `VER-TUBE-INVALID`

Verifies: [`SPEC-TUBE-VALIDATION`](#spec-tube-validation)

Owner: unit.frontend

Test: **[TEST-TUBE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/01f99a81078541a8e6ada2319633df8e18f414a5/tests/unit/frontend/test_tube_family.py#L69)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;circular-ellipse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;oval-curvature-limit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;rect-wall-limit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;round-wall-limit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;swapped-ellipse-axes&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;zero-height&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a5cd715ffa950180436a8bb6a82dce3a20570b4a/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-tube-factory-examples" "Tube factory examples" "Forge native" "unknown" "Unmapped" >}}

Execute each documented public factory example and measure its native result.

**Acceptance criteria**

- Each example matches its expected IR, yields one closed body and executes one native shell.
- Independent initial bounds and wall volumes agree for round, rectangular and true elliptical sections.
- Current public factory native tests are held for performance diagnosis and are not mapped as current passed evidence.

Verification ID: `VER-SC-TUBE-FACTORY-EXAMPLES`

Verifies: [`BKS-SC-TUBE-SHELL`](#bks-sc-tube-shell), [`SPEC-TUBE-ROUND`](#spec-tube-round), [`SPEC-TUBE-RECT`](#spec-tube-rect), [`SPEC-TUBE-OVAL`](#spec-tube-oval)

Owner: integration.forge

Evidence: **Unmapped**.

{{< /forge-record >}}

{{< forge-record "ver-sc-tube-factory-saved-edits" "Tube factory saved edits" "Forge native" "unknown" "Unmapped" >}}

Inspect noncentral bounds and independent wall volumes across saved public factory edits.

**Acceptance criteria**

- Round tubes on all three axes and rectangular and oval tubes retain their intended datum and geometry.
- Current public factory native tests are held for performance diagnosis and are not mapped as current passed evidence.

Verification ID: `VER-SC-TUBE-FACTORY-SAVED-EDITS`

Verifies: [`BKS-SC-TUBE-SHELL`](#bks-sc-tube-shell), [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry)

Owner: integration.forge

Evidence: **Unmapped**.

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-TUBE-ROUND`](#spec-tube-round) | Round | `REQ-013` |
| [`SPEC-TUBE-RECT`](#spec-tube-rect) | Rect | `REQ-013` |
| [`SPEC-TUBE-OVAL`](#spec-tube-oval) | Oval | `REQ-013` |
| [`SPEC-TUBE-VALIDATION`](#spec-tube-validation) | Validation | — |
| [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry) | Saved geometry | `REQ-013` |
| [`BKS-SC-TUBE-SHELL`](#bks-sc-tube-shell) | Shell | [`SPEC-TUBE-ROUND`](#spec-tube-round), [`SPEC-TUBE-RECT`](#spec-tube-rect), [`SPEC-TUBE-OVAL`](#spec-tube-oval), [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry) |

{{< /forge-details >}}

