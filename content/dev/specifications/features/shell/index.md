---
title: "Shell"
sidebar:
  exclude: true
excludeSearch: true
---

Create an inward shell with exact selected open faces.

Snapshot **step0136** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Open tray

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-shell-inward-wall" "Inward wall" >}} | Produce one closed material body with constant inward wall thickness and requested distinct cardinal planar openings. |
| {{< forge-anchor "spec-shell-editable-thickness" "Editable thickness" >}} | Preserve editable source dimensions and wall thickness across save and reopen. |
| {{< forge-anchor "spec-shell-opening-validation" "Opening validation" >}} | Reject invalid, empty, duplicate or non-cardinal opening selectors and invalid wall thickness at the appropriate boundary. |
| {{< forge-anchor "spec-shell-face-lineage" "Face lineage" >}} | INNER identifies the offset of the exact source face, OUTER its surviving exterior and RIM the opening rim. Missing or ambiguous lineage fails rather than selecting another parallel face. |
| {{< forge-anchor "spec-shell-face-attachment" "Face attachment" >}} | Attach operations to the exact selected surface and preserve the native attachment and one-sided cut geometry after supported saved edits. |
| {{< forge-anchor "spec-shell-rim-edge" "Rim edge" >}} | Select the common edge of an exact pair of shell-relative faces; supported downstream features persist after saved edits. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0136**

Qualified source: `5c8ce232722aed4d46582ffeeebe8c835f01517c`

Qualification: **passed (adopted)**

### Features

#### shell {#features-shell}

Remove one or more distinct cardinal faces and retain a constant native inward wall thickness. Openings must resolve to unique actual planar faces.


```python
shape.shell(thickness, *, open=Faces.TOP)
```

**Usage**

Create an open tray.

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thickness | Scalar | — | Required | Positive wall thickness in mm.  |
| open | [Faces](../../../api/geometry/#geometry-faces) &#124; list&#91;[Faces](../../../api/geometry/#geometry-faces)&#93; &#124; tuple&#91;[Faces](../../../api/geometry/#geometry-faces), ...&#93; | — | Faces.TOP | Distinct cardinal openings.  |

**Returns:** Shape. One inward shelled body.

**Complete examples**

**Open tray**

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/features.shell/1.json)

### Body operations

#### face {#body-face}

Return a neutral reference to the exact Shape snapshot, not a native face index or a bounds datum. Resolution requires one planar match in the owning component frame. Ambiguous and missing matches fail. Unlike a local TOP datum (body.top), this selector does not choose the highest of multiple parallel faces. Use as Sketch(plane=plate.face(Faces.TOP)) for exact native attachment. After an inward shell, INNER_* identifies the offset of the original source face, OUTER_* its surviving exterior, and RIM_* the opening rim. These require observed exact native lineage; missing or changed lineage fails rather than falling back to an arbitrary parallel face.


```python
shape.face(selector)
```

**Usage**

Select the top of a moved plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20)
face = plate.face(Faces.TOP)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| selector | [Faces](../../../api/geometry/#geometry-faces) | — | Required | Cardinal outward normal or explicit shell-relative lineage.  |

**Returns:** Face. An unresolved native topology reference.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Native planar face selection**

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/body.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/api-examples/body.face/2.json)

### Geometry

#### Faces {#geometry-faces}

**Type:** Enum

Select a planar cardinal surface or an explicit source-face lineage after native Shell.

| Member | Value | Meaning |
| --- | --- | --- |
| `Faces.TOP` | top | Positive Z. |
| `Faces.BOTTOM` | bottom | Negative Z. |
| `Faces.LEFT` | left | Negative X. |
| `Faces.RIGHT` | right | Positive X. |
| `Faces.FRONT` | front | Negative Y. |
| `Faces.BACK` | back | Positive Y. |
| `Faces.INNER_TOP` | inner_top | Inward offset of the source top face. |
| `Faces.INNER_BOTTOM` | inner_bottom | Inward offset of the source bottom face. |
| `Faces.INNER_LEFT` | inner_left | Inward offset of the source left face. |
| `Faces.INNER_RIGHT` | inner_right | Inward offset of the source right face. |
| `Faces.INNER_FRONT` | inner_front | Inward offset of the source front face. |
| `Faces.INNER_BACK` | inner_back | Inward offset of the source back face. |
| `Faces.OUTER_TOP` | outer_top | Surviving exterior of the source top face. |
| `Faces.OUTER_BOTTOM` | outer_bottom | Surviving exterior of the source bottom face. |
| `Faces.OUTER_LEFT` | outer_left | Surviving exterior of the source left face. |
| `Faces.OUTER_RIGHT` | outer_right | Surviving exterior of the source right face. |
| `Faces.OUTER_FRONT` | outer_front | Surviving exterior of the source front face. |
| `Faces.OUTER_BACK` | outer_back | Surviving exterior of the source back face. |
| `Faces.RIM_TOP` | rim_top | Rim at the removed source top face. |
| `Faces.RIM_BOTTOM` | rim_bottom | Rim at the removed source bottom face. |
| `Faces.RIM_LEFT` | rim_left | Rim at the removed source left face. |
| `Faces.RIM_RIGHT` | rim_right | Rim at the removed source right face. |
| `Faces.RIM_FRONT` | rim_front | Rim at the removed source front face. |
| `Faces.RIM_BACK` | rim_back | Rim at the removed source back face. |

