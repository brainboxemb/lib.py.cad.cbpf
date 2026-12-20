---
title: "Sketch driving dimensions"
sidebar:
  exclude: true
excludeSearch: true
---

Define planar geometry on a sketch plane or body reference.

Snapshot **step0185** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Face-attached through cut

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/face_through/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-skdim-intent" "Intent" >}} | Retain explicit owner-local size and signed angle dimensions with authored scalar expressions and static length/angle unit roles. Preserve old sketch serialization when no dimensions are present. |
| {{< forge-anchor "spec-skdim-invalid" "Invalid" >}} | Reject incompatible curve types, duplicate circular size dimensions, nonpositive/nonfinite sizes and invalid signed arc sweeps. |
| {{< forge-anchor "spec-skdim-seeds" "Seeds" >}} | Require explicit numeric seed sources and point anchors, refusing silent conversion of existing symbolic geometry or malformed sources. |
| {{< forge-anchor "spec-skdim-bind" "Bind" >}} | Bind driving dimension and anchor commands to exact observed curve identities; reject missing, duplicated, driven or unsolved evidence. |
| {{< forge-anchor "spec-skdim-edit" "Edit" >}} | Related sketches retain measured driving sizes and angles after parameter edits and reopen, with independent geometry and solved degrees of freedom verified before use. |
| {{< forge-anchor "spec-skrel-intent" "Intent" >}} | Retain explicit geometric relationships between compatible owner-local point or curve references without changing dimension-only serialization. |
| {{< forge-anchor "spec-skrel-invalid" "Invalid" >}} | Refuse incompatible operand roles, duplicate relationships and ambiguous references before execution. |
| {{< forge-anchor "spec-skrel-bind" "Bind" >}} | Bind geometric constraints to observed references and require new, nonredundant solved constraint evidence. Unqualified point merge replies are refused. |
| {{< forge-anchor "spec-skrel-edit" "Edit" >}} | Related sketches preserve independent measured geometry, exact curve identity and zero remaining freedom after parameter edits and reopen. |
| {{< forge-anchor "spec-skcoord-intent" "Intent" >}} | Retain explicit positive local X or Y point coordinate dimensions with authored scalar expressions and length units. |
| {{< forge-anchor "spec-skcoord-invalid" "Invalid" >}} | Refuse unsupported point references, duplicate coordinate axes and values outside the initial finite positive domain. |
| {{< forge-anchor "spec-skcoord-bind" "Bind" >}} | Bind exact observed vertex references and verify actual solved local coordinates and point identity, not only reported distance magnitude. |
| {{< forge-anchor "spec-skcoord-edit" "Edit" >}} | Related line and connected arc sketches retain independent driving coordinates and sizes after supported positive edits and reopen. |
| {{< forge-anchor "spec-skarc-invalid" "Invalid" >}} | Refuse unsupported tangent pairs and incompatible point-on-curve operands. |
| {{< forge-anchor "spec-skarc-bind" "Bind" >}} | Retain explicit connected tangent or point-on-curve intent and exact observed constraint evidence. |
| {{< forge-anchor "spec-skarc-edit" "Edit" >}} | Connected arc geometry retains its shared joint, tangent direction and independent driving sizes after supported edits and reopen. |
| {{< forge-anchor "spec-skpath-intent" "Intent" >}} | Related open paths share exact three-point arc segments and validity checks with closed contours, preserving original shared vertex and terminal identity. Legacy fixed-endpoint tangent intent is unchanged. |
| {{< forge-anchor "spec-skpath-bind" "Bind" >}} | Reuse the related seed command route and observed endpoint ordering for an open mixed path, without an implicit closing edge. |
| {{< forge-anchor "spec-skpath-edit" "Edit" >}} | Open related line/arc geometry preserves measured tangent joints, driving dimensions and exact curve identity after saved edits and reopen. |
| {{< forge-anchor "spec-skpath-sheet" "Sheet" >}} | A related open contour can supply exact tangent line/arc geometry to the existing sheet contour flange, including a major roll. |
| {{< forge-anchor "spec-skproj-intent" "Intent" >}} | Retain explicit linked construction projection of an original curve of an earlier independent extrusion and a separate target-local reference. Reject unsupported sources and operand roles. |
| {{< forge-anchor "spec-skproj-bind" "Bind" >}} | Resolve exact earlier root and observed curve identities, verify live link and fixed construction membership, and refuse material membership. |
| {{< forge-anchor "spec-skproj-edit" "Edit" >}} | Linked original line and circle projections preserve their exact source relationship, target constraint and independent body volumes after parameter edits and reopen. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `8ef7707adccc65cc63d5a0b824a3167aa830fe3d`

