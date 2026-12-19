---
title: "Sketch entity and reference contract"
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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/face_through/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-skref-identity" "Identity" >}} | Bind an exact authored sketch entity or open chain to a relative curve, vertex or center address. Reject a foreign or ambiguously reused source. Names resolve to original authored member indices, not generated boundary names, coordinates or backend IDs. |
| {{< forge-anchor "spec-skref-connectivity" "Connectivity" >}} | Adjacent connected endpoints resolve to one authored vertex. Closed contours wrap; open chains do not. Arc centers are distinct from endpoints. |
| {{< forge-anchor "spec-skref-datum" "Datum" >}} | A sketch origin and its two local principal axes have no entity or member index and are relative to the containing sketch. |
| {{< forge-anchor "spec-skref-invalid" "Invalid" >}} | Reject missing, malformed or incompatible addresses, generated fillet members, rounded theoretical vertices and unsupported entity families. |
| {{< forge-anchor "spec-skref-compat" "Compat" >}} | The internal reference contract changes no existing sketch serialization, public modeling signature, geometry or backend command contract. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `44d1f9093d6591bb5ed4a2baac517a849f0960ec`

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/api-examples/sketch.sketch/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/api-examples/sketch.sketch/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/api-examples/sketch.sketch/3.json)


{{< /forge-details >}}

## Verification evidence

**5 verification obligations** · 5 functional specifications · 0 backend specifications

Snapshot: **step0185** · Qualification: **passed (adopted)**

Qualified source: `44d1f9093d6591bb5ed4a2baac517a849f0960ec`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-skref-identity" "Identity" "IR unit" "ok" "4 passed" >}}

Resolve exact original members of independent equal contours, round curves and foreign or ambiguously reused sources.

**Acceptance criteria**

- Relative addresses identify their exact source and normalize original names without coordinate or backend identity.

Verification ID: `VER-SKREF-IDENTITY`

Verifies: [`SPEC-SKREF-IDENTITY`](#spec-skref-identity)

Owner: unit.ir

Test: **[TEST-SKREF-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_independent_equal_entities | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREF-FOREIGN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L70)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_foreign_and_ambiguous_sources | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREF-ROUND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L147)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_whole_round_curve_and_center&#91;source0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_whole_round_curve_and_center&#91;source1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skref-connectivity" "Connectivity" "IR unit" "ok" "5 passed" >}}

Compare adjacent endpoint references of closed mixed contours and an open tangent chain.

**Acceptance criteria**

- Connected endpoints share one index; closed wrap, open terminal and arc center remain distinct.

Verification ID: `VER-SKREF-CONNECTIVITY`

Verifies: [`SPEC-SKREF-CONNECTIVITY`](#spec-skref-connectivity)

Owner: unit.ir

Test: **[TEST-SKREF-CLOSED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L88)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_closed_endpoints_share_vertex&#91;0-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_closed_endpoints_share_vertex&#91;1-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_closed_endpoints_share_vertex&#91;2-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_closed_endpoints_share_vertex&#91;3-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREF-OPEN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L106)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_open_chain_terminal_and_arc_center | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skref-datum" "Datum" "IR unit" "ok" "3 passed" >}}

Reference the origin and local axes of a positioned sketch.

**Acceptance criteria**

- The address contains no entity, member or world coordinates.

Verification ID: `VER-SKREF-DATUM`

Verifies: [`SPEC-SKREF-DATUM`](#spec-skref-datum)

Owner: unit.ir

Test: **[TEST-SKREF-DATUM](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L134)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_sketch_local_datums&#91;axis_x&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_sketch_local_datums&#91;axis_y&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_sketch_local_datums&#91;origin&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skref-invalid" "Invalid" "IR unit" "ok" "17 passed" >}}

Construct malformed references and resolve invalid members, types and rounded corners.

**Acceptance criteria**

- INVALID_SKETCH_REFERENCE is returned; generated names and missing members are not substituted.

Verification ID: `VER-SKREF-INVALID`

Verifies: [`SPEC-SKREF-INVALID`](#spec-skref-invalid)

Owner: unit.ir

Test: **[TEST-SKREF-ROUNDED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L165)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_generated_fillet_is_not_an_authored_segment | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREF-MALFORMED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L199)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;axis_x-0-None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;curve--1-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;curve-0--1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;curve-0-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;curve-True-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;origin-None-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_malformed_reference&#91;other-0-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

Test: **[TEST-SKREF-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L224)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |
| tests/unit/ir/test_sketch_reference.py::test_invalid_reference_in_owner&#91;reference8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skref-compat" "Compat" "IR unit" "ok" "1 passed" >}}

Compare existing sketch serialization before and after reference resolution.

**Acceptance criteria**

- Existing sketch wire data remains exactly unchanged.

Verification ID: `VER-SKREF-COMPAT`

Verifies: [`SPEC-SKREF-COMPAT`](#spec-skref-compat)

Owner: unit.ir

Test: **[TEST-SKREF-COMPAT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/44d1f9093d6591bb5ed4a2baac517a849f0960ec/tests/unit/ir/test_sketch_reference.py#L238)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/ir/test_sketch_reference.py::test_reference_does_not_change_existing_sketch_wire | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/fb575d1332a0da550ad2e6b1f0edadbcd7b44e3f/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SKREF-IDENTITY`](#spec-skref-identity) | Identity | — |
| [`SPEC-SKREF-CONNECTIVITY`](#spec-skref-connectivity) | Connectivity | — |
| [`SPEC-SKREF-DATUM`](#spec-skref-datum) | Datum | — |
| [`SPEC-SKREF-INVALID`](#spec-skref-invalid) | Invalid | — |
| [`SPEC-SKREF-COMPAT`](#spec-skref-compat) | Compat | — |

{{< /forge-details >}}