Select the top face of a plate.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10)
face = plate.face(Faces.TOP)
```

#### Edges {#geometry-edges}

**Type:** Value object

Semantic edge selection in the owning component's coordinates.

```python
Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'&#93; |
| `faces` | tuple&#91;Faces, ...&#93; |
| `points` | tuple&#91;tuple&#91;float, float, float&#93;, ...&#93; |
| `direction` | tuple&#91;float, float, float&#93; &#124; None |
| `names` | tuple&#91;str &#124; VertexReference &#124; SegmentReference, ...&#93; |
| `sides` | Literal&#91;'both', 'top', 'bottom'&#93; |
| `members` | tuple&#91;Edges, ...&#93; |
| `VERTICAL` | Edges |
| `HORIZONTAL` | Edges |
| `ALL` | Edges |

```python
Edges.from_faces(cls, faces: Faces) -> Edges
```

Select all boundary edges of unique planar faces.

```python
Edges.parallel(cls, direction: Axis | Vector) -> Edges
```

Select straight edges parallel or antiparallel to a direction.

```python
Edges.from_anchor(cls, anchor: Anchor) -> Edges
```

Normalize an orthogonal two-direction edge selector.

```python
Edges.from_vertices(cls, names: str | VertexReference) -> Edges
```

Select extrusion edges from named theoretical vertices.

```python
Edges.from_profile(cls, names: str | SegmentReference, sides: Literal['both', 'top', 'bottom']) -> Edges
```

Select both or one original extent along the source sketch normal.

```python
Edges.between(cls, first: str | Faces, second: str | Faces, faces: tuple[Faces, Faces] | None) -> Edges
```

Select an exact boundary between named or explicit planar faces.

With faces, the names identify the original receiver and one separately realized join tool. Each cardinal is scoped to its operand in component coordinates, before the tool is consumed.

```python
Edges.at_start(cls, segment: str) -> Edges
```

Select the extrusion edge at the authored segment start vertex.

```python
Edges.at_end(cls, segment: str) -> Edges
```

Select the extrusion edge at the authored segment end vertex.

```python
Edges.from_operation(cls, name: str, faces: tuple[Faces, ...]) -> Edges
```

Select current generated-face boundaries of a named operation.

```python
Edges.constituents() -> tuple[Edges, ...]
```

Return the flat ordered selectors composing this selection.

```python
Edges.to_dict() -> dict[str, object]
```

Retain the semantic selection for inspection.

Select groups relative to the owning component.

```python
from cbpf import Axis, Box, Edges, Faces
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
model = Box(80, 50, 15).fillet(2, edges=Edges.HORIZONTAL)
model = Box(80, 50, 15).fillet(2, edges=Edges.ALL)
model = Box(80, 50, 15).fillet(2, edges=Edges.parallel(Axis.X))
model = Box(80, 50, 15).fillet(2, edges=Edges.from_faces(Faces.TOP))
```

Select the single shared boundary of two cardinal faces.

```python
from cbpf import Box, FRONT, LEFT
model = Box(80, 50, 15).fillet(2, edges=FRONT + LEFT)
```

Select authored extrusion edges by names or typed references.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
vertex = body.vertices["b"]
model = body.fillet(2, edges=Edges.from_vertices(vertex))
```

Select matching profile boundary edges on both extrusion ends.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.chamfer(1, edges=Edges.from_profile("a", sides="both"))
```

Select one original extent along the sketch normal with top or bottom; the default both is unchanged for solids. Sheet flanges and hems require one explicit skin per named straight base segment.