Qualification: **passed (adopted)**

### Sketch

#### Sketch {#sketch-sketch}

Use Sketch with a Python with statement to collect planar curves in a local coordinate system. The sketch may contain profiles, lines or supported pattern operations. It does not create a solid or modify another body until a modeling operation is applied.

**Sketch lifetime.** Create and change the entities inside the with block. Leaving the block successfully completes the sketch. A completed sketch cannot be modified or opened again. Do not nest sketch contexts.

**Plane.** Use Plane.XY, Plane.XZ or Plane.YZ, a ConstructionPlane, a named body reference or a Face. All curve coordinates are local to the selected plane. A standard-plane offset moves the sketch along its positive normal; for XZ this is the negative Y direction. A body reference supplies its coordinate system, whereas a Face attaches the sketch to an actual planar face in SolidCraft.

**Extruded body references.** For finite standard-plane extrusions, the original extent determines the cap references: top and bottom for XY, front and back for XZ, and right and left for YZ. A reference taken from an earlier extrusion retains its original extent and orientation after a later finite join or cut on the same body. It does not automatically select a new exterior face.

Single unpatterned rectangle, rounded rectangle and circle extrusions also support exact side references. Fixed rotations carry the reference coordinate system with the body. For supported joined extrusions with matching support normals, the current outer reference follows the outer extent of both operands. Arbitrary contour-side references, parameter-dependent angular reference frames and general extreme points after cuts are not supported.

**Custom planes.** A reusable ConstructionPlane retains its translations and rotations, including parameter dependencies. Do not combine it with offset, origin or rotation. Alternatively, specify an explicit origin in owning XYZ coordinates and a fixed rotation tuple in degrees, applied X then Y then Z about that origin. These keywords require a standard plane and zero offset.

Explicit coordinate systems support sketching, finite extrusion and revolution around a coplanar axis with fixed rotation. Loft and path patterns remain outside this supported scope.


```python
Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)
```

**Usage**

Draw a rectangular plate with two circular holes.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Sketch | User-facing name.  |
| plane | [Plane](../../../api/geometry/#geometry-plane) &#124; [ConstructionPlane](../../../api/geometry/#geometry-constructionplane) &#124; [Reference](../../../api/geometry/#geometry-reference) &#124; Face | — | Plane.XY | Standard plane, construction plane, body reference or planar face.  |
| offset | Scalar | mm | 0 | Signed standard-plane normal displacement.  |
| origin | tuple&#91;Scalar, Scalar, Scalar&#93; &#124; None | mm | None | Explicit XYZ coordinates in the owning coordinate system.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | deg | None | Fixed XYZ angles about the owning axes.  |

**Returns:** Sketch. A completed planar sketch.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Plate sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Explicit oblique sketch frame**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Tilted", plane=Plane.XY, origin=(2, 3, 8), rotation=(0, 45, 0)) as sketch:
    Rectangle2D(12, 6)

model = sketch.extrude(4, name="Prism")
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/api-examples/sketch.sketch/3.json)


{{< /forge-details >}}

## Verification evidence

**23 verification obligations** · 23 functional specifications · 0 backend specifications

Snapshot: **step0185** · Qualification: **passed (adopted)**

