---
title: "Sketch driving dimensions"
sidebar:
  exclude: true
excludeSearch: true
---

Define planar geometry on a sketch plane or body reference.

Snapshot **step0148** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Face-attached through cut

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/face_through/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-skdim-intent" "Intent" >}} | Retain explicit owner-local size and signed angle dimensions with authored scalar expressions and static length/angle unit roles. Preserve old sketch serialization when no dimensions are present. |
| {{< forge-anchor "spec-skdim-invalid" "Invalid" >}} | Reject incompatible curve types, duplicate circular size dimensions, nonpositive/nonfinite sizes and invalid signed arc sweeps. |
| {{< forge-anchor "spec-skdim-seeds" "Seeds" >}} | Require explicit numeric seed sources and point anchors, refusing silent conversion of existing symbolic geometry or malformed sources. |
| {{< forge-anchor "spec-skdim-bind" "Bind" >}} | Bind driving dimension and anchor commands to exact observed curve identities; reject missing, duplicated, driven or unsolved evidence. |
| {{< forge-anchor "spec-skdim-edit" "Edit" >}} | Related sketches retain measured driving sizes and angles after parameter edits and reopen, with independent geometry and solved degrees of freedom verified before use. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0148**

Qualified source: `4d7e994ee098ea086ba3751521c17af0a9647dcb`

Qualification: **passed**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/api-examples/sketch.sketch/3.json)


{{< /forge-details >}}

## Verification evidence

**5 verification obligations** · 5 functional specifications · 0 backend specifications

Snapshot: **step0148** · Qualification: **passed**

Qualified source: `4d7e994ee098ea086ba3751521c17af0a9647dcb`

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

Test: **[TEST-SKDIM-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_typed_dimensions_keep_expression_and_units | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-SIGNED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L109)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;-270&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;-90&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;270&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_signed_sweep&#91;90&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-UNIT-CONFLICT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L188)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_shared_length_angle_parameter_refused | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-OPEN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L213)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_open_line_dimensions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-invalid" "Invalid" "IR unit" "ok" "16 passed" >}}

Construct invalid size, sweep, duplicate and incompatible dimensions.

**Acceptance criteria**

- Invalid authored dimensions are refused before solver execution.

Verification ID: `VER-SKDIM-INVALID`

Verifies: [`SPEC-SKDIM-INVALID`](#spec-skdim-invalid)

Owner: unit.ir

Test: **[TEST-SKDIM-SIZE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L87)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;diameter-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;length-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;length-nan&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;radius--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_size&#91;radius-inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-SWEEP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L98)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;-360&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;360&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;361&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_invalid_sweep&#91;inf&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-OPERANDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L128)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_curve_kind_mismatch&#91;dimension3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-DUPLICATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L145)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_radius_diameter_conflict | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-seeds" "Seeds" "IR unit" "ok" "5 passed" >}}

Attempt to use symbolic geometry or malformed source indices as numeric seeds.

**Acceptance criteria**

- No implicit seed conversion or source selection is accepted.

Verification ID: `VER-SKDIM-SEEDS`

Verifies: [`SPEC-SKDIM-SEEDS`](#spec-skdim-seeds)

Owner: unit.ir

Test: **[TEST-SKDIM-SEEDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L168)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_symbolic_seed_is_not_discarded | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-EXPLICIT-SEEDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/ir/test_sketch_dimensions.py#L240)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/ir/test_sketch_dimensions.py::test_explicit_seed_selection&#91;seeds3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-bind" "Bind" "Backend unit" "ok" "22 passed" >}}

Bind controlled opaque curve identities and validate typed driving responses.

**Acceptance criteria**

- Exact observed identities, value, kind and units are required; invalid replies are refused.

Verification ID: `VER-SKDIM-BIND`

Verifies: [`SPEC-SKDIM-BIND`](#spec-skdim-bind)

Owner: unit.backend

Test: **[TEST-SKDIM-BIND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/backend/test_sketch_dimension_binding.py#L56)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_sketch_dimension_binding.py::test_observed_curve_binding | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-BIND-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/backend/test_sketch_dimension_binding.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_missing_or_reused_curves&#91;boundaries4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-BIND-RESPONSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/backend/test_sketch_dimension_binding.py#L127)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change12&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |
| tests/unit/backend/test_sketch_dimension_binding.py::test_bad_driving_reply&#91;change9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-DRAW-MODE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/backend/test_sketch_dimension_binding.py#L149)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_sketch_dimension_binding.py::test_seed_inference_is_disabled_only_when_explicitly_requested | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-SEED-TOPOLOGY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/backend/test_sketch_dimension_binding.py#L183)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_sketch_dimension_binding.py::test_arc_seed_joins_only_observed_authored_endpoints | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

Test: **[TEST-SKDIM-ARC-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/unit/backend/test_sketch_dimension_binding.py#L224)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_sketch_dimension_binding.py::test_observed_reversed_arc_roles | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skdim-edit" "Edit" "integration.backend" "ok" "8 passed" >}}

Measure related sketches and a closed extrusion after parameter edits and reopen.

**Acceptance criteria**

- Independent measured geometry, driving parameters, exact identities and solved degrees of freedom agree.

Verification ID: `VER-SKDIM-EDIT`

Verifies: [`SPEC-SKDIM-EDIT`](#spec-skdim-edit)

Owner: integration.backend

Test: **[TEST-SKDIM-CIRCLE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center0-diameter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center0-radius&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center1-diameter&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_circle_driving_size_and_solid_edit&#91;center1-radius&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-SKDIM-LINE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_line_length_and_heading_edits&#91;start0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_line_length_and_heading_edits&#91;start1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-SKDIM-ARC-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4d7e994ee098ea086ba3751521c17af0a9647dcb/tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py#L134)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_arc_chord_edits&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_sketch_dimensions.py::test_related_arc_chord_edits&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/df4f24b7ab9b2cef7cf6678a080889649e40d293/step0148/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SKDIM-INTENT`](#spec-skdim-intent) | Intent | — |
| [`SPEC-SKDIM-INVALID`](#spec-skdim-invalid) | Invalid | — |
| [`SPEC-SKDIM-SEEDS`](#spec-skdim-seeds) | Seeds | — |
| [`SPEC-SKDIM-BIND`](#spec-skdim-bind) | Bind | — |
| [`SPEC-SKDIM-EDIT`](#spec-skdim-edit) | Edit | — |

{{< /forge-details >}}

