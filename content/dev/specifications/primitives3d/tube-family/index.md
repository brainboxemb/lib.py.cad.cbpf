---
title: "Tube family"
sidebar:
  exclude: true
excludeSearch: true
---

Create a circular tube with both ends open.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Circular tube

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

Snapshot: **step0137**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Qualification: **passed (adopted)**

### Primitives 3D

#### Tube {#primitives3d-tube}

Create a round hollow section with a constant wall thickness and both ends open. The outer diameter and axial length define the outside of the tube; the wall thickness is measured radially inward.

**Dimensions.** All dimensions are in millimeters and must be positive. The wall thickness must be less than half the outer diameter. For example, an outer diameter of 40 mm and a wall thickness of 2 mm give an inner diameter of 36 mm.

**Axis and origin.** Select Axis.X, Axis.Y or Axis.Z to orient the tube. Anchor selects a point on the outer bounding box as the local origin. The wall is formed inward without changing the outside dimensions or the selected origin.


```python
Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)
```

**Usage**

Create a circular tube with both ends open.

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
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape. One hollow solid with editable dimensions.

**Complete examples**

**Circular tube**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/primitives3d.tube/1.json)

#### RectTube {#primitives3d-rect-tube}

Create a hollow rectangular section with sharp corners, constant wall thickness and openings at both ends.

**Dimensions.** Width and depth are the outer dimensions along X and Y. The length h is measured along Z. All dimensions must be positive, and the wall thickness must be less than half the smaller outer dimension.

For an 80 × 50 mm section with a 2 mm wall, the opening measures 76 × 46 mm. The outside dimensions are unchanged by forming the wall inward.

**Origin.** Anchor selects a point on the outer bounding box as the local origin.


```python
RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create a rectangular tube with both ends open.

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
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape. One hollow solid with editable dimensions.

**Complete examples**

**Rectangular tube**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/primitives3d.rect-tube/1.json)

#### OvalTube {#primitives3d-oval-tube}

Create a hollow section with an elliptical outer cross-section and a constant inward wall thickness. Both ends are open along Z.

**Dimensions.** Width and depth are the full outer dimensions along X and Y. Width must exceed depth; use Tube for a circular section. All dimensions must be positive.

The wall thickness must be less than the smallest radius of curvature of the outer ellipse, calculated as depth² / (2 × width). This prevents the inward offset from collapsing at the ends of the major axis. The inner boundary is an inward offset of the ellipse, not a smaller ellipse.

**Origin.** Anchor selects a point on the outer bounding box as the local origin.


```python
OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)
```

**Usage**

Create an elliptical tube with constant wall thickness.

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
| anchor | [Anchor](../../../api/geometry/#geometry-anchor) &#124; str | — | Anchor.CENTER | Point on the outer bounding box placed at the local origin.  |

**Returns:** Shape. One hollow solid with editable dimensions.

**Complete examples**

**Elliptical tube**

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/primitives3d.oval-tube/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Shell {#bks-sc-tube-shell}

Use the existing exact primitive or ellipse extrusion followed by native inward solid.shell, not an approximate scaled inner ellipse or sampled polygon. Preserve the parameterized source and axial opening identities.

Realizes: [`SPEC-TUBE-ROUND`](#spec-tube-round), [`SPEC-TUBE-RECT`](#spec-tube-rect), [`SPEC-TUBE-OVAL`](#spec-tube-oval), [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry)

{{< /forge-details >}}

## Verification evidence

**6 verification obligations** · 5 functional specifications · 1 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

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

Test: **[TEST-TUBE-ROUND-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_tube_family.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_round_tube_axis_and_parameter_dependencies&#91;X-faces0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_round_tube_axis_and_parameter_dependencies&#91;Y-faces1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_round_tube_axis_and_parameter_dependencies&#91;Z-faces2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tube-rect-intent" "Rect intent" "Frontend unit" "ok" "1 passed" >}}

Inspect one rectangular tube with symbolic dimensions and noncentral datum.

**Acceptance criteria**

- ShellIR opens the two Z ends on a BoxIR retaining the exact source datum.
- Independent outer dimensions, wall and all four parameter names are retained.

Verification ID: `VER-TUBE-RECT-INTENT`

Verifies: [`SPEC-TUBE-RECT`](#spec-tube-rect)

Owner: unit.frontend

Test: **[TEST-TUBE-RECT-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_tube_family.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_rect_tube_keeps_box_anchor_and_parameters | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tube-oval-anchor" "Oval anchor" "Frontend unit" "ok" "1 passed" >}}

Inspect one symbolic oval tube with FRONT_TOP_RIGHT datum.

**Acceptance criteria**

- The origin stays at zero and the extrusion direction is negative.
- The profile has independent expected signed X and Y offsets.

Verification ID: `VER-TUBE-OVAL-ANCHOR`

Verifies: [`SPEC-TUBE-OVAL`](#spec-tube-oval)

Owner: unit.frontend

Test: **[TEST-TUBE-OVAL-ANCHOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_tube_family.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_oval_keeps_own_origin_and_symbolic_anchor | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-tube-invalid" "Invalid" "Frontend unit" "ok" "6 passed" >}}

Exercise six invalid hollow-section requests.

**Acceptance criteria**

- Round and rectangular wall limits, oval curvature and axis limits, and zero height raise ForgeError.

Verification ID: `VER-TUBE-INVALID`

Verifies: [`SPEC-TUBE-VALIDATION`](#spec-tube-validation)

Owner: unit.frontend

Test: **[TEST-TUBE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_tube_family.py#L69)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;circular-ellipse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;oval-curvature-limit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;rect-wall-limit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;round-wall-limit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;swapped-ellipse-axes&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |
| tests/unit/frontend/test_tube_family.py::test_invalid_tube_dimensions&#91;zero-height&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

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
| [`SPEC-TUBE-ROUND`](#spec-tube-round) | Round | — |
| [`SPEC-TUBE-RECT`](#spec-tube-rect) | Rect | — |
| [`SPEC-TUBE-OVAL`](#spec-tube-oval) | Oval | — |
| [`SPEC-TUBE-VALIDATION`](#spec-tube-validation) | Validation | — |
| [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry) | Saved geometry | — |
| [`BKS-SC-TUBE-SHELL`](#bks-sc-tube-shell) | Shell | [`SPEC-TUBE-ROUND`](#spec-tube-round), [`SPEC-TUBE-RECT`](#spec-tube-rect), [`SPEC-TUBE-OVAL`](#spec-tube-oval), [`SPEC-TUBE-SAVED-GEOMETRY`](#spec-tube-saved-geometry) |

{{< /forge-details >}}