Qualified source: `8ef7707adccc65cc63d5a0b824a3167aa830fe3d`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-skdim-intent" "Intent" "IR unit" "ok" "7 passed" >}}

Compare neutral wire data and parameter discovery for line, circular and angular dimensions.

**Acceptance criteria**

- Existing serialization, signed values, source identity and unit roles are preserved.

Verification ID: `VER-SKDIM-INTENT`

Verifies: [`SPEC-SKDIM-INTENT`](#spec-skdim-intent)

Owner: unit.ir

Test: **[TEST-SKDIM-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_typed_dimensions_keep_expression_and_units | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-SIGNED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L122)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;-270&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;-90&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;270&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;90&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-UNIT-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L201)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_shared_length_angle_parameter_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-OPEN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L226)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_open_line_dimensions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-invalid" "Invalid" "IR unit" "ok" "16 passed" >}}

Construct invalid size, sweep, duplicate and incompatible dimensions.

**Acceptance criteria**

- Invalid authored dimensions are refused before solver execution.

Verification ID: `VER-SKDIM-INVALID`

Verifies: [`SPEC-SKDIM-INVALID`](#spec-skdim-invalid)

Owner: unit.ir

Test: **[TEST-SKDIM-SIZE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L100)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;diameter-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;length-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;length-nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;radius--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;radius-inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-SWEEP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L111)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;-360&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;360&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;361&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-OPERANDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L141)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-DUPLICATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L158)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_radius_diameter_conflict | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-seeds" "Seeds" "IR unit" "ok" "5 passed" >}}

Attempt to use symbolic geometry or malformed source indices as numeric seeds.

**Acceptance criteria**

- No implicit seed conversion or source selection is accepted.

Verification ID: `VER-SKDIM-SEEDS`

Verifies: [`SPEC-SKDIM-SEEDS`](#spec-skdim-seeds)

Owner: unit.ir

Test: **[TEST-SKDIM-SEEDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L181)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_symbolic_seed_is_not_discarded | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-EXPLICIT-SEEDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L253)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-bind" "Bind" "Backend unit" "ok" "22 passed" >}}

Bind controlled opaque curve identities and validate typed driving responses.

**Acceptance criteria**

- Exact observed identities, value, kind and units are required; invalid replies are refused.

Verification ID: `VER-SKDIM-BIND`

Verifies: [`SPEC-SKDIM-BIND`](#spec-skdim-bind)

Owner: unit.backend

Test: **[TEST-SKDIM-BIND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L77)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_observed_curve_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-BIND-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L120)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-BIND-RESPONSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L148)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change12&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-DRAW-MODE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L170)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_seed_inference_is_disabled_only_when_explicitly_requested | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-SEED-TOPOLOGY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L204)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_arc_seed_joins_only_observed_authored_endpoints | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKDIM-ARC-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L245)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_observed_reversed_arc_roles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-edit" "Edit" "integration.backend" "ok" "8 passed" >}}

Measure related sketches and a closed extrusion after parameter edits and reopen.

**Acceptance criteria**

- Independent measured geometry, driving parameters, exact identities and solved degrees of freedom agree.

Verification ID: `VER-SKDIM-EDIT`