```python
from cbpf import Edges, Polygon2D, Sketch
with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Edges.from_profile("right", sides="top"), height=20)
```

Named selections follow qualified surviving material edges, not arbitrary 3D topology. Unknown or removed names and ambiguous native lineage fail explicitly.

```python
from cbpf import Cylinder, Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body - Cylinder(d=8, h=30).move(30, 20, 7.5)
model = body.fillet(2, edges=Edges.from_vertices("b"))
```

Select the extrusion edge generated by the unique shared vertex of two named profile segments. Segment order is irrelevant; neither name is a wildcard. Actual surviving edge identity is resolved by the backend.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.between("a", "b"))
```

Select the extrusion edge at a directed segment endpoint. Combine selectors with + for one native feature; overlapping selections resolve to one native edge. Exact names only. Fixed point lists are not composable.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.at_start("a") + Edges.at_end("b"))
```

Select generated cap boundaries of a named modifier operation. The body name stays unchanged.

```python
from cbpf import Box, Edges, Faces, FRONT, RIGHT
body = Box(60, 40, 24).chamfer(4, edges=FRONT + RIGHT, name="outer_corner")
model = body.chamfer(0.5, edges=Edges.from_operation("outer_corner", faces=(Faces.TOP,)))
```

Select actual shared edges between a named modifier's generated faces and the surviving side face of an original profile segment. Both operands must resolve on the same material history; stale, colliding or nonadjacent names fail explicitly.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
model = body.chamfer(0.5, edges=Edges.between("bevel", "a"))
```

Select the single outer rear rim edge of an open shell by exact source-face lineage. Both selectors are Faces values; mixing names and Faces is invalid.

```python
from cbpf import Box, Edges, Faces
tray = Box(95, 66, 24).shell(2, open=Faces.TOP)
model = tray.fillet(1, edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP))
```

Select one exact new join edge using the original named receiver and independently realized named tool. The ordered cardinal directions are scoped to the two operands in component coordinates, not to the final composite. Only an uninterrupted ordered join history of separately realized operands is supported; missing, ambiguous or split lineage fails explicitly.

```python
from cbpf import Edges, Faces, Rectangle2D
base = Rectangle2D(10, 10).move(-5, -5).extrude(20, name="Base")
lip = Rectangle2D(6, 3).move(2, -6.5).extrude(16, name="Lip").move(z=2)
model = (base + lip).fillet(0.8, edges=Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK)))
```


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Parameters {#bks-sc-shell-parameters}

Execute a native inward shell command retaining the symbolic wall expression and resolved body and opening identities.

Realizes: [`SPEC-SHELL-INWARD-WALL`](#spec-shell-inward-wall), [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness)

#### solidcraft · Lineage {#bks-sc-shell-lineage}

Observe exact source planes before shell and generated feature planes afterward. Bind exact names and reject missing or ambiguous descendant names.

Realizes: [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage), [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment), [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge)

#### solidcraft · Additive lineage {#bks-sc-shell-additive-lineage}

Follow receiver-preserving lineage through only the qualified immediate applied rectangular additive pattern subset; bind current unique exact surviving shell faces and reject split descendants.

Realizes: [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage), [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment)

{{< /forge-details >}}

## Verification evidence

**14 verification obligations** · 6 functional specifications · 3 backend specifications

Snapshot: **step0136** · Qualification: **passed (adopted)**

Qualified source: `5c8ce232722aed4d46582ffeeebe8c835f01517c`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-shell-frontend-intent" "Frontend intent" "Frontend unit" "ok" "1 passed" >}}

Inspect neutral shell intent.

**Acceptance criteria**

- Source identity and named wall parameter are retained.

Verification ID: `VER-SHELL-FRONTEND-INTENT`

Verifies: `features.shell`, [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness)

Owner: unit.frontend

Test: **[TEST-SHELL-FRONTEND-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/frontend/test_shell.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_shell_preserves_source_and_symbolic_thickness | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-invalid-opening" "Invalid opening" "Frontend unit" "ok" "5 passed" >}}

Construct shell with invalid opening selectors.

**Acceptance criteria**

- Each of five invalid selectors raises ForgeError.

Verification ID: `VER-SHELL-INVALID-OPENING`

Verifies: [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation)

Owner: unit.frontend

Test: **[TEST-SHELL-INVALID-OPENING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/frontend/test_shell.py#L28)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;Faces.INNER_BOTTOM&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;opening0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;opening1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;opening2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;top&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-invalid-thickness" "Invalid thickness" "Frontend unit" "ok" "3 passed" >}}

Construct shell with invalid wall dimensions.

**Acceptance criteria**

- Zero, negative and boolean wall values raise ForgeError.

Verification ID: `VER-SHELL-INVALID-THICKNESS`

Verifies: [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation)

Owner: unit.frontend

Test: **[TEST-SHELL-INVALID-THICKNESS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/frontend/test_shell.py#L41)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_invalid_shell_thickness&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_thickness&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_thickness&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-wire-binding" "Shell wire binding" "Backend unit" "ok" "1 passed" >}}

Serialize the bound shell command.

**Acceptance criteria**

- The solid.shell command, target body and two face names match the stated values.
- Thickness is the named parameter, direction is inside and tangent chain is false.

Verification ID: `VER-SC-SHELL-WIRE-BINDING`

Verifies: [`BKS-SC-SHELL-PARAMETERS`](#bks-sc-shell-parameters)

Owner: unit.backend

Test: **[TEST-SC-SHELL-WIRE-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/backend/test_shell_binding.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_shell_binding.py::test_shell_binds_symbolic_thickness | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-invalid-bindings" "Shell invalid bindings" "Backend unit" "ok" "4 passed" >}}

Bind incomplete or duplicate identities and attempt serialization without a required binding.

**Acceptance criteria**

- All invalid bindings raise ValueError before execution.

Verification ID: `VER-SC-SHELL-INVALID-BINDINGS`

Verifies: [`BKS-SC-SHELL-PARAMETERS`](#bks-sc-shell-parameters)

Owner: unit.backend

Test: **[TEST-SC-SHELL-INVALID-FACES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/backend/test_shell_binding.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_shell_binding.py::test_shell_rejects_missing_or_duplicate_bound_faces&#91;names0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/backend/test_shell_binding.py::test_shell_rejects_missing_or_duplicate_bound_faces&#91;names1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |
| tests/unit/backend/test_shell_binding.py::test_shell_rejects_missing_or_duplicate_bound_faces&#91;names2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

Test: **[TEST-SC-SHELL-INCOMPLETE-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/backend/test_shell_binding.py#L64)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_shell_binding.py::test_shell_requires_target_and_exact_face_bindings | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-lineage" "Shell lineage" "Backend unit" "ok" "1 passed" >}}

Resolve exact source and generated faces in controlled SolidCraft responses.

**Acceptance criteria**

- Inner floor, exterior and rim names match independent expected identities.
- A unique split descendant is accepted; missing, stale or ambiguous lineage is rejected and an unrelated plane is not selected.

Verification ID: `VER-SC-SHELL-LINEAGE`

Verifies: [`BKS-SC-SHELL-LINEAGE`](#bks-sc-shell-lineage), [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage)

Owner: unit.backend

Test: **[TEST-SC-SHELL-LINEAGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/backend/test_shell_binding.py#L80)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_shell_binding.py::test_shell_lineage_distinguishes_floor_rim_and_stale_faces | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-native-wall-edit" "Shell native wall edit" "SolidCraft native" "ok" "2 passed" >}}

Measure rectangular and round annular shells before and after reopening and saved edits.

**Acceptance criteria**

- Closed material volume equals independent annular geometry.
- Height and wall edits retain correct geometry.

Verification ID: `VER-SC-SHELL-NATIVE-WALL-EDIT`

Verifies: [`SPEC-SHELL-INWARD-WALL`](#spec-shell-inward-wall), [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHELL-NATIVE-WALL-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/backend/solidcraft/test_adapter_shell.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_shell.py::test_adapter_shell_saved_edits&#91;rect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_shell.py::test_adapter_shell_saved_edits&#91;round&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-impossible" "Shell impossible" "SolidCraft native" "ok" "1 passed" >}}

Request a 40 mm inward wall on an 80 by 50 by 30 mm box.

**Acceptance criteria**

- ForgeError is raised without an earlier successful solid.shell command.

Verification ID: `VER-SC-SHELL-IMPOSSIBLE`

Verifies: [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHELL-IMPOSSIBLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/backend/solidcraft/test_adapter_shell.py#L66)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_shell.py::test_adapter_shell_impossible_thickness | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-native-face-select" "Native face select" "Forge native" "ok" "2 passed" >}}

Resolve shell-relative selectors on the actual rounded tray.

**Acceptance criteria**

- Ten distinct exact face names have expected plane coordinates.
- An ambiguous engraved floor and removed or absent faces produce the expected diagnostics.

Verification ID: `VER-SHELL-NATIVE-FACE-SELECT`

Verifies: [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage), [`BKS-SC-SHELL-LINEAGE`](#bks-sc-shell-lineage)

Owner: integration.forge

Test: **[TEST-SHELL-NATIVE-FACE-ATTACHMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/forge/test_shell_face_references_native.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-native-attached-cuts" "Native attached cuts" "Forge native" "ok" "2 passed" >}}

Inspect cut geometry and sketch origins before save, after reopen and after five saved edits.

**Acceptance criteria**

- Closed body bounds and independent volume match expected material.
- The three sketch origins match their supporting faces; the engraving retains its text height and font.

Verification ID: `VER-SHELL-NATIVE-ATTACHED-CUTS`

Verifies: [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment)

Owner: integration.forge

Test: **[TEST-SHELL-NATIVE-FACE-ATTACHMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/forge/test_shell_face_references_native.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-native-rim" "Native rim" "Forge native" "ok" "1 passed" >}}

Inspect the selected rear rim edge and independent pick rays across saved edits.

**Acceptance criteria**

- The selected edge endpoints and outer-only rounding match expected geometry.
- Reopened and edited bodies retain the intended rounded outer edge.

Verification ID: `VER-SHELL-NATIVE-RIM`

Verifies: [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge)

Owner: integration.forge

Test: **[TEST-SHELL-NATIVE-RIM](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/forge/test_shell_face_references_native.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_outer_rim_edge | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-pair-intent" "Pair intent" "Frontend unit" "ok" "1 passed" >}}

Construct the neutral shell-relative edge pair.

**Acceptance criteria**

- Exact pair is retained and invalid cardinal-only usage raises ForgeError.

Verification ID: `VER-SHELL-PAIR-INTENT`

Verifies: `geometry.edges`, [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge)

Owner: unit.frontend

Test: **[TEST-SHELL-PAIR-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/unit/frontend/test_shell.py#L53)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_shell_relative_edge_pair_is_explicit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-additive-lineage" "Additive lineage" "Forge native" "ok" "1 passed" >}}

Pattern annular posts on a shelled tray, then cut a port on the exact outer-front face; inspect exterior/rim lineage and reject split inner-floor lineage.

**Acceptance criteria**

- Port cut and four posts retain independently calculated material volume, exact shell plane and closed bounds across wall, pitch and height edits and reopen.

Verification ID: `VER-SHELL-ADDITIVE-LINEAGE`

Verifies: [`BKS-SC-SHELL-ADDITIVE-LINEAGE`](#bks-sc-shell-additive-lineage), [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment)

Owner: integration.forge

Test: **[TEST-SHELL-ADDITIVE-LINEAGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/forge/test_applied_additive_pattern_native.py#L206)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_shell_face_after_applied_additive_pattern | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-public-example" "Open-top tray example" "Forge native" "ok" "1 passed" >}}

Execute the documented 80 by 50 by 30 mm box with a 2 mm inward wall and open top.

**Acceptance criteria**

- The model IR equals the committed expected IR.
- One closed body named Tray has volume 22112 mm³ (80 × 50 × 30 minus 76 × 46 × 28).
- The example writes its SolidCraft model, preview and execution evidence.

Verification ID: `VER-SHELL-PUBLIC-EXAMPLE`

Verifies: `features.shell`, [`SPEC-SHELL-INWARD-WALL`](#spec-shell-inward-wall)

Owner: integration.forge

Test: **[TEST-SHELL-PUBLIC-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5c8ce232722aed4d46582ffeeebe8c835f01517c/tests/integration/forge/test_public_shell.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_shell.py::test_documented_shell_box | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SHELL-INWARD-WALL`](#spec-shell-inward-wall) | Inward wall | — |
| [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness) | Editable thickness | — |
| [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation) | Opening validation | — |
| [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage) | Face lineage | — |
| [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment) | Face attachment | — |
| [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge) | Rim edge | — |
| [`BKS-SC-SHELL-PARAMETERS`](#bks-sc-shell-parameters) | Parameters | [`SPEC-SHELL-INWARD-WALL`](#spec-shell-inward-wall), [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness) |
| [`BKS-SC-SHELL-LINEAGE`](#bks-sc-shell-lineage) | Lineage | [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage), [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment), [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge) |
| [`BKS-SC-SHELL-ADDITIVE-LINEAGE`](#bks-sc-shell-additive-lineage) | Additive lineage | [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage), [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment) |

{{< /forge-details >}}