Verifies: [`SPEC-SKDIM-EDIT`](#spec-skdim-edit)

Owner: integration.backend

Test: **[TEST-SKDIM-CIRCLE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L40)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center0-diameter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center0-radius&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center1-diameter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center1-radius&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKDIM-LINE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_line_length_and_heading_edits&#91;start0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_line_length_and_heading_edits&#91;start1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKDIM-ARC-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L143)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_arc_chord_edits&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_arc_chord_edits&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skrel-intent" "Intent" "IR unit" "ok" "1 passed" >}}

Compare neutral wire data for explicit geometric relationships.

**Acceptance criteria**

- Ordered authored references and the origin are preserved.

Verification ID: `VER-SKREL-INTENT`

Verifies: [`SPEC-SKREL-INTENT`](#spec-skrel-intent)

Owner: unit.ir

Test: **[TEST-SKREL-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L272)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_geometric_constraints_keep_owner_local_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skrel-invalid" "Invalid" "IR unit" "ok" "6 passed" >}}

Construct incompatible operands and duplicate relationships.

**Acceptance criteria**

- Invalid geometric relationships are refused before solver execution.

Verification ID: `VER-SKREL-INVALID`

Verifies: [`SPEC-SKREL-INVALID`](#spec-skrel-invalid)

Owner: unit.ir

Test: **[TEST-SKREL-OPERANDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L324)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_geometric_operand_mismatch&#91;coincident-operands2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_geometric_operand_mismatch&#91;equal-operands3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_geometric_operand_mismatch&#91;horizontal-operands0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_geometric_operand_mismatch&#91;parallel-operands1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_geometric_operand_mismatch&#91;vertical-operands4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREL-DUPLICATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L341)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_reversed_geometric_pair_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skrel-bind" "Bind" "Backend unit" "ok" "10 passed" >}}

Bind controlled opaque identities and validate constraint responses.

**Acceptance criteria**

- Exact observed identities and new solved constraint evidence are required.

Verification ID: `VER-SKREL-BIND`

Verifies: [`SPEC-SKREL-BIND`](#spec-skrel-bind)

Owner: unit.backend

Test: **[TEST-SKREL-BIND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L293)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_binding_uses_observed_references | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREL-REPLY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L345)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_geometric_reply_must_prove_new_constraint&#91;change8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skrel-edit" "Edit" "integration.backend" "ok" "11 passed" >}}

Measure geometric relationships before and after parameter changes and reopen.

**Acceptance criteria**

- Independent coordinates, sizes, curve identities and solved degrees of freedom agree.

Verification ID: `VER-SKREL-EDIT`

Verifies: [`SPEC-SKREL-EDIT`](#spec-skrel-edit)

Owner: integration.backend

Test: **[TEST-SKREL-LINES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L270)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_line_relations | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-ROUND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L336)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_equal_circles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-POINT-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L382)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_point_alignment&#91;horizontal&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_point_alignment&#91;vertical&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-EQUAL-LINES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L445)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_equal_lines | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-ARC-CENTER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L498)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_arc_center_alignment | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-RECTANGLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L562)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_rectangle_extrusion | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-COINCIDENT-CENTERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L635)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_coincident_centers | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-GEOMETRIC-ONLY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L684)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_only_chain | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L732)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_geometric_equal_conflicting_radii_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKREL-POINT-MERGE-REFUSED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L759)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_unqualified_point_merge_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skcoord-intent" "Intent" "IR unit" "ok" "2 passed" >}}

Compare coordinate wire data and parameter unit discovery.

**Acceptance criteria**

- Exact original vertex, axis and expression are retained.

Verification ID: `VER-SKCOORD-INTENT`

Verifies: [`SPEC-SKCOORD-INTENT`](#spec-skcoord-intent)

Owner: unit.ir

Test: **[TEST-SKCOORD-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L365)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_independent_point_coordinates | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKCOORD-UNIT-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L485)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_parameter_cannot_also_drive_angle | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skcoord-invalid" "Invalid" "IR unit" "ok" "12 passed" >}}

Construct invalid coordinate values, operands and duplicate axes.

**Acceptance criteria**

- Unsupported coordinate intent is refused before execution.

Verification ID: `VER-SKCOORD-INVALID`

Verifies: [`SPEC-SKCOORD-INVALID`](#spec-skcoord-invalid)

Owner: unit.ir

Test: **[TEST-SKCOORD-VALUE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L409)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_unqualified_coordinate_values&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_unqualified_coordinate_values&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_unqualified_coordinate_values&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_unqualified_coordinate_values&#91;inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_unqualified_coordinate_values&#91;nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKCOORD-TARGET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L420)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_requires_vertex&#91;axis_x&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_requires_vertex&#91;axis_y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_requires_vertex&#91;curve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_requires_vertex&#91;origin&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKCOORD-DUPLICATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L430)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_duplicate_coordinate_axis | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKCOORD-FOREIGN-VERTEX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L515)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_requires_existing_vertex&#91;3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_coordinate_requires_existing_vertex&#91;7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skcoord-bind" "Bind" "Backend unit" "ok" "7 passed" >}}

Bind opaque curve members and validate local point observations.

**Acceptance criteria**

- Missing, ambiguous, malformed or wrong-side point evidence is refused.

Verification ID: `VER-SKCOORD-BIND`

Verifies: [`SPEC-SKCOORD-BIND`](#spec-skcoord-bind)

Owner: unit.backend

Test: **[TEST-SKCOORD-BIND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L375)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_coordinate_command_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKCOORD-SIDE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L415)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_wrong_or_missing_coordinate_observation&#91;other-p9-at2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_wrong_or_missing_coordinate_observation&#91;p9-p9-at0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_wrong_or_missing_coordinate_observation&#91;p9-p9-at1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_wrong_or_missing_coordinate_observation&#91;p9-p9-at3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_wrong_or_missing_coordinate_observation&#91;p9-p9-at4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKCOORD-REVERSED-ARC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L436)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_coordinate_binding_uses_authored_arc_endpoint_order | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skcoord-edit" "Edit" "integration.backend" "ok" "4 passed" >}}

Measure line coordinates and the closed revolved crown after edits and reopen.

**Acceptance criteria**

- Independent coordinates, dimensions, curve identities and solid volume agree.
- Independent related extrusion and revolution roots retain their separate geometry and parameters through saved edits.

Verification ID: `VER-SKCOORD-EDIT`

Verifies: [`SPEC-SKCOORD-EDIT`](#spec-skcoord-edit)

Owner: integration.backend

Test: **[TEST-SKCOORD-LINE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L792)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_driving_point_coordinates | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKCOORD-CROWN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L945)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_crown_revolve | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKCOORD-CROWN-IMPOSSIBLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L997)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_impossible_crown_is_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKCOORD-INDEPENDENT-ROOTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L2022)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_extrusion_and_revolve_keep_independent_roots | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skarc-invalid" "Invalid" "IR unit" "ok" "5 passed" >}}

Construct unsupported arc relationship operands.

**Acceptance criteria**

- Invalid operand roles and disconnected tangent pairs are refused.

Verification ID: `VER-SKARC-INVALID`

Verifies: [`SPEC-SKARC-INVALID`](#spec-skarc-invalid)

Owner: unit.ir

Test: **[TEST-SKARC-OPERANDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L468)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_arc_relationship_invalid_operands&#91;point_on_curve-operands1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_arc_relationship_invalid_operands&#91;point_on_curve-operands2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_arc_relationship_invalid_operands&#91;tangent-operands0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKARC-NONADJACENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L540)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_tangent_requires_adjacent_arc_and_curve&#91;pair0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_tangent_requires_adjacent_arc_and_curve&#91;pair1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skarc-bind" "Bind" "Backend unit" "ok" "2 passed" >}}

Bind arc relationships and compare inspected constraint kind and operand identities.

**Acceptance criteria**

- Point coincidence cannot substitute for point-on-curve.
- The stored point and curve indices resolve to the exact bound identities.

Verification ID: `VER-SKARC-BIND`

Verifies: [`SPEC-SKARC-BIND`](#spec-skarc-bind)

Owner: unit.backend

Test: **[TEST-SKARC-POINT-CURVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L460)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_point_on_curve_preserves_typed_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKARC-TANGENT-OPERANDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L506)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_tangent_requires_observed_curve_pair | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skarc-edit" "Edit" "integration.backend" "ok" "5 passed" >}}

Measure connected tangent arcs and point-on-curve geometry after edits.

**Acceptance criteria**

- Shared points, tangent direction, independent dimensions and identities agree.

Verification ID: `VER-SKARC-EDIT`

Verifies: [`SPEC-SKARC-EDIT`](#spec-skarc-edit)

Owner: integration.backend

Test: **[TEST-SKARC-LINE-TANGENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1009)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_connected_line_arc_tangents | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKARC-ARC-TANGENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1098)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_connected_opposite_curvature_arcs | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKARC-POINT-ON-CIRCLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1194)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_point_on_circle_preserves_separate_centers | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKARC-POINT-ON-LINE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1252)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_point_on_moving_line | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKARC-POINT-ON-ARC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1331)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_point_on_moving_arc | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpath-intent" "Intent" "IR unit" "ok" "5 passed" >}}

Compare open and closed segment validity, references and seed intent.

**Acceptance criteria**

- Original members and terminal vertex remain exact; invalid and unqualified seeds are refused.

Verification ID: `VER-SKPATH-INTENT`

Verifies: [`SPEC-SKPATH-INTENT`](#spec-skpath-intent)

Owner: unit.ir

Test: **[TEST-SKPATH-RELATED-OPEN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L572)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_related_open_arc_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKPATH-INVALID-ARC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L602)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_open_and_closed_three_point_validity&#91;through0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_open_and_closed_three_point_validity&#91;through1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_open_and_closed_three_point_validity&#91;through2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKPATH-SEED-REJECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L618)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_open_arc_seed_boundaries | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpath-bind" "Bind" "Backend unit" "ok" "1 passed" >}}

Compare controlled opaque curve binding for mixed open paths.

**Acceptance criteria**

- Only the authored adjacent endpoint is bound, including reversed observed arcs.

Verification ID: `VER-SKPATH-BIND`

Verifies: [`SPEC-SKPATH-BIND`](#spec-skpath-bind)

Owner: unit.backend

Test: **[TEST-SKPATH-OPEN-BIND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L538)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_open_arc_observed_continuation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpath-edit" "Edit" "integration.backend" "ok" "2 passed" >}}

Independently measure open line and arc geometry before and after parameter edits and reopen.

**Acceptance criteria**

- Exact tangent, center, endpoints, dimensions and curve identities agree; no solid is created.

Verification ID: `VER-SKPATH-EDIT`

Verifies: [`SPEC-SKPATH-EDIT`](#spec-skpath-edit)

Owner: integration.backend

Test: **[TEST-SKPATH-OPEN-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1406)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_open_tangent_arc_edits&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_open_tangent_arc_edits&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpath-sheet" "Sheet" "integration.backend" "ok" "1 passed" >}}

Compare exact contour joints, sheet commands and developed geometry through saved edits.

**Acceptance criteria**

- The roll angles, inner radii, developed dimensions and material volume agree with independent formulas.
- Exact observed curves are used by the sheet feature without an extrusion substitute.

Verification ID: `VER-SKPATH-SHEET`

Verifies: [`SPEC-SKPATH-SHEET`](#spec-skpath-sheet)

Owner: integration.backend

Test: **[TEST-SKPATH-MAJOR-ROLL](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1494)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_major_roll_contour | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skproj-intent" "Intent" "IR unit" "ok" "3 passed" >}}

Compare neutral wire data and reject invalid projection roles and sources.

**Acceptance criteria**

- Original source identity, target-local address and parameter discovery agree.

Verification ID: `VER-SKPROJ-INTENT`

Verifies: [`SPEC-SKPROJ-INTENT`](#spec-skproj-intent)

Owner: unit.ir

Test: **[TEST-SKPROJ-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L643)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_linked_projection_intent_and_parameter_discovery | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKPROJ-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L689)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_projection_scope_and_reference_roles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKPROJ-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/ir/test_sketch_dimensions.py#L720)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_projection_rejects_transformed_source_and_dimension_roles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skproj-bind" "Bind" "Backend unit" "ok" "2 passed" >}}

Translate exact earlier roots and inspect controlled linked curve evidence.

**Acceptance criteria**

- Missing, ambiguous, lost, frozen or material projections are refused.

Verification ID: `VER-SKPROJ-BIND`

Verifies: [`SPEC-SKPROJ-BIND`](#spec-skproj-bind)

Owner: unit.backend

Test: **[TEST-SKPROJ-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L600)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_projection_requires_exact_earlier_root | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKPROJ-OBSERVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/unit/backend/solidcraft/test_sketch_dimension_binding.py#L622)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_dimension_binding.py::test_projection_command_and_inspection_are_exact | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skproj-edit" "Edit" "integration.backend" "ok" "4 passed" >}}

Measure independent source and target solids and inspect links through edits and reopen.

**Acceptance criteria**

- Exact original curve and linked construction identities remain associated.
- Target center, independent radius and both volumes agree with geometric formulas.
- Two distinct original linked members retain exact constraint operands, construction membership and solved center through independent edits.

Verification ID: `VER-SKPROJ-EDIT`

Verifies: [`SPEC-SKPROJ-EDIT`](#spec-skproj-edit)

Owner: integration.backend

Test: **[TEST-SKPROJ-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1614)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_associative_projection_edits&#91;circle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_associative_projection_edits&#91;line&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKPROJ-CONSTRUCTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1768)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_construction_projection_without_relation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SKPROJ-MULTIPLE-LINKS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8ef7707adccc65cc63d5a0b824a3167aa830fe3d/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L1834)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_two_projected_members_drive_one_center | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b36766b2ebd0f449f1d85cb4648d06e8885a702f/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SKDIM-INTENT`](#spec-skdim-intent) | Intent | — |
| [`SPEC-SKDIM-INVALID`](#spec-skdim-invalid) | Invalid | — |
| [`SPEC-SKDIM-SEEDS`](#spec-skdim-seeds) | Seeds | — |
| [`SPEC-SKDIM-BIND`](#spec-skdim-bind) | Bind | — |
| [`SPEC-SKDIM-EDIT`](#spec-skdim-edit) | Edit | — |
| [`SPEC-SKREL-INTENT`](#spec-skrel-intent) | Intent | — |
| [`SPEC-SKREL-INVALID`](#spec-skrel-invalid) | Invalid | — |
| [`SPEC-SKREL-BIND`](#spec-skrel-bind) | Bind | — |
| [`SPEC-SKREL-EDIT`](#spec-skrel-edit) | Edit | — |
| [`SPEC-SKCOORD-INTENT`](#spec-skcoord-intent) | Intent | — |
| [`SPEC-SKCOORD-INVALID`](#spec-skcoord-invalid) | Invalid | — |
| [`SPEC-SKCOORD-BIND`](#spec-skcoord-bind) | Bind | — |
| [`SPEC-SKCOORD-EDIT`](#spec-skcoord-edit) | Edit | — |
| [`SPEC-SKARC-INVALID`](#spec-skarc-invalid) | Invalid | — |
| [`SPEC-SKARC-BIND`](#spec-skarc-bind) | Bind | — |
| [`SPEC-SKARC-EDIT`](#spec-skarc-edit) | Edit | — |
| [`SPEC-SKPATH-INTENT`](#spec-skpath-intent) | Intent | — |
| [`SPEC-SKPATH-BIND`](#spec-skpath-bind) | Bind | — |
| [`SPEC-SKPATH-EDIT`](#spec-skpath-edit) | Edit | — |
| [`SPEC-SKPATH-SHEET`](#spec-skpath-sheet) | Sheet | — |
| [`SPEC-SKPROJ-INTENT`](#spec-skproj-intent) | Intent | — |
| [`SPEC-SKPROJ-BIND`](#spec-skproj-bind) | Bind | — |
| [`SPEC-SKPROJ-EDIT`](#spec-skproj-edit) | Edit | — |

{{< /forge-details >}}

