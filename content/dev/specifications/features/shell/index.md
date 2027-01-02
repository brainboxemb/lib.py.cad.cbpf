---
title: "Shell"
sidebar:
  exclude: true
excludeSearch: true
---

Hollow a solid with a constant inward wall thickness.

Snapshot **step0200** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Open tray

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/preview.png)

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

Snapshot: **step0200**

Qualified source: `6d2b76301be9a7c050006934770d679d36d46f5e`

Qualification: **passed**

### Features

#### shell {#features-shell}

Create a hollow body by offsetting its walls inward. Thickness is the positive wall thickness in millimeters. The outer dimensions are retained.

Use open to specify one or more distinct planar faces to remove. By default, the top face is removed. Face directions are relative to the owning component. Every selected direction must resolve to one actual planar face; missing or ambiguous selections are rejected.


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

**Returns:** Shape3D. One inward shelled body.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/shell_box/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/features.shell/1.json)

### Shape3D

#### face {#shape3d-face}

Select a planar face by its outward direction in the owning component's coordinate system, or by its relationship to an earlier shell operation. The result is a Face reference to the particular body version, not a bounding-box point or a CAD face number.

**Cardinal faces.** A standard Faces selector requires one matching planar face. Missing or ambiguous matches are rejected. Unlike body.top, face(Faces.TOP) does not choose the highest of several parallel faces. Use the reference as the support for a sketch, for example Sketch(plane=plate.face(Faces.TOP)).

**Shell surfaces.** INNER_* selects the offset surface of the corresponding original face; OUTER_* selects its surviving exterior surface; RIM_* selects the opening rim. The relationship to the original face must still be identifiable in SolidCraft. Missing or changed relationships are rejected rather than selecting another parallel face.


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
| selector | [Faces](../../../api/geometry/#geometry-faces) | — | Required | Outward face direction or a shell surface selector.  |

**Returns:** Face. A face reference resolved when the model is evaluated.

**Complete examples**

**Face-attached through cut**

```python
from cbpf import Box, Circle2D, Faces, Sketch

plate = Box(60, 40, 10)
with Sketch(plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=8).move(x=10, y=5)

model = plate - sketch.extrude(through_all=True)
```

**Planar face selection**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/face_through/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/examples/stub_face_through/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/shape3d.face/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/api-examples/shape3d.face/2.json)

### Geometry

#### Faces {#geometry-faces}

**Type:** Enum

Select a planar face by its outward direction, or identify a surface produced by a shell operation. The six standard directions refer to the coordinate system used by the operation.

After shelling, INNER identifies the inward-offset surface of an original face, OUTER identifies its surviving exterior surface, and RIM identifies the rim created where an original face was removed. These selectors refer to the original face, not just to the direction of the resulting surface.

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

Select edges for modeling operations such as fillet and chamfer. Use the constants and selection methods below rather than constructing the selection directly. The selection describes geometry rather than a SolidCraft edge index. Direction-based selections use the coordinate system of the owning component.

**Groups and directions.** Use VERTICAL, HORIZONTAL or ALL for groups of edges. Use parallel with an Axis or Vector to select straight edges parallel or antiparallel to that direction. Use from_faces to select the boundaries of specified planar faces.

**Named profile geometry.** Use from_vertices to select edges generated from the theoretical vertices of an extruded contour or complete revolution. For a full-turn named contour, from_vertices, between, at_start and at_end select surviving circular edges from off-axis vertices. Vertices on the axis, partial turns and extrusion-cap selectors on revolutions are unsupported. Use from_profile to select the edges generated by named segments at the extrusion ends. The sides argument selects both ends, top or bottom along the original sketch normal. Sheet flanges and hems require one explicit surface per named straight base segment.

**Original entities.** Store the sketch entity in a variable and use its profile property with from_profile to select surviving extrusion cap rims. Use between with two profile references, or with a profile reference and a named segment, to select their shared side boundary. These selectors use the original directly applied finite sketch extrusion, not a fixed edge index or coordinate. Existing named segment selection is unchanged. Generated sketch patterns and transformed or independent copied results are not supported.

**Adjacent geometry.** Use between, at_start and at_end for shared boundaries or directed segment endpoints. The examples below distinguish original profile segments, named operations, shell surfaces and joined bodies.

**Named cuts.** Name an applied through hole or direct face-attached sketch cut with feature and select its top rim using from_operation and Faces.TOP. A slot cut selects its two straight and two semicircular upper edges, not the lower rim or unrelated openings. The original rim can also be selected after a feature pattern if its exact geometry survives. Copies of the rim are not selected implicitly. For a directly applied sketch cut followed by its single-source feature mirror, pass include_repeated=True and explicit cardinal faces to select the original and mirrored entrance rims together. Only adjacent receiver faces qualify; blind floors and unrelated rims are excluded. Other repeat histories are rejected with this option.

**Combining selections.** Use + to combine supported selectors for one operation. An edge selected more than once is used only once. Fixed coordinate-point lists cannot be combined this way.

A selection must resolve to the intended surviving geometry. Missing names, removed geometry and ambiguous boundaries are rejected. The supported cases are shown below; the selectors do not identify arbitrary edges of all possible resulting shapes.

```python
Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'profile_group', 'profile_between', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference | ProfileReference | ProfileAddress, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], include_repeated: bool, VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'profile_group', 'profile_between', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'&#93; |
| `faces` | tuple&#91;Faces, ...&#93; |
| `points` | tuple&#91;tuple&#91;float, float, float&#93;, ...&#93; |
| `direction` | tuple&#91;float, float, float&#93; &#124; None |
| `names` | tuple&#91;str &#124; VertexReference &#124; SegmentReference &#124; ProfileReference &#124; ProfileAddress, ...&#93; |
| `sides` | Literal&#91;'both', 'top', 'bottom'&#93; |
| `members` | tuple&#91;Edges, ...&#93; |
| `include_repeated` | bool |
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

Select the shared edge of two perpendicular cardinal faces.

```python
Edges.from_vertices(cls, names: str | VertexReference) -> Edges
```

Select edges generated by named vertices of the original profile.

```python
Edges.from_profile(cls, names: str | SegmentReference | ProfileReference, sides: Literal['both', 'top', 'bottom']) -> Edges
```

Select named profile edges at one or both ends of an extrusion.

```python
Edges.between(cls, first: str | Faces | ProfileReference | SegmentReference, second: str | Faces | ProfileReference | SegmentReference, faces: tuple[Faces, Faces] | None) -> Edges
```

Select a shared edge of named segments or selected faces.

With faces, supply the names of two joined bodies and their original face directions in component coordinates.

```python
Edges.at_start(cls, segment: str) -> Edges
```

Select the extrusion edge at the start of the named segment.

```python
Edges.at_end(cls, segment: str) -> Edges
```

Select the extrusion edge at the end of the named segment.

```python
Edges.from_operation(cls, name: str, faces: tuple[Faces, ...], include_repeated: bool) -> Edges
```

Select named operation boundaries, optionally including applied mirrors.

```python
Edges.constituents() -> tuple[Edges, ...]
```

Return the individual selectors in their original order.

```python
Edges.to_dict() -> dict[str, object]
```

Return the edge selection as a dictionary for inspection.

Select groups of edges by direction or face boundary.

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

Select an extrusion edge using a named vertex.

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

Round both bore entrances of an extruded plate without rounding its outside contour. The bore reference remains linked to the original sketch circle.

```python
from cbpf import Circle2D, Edges, RoundedRectangle2D, Sketch
with Sketch("Plate profile") as profile:
    outer = RoundedRectangle2D(80, 60, radius=5)
    bore = Circle2D(d=20)
body = profile.extrude(10, profiles=[(30, 0)], name="Plate")
model = body.fillet(1, edges=Edges.from_profile(bore.profile))
```

Round only the two vertical edges where a slit opens into the outside wall. Neither end rim is selected.

```python
from cbpf import Edges, Rectangle2D, Sketch
with Sketch("Open profile") as profile:
    outer = Rectangle2D(80, 60)
    slit = Rectangle2D(10, 20).move(y=-30)
body = profile.extrude(10, profiles=[(30, 0)], name="Plate")
model = body.fillet(1, edges=Edges.between(outer.profile, slit.profile))
```

Select the top or bottom edge of a named profile segment along the original sketch normal. For sheet flanges and hems, choose one surface of a straight base segment.

```python
from cbpf import Edges, Polygon2D, Sketch
with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Edges.from_profile("right", sides="top"), height=20)
```

Select an original extrusion edge that remains after cutting a hole. Missing, removed or ambiguous edges are rejected.

```python
from cbpf import Cylinder, Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body - Cylinder(d=8, h=30).move(30, 20, 7.5)
model = body.fillet(2, edges=Edges.from_vertices("b"))
```

Select the outer circular rim, not the bore rim, of a fully revolved annular profile.

```python
from cbpf import Axis, Edges, Polygon2D, Sketch
with Sketch() as section:
    Polygon2D([("a", (0, 2)), ("b", (10, 2)),
               ("c", (10, 5)), ("d", (0, 5))])
body = section.revolve(axis=Axis.X)
model = body.chamfer(1, edges=Edges.from_vertices("d"))
```

Select the extrusion edge at the unique shared vertex of two named profile segments. Segment order does not matter; use exact names rather than wildcard patterns.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.between("a", "b"))
```

Select edges at the start or end of named segments. Combine selectors with + for one fillet or chamfer. Duplicate edges are selected once. Use exact names; fixed coordinate-point lists cannot be combined.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.at_start("a") + Edges.at_end("b"))
```

Select the top boundary of faces created by a named chamfer. The body name does not change.

```python
from cbpf import Box, Edges, Faces, FRONT, RIGHT
body = Box(60, 40, 24).chamfer(4, edges=FRONT + RIGHT, name="outer_corner")
model = body.chamfer(0.5, edges=Edges.from_operation("outer_corner", faces=(Faces.TOP,)))
```

Select only the top rim of a named through hole, not the outer plate edges or other holes.

```python
from cbpf import Box, Edges, Faces, Hole, feature
plate = Box(80, 60, 10)
with feature("Bore"):
    plate = plate + Hole(d=8).on(plate.top)
model = plate.chamfer(0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,)))
```

Select the shared edge between a named chamfer and the surviving side face of a profile segment. Both names must identify adjacent geometry on the same body; stale or ambiguous names are rejected.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
model = body.chamfer(0.5, edges=Edges.between("bevel", "a"))
```

Select the outer rear rim edge of an open shell. Supply two Faces values; do not mix names and Faces.

```python
from cbpf import Box, Edges, Faces
tray = Box(95, 66, 24).shell(2, open=Faces.TOP)
model = tray.fillet(1, edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP))
```

Select a new shared edge between two named bodies after joining them. The face directions correspond in order to the original bodies in component coordinates. This is supported for an uninterrupted sequence of joins of separately created bodies. Missing, ambiguous or split edges are rejected.

```python
from cbpf import Edges, Faces, Rectangle2D
base = Rectangle2D(10, 10).move(-5, -5).extrude(20, name="Base")
lip = Rectangle2D(6, 3).move(2, -6.5).extrude(16, name="Lip").move(z=2)
model = (base + lip).fillet(0.8, edges=Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK)))
```

Round the entrances of the original and mirrored blind cut without selecting its floors.

```python
from cbpf import Box, Circle2D, Direction, Edges, Faces, Plane, Sketch, feature
plate = Box(80, 60, 20)
with Sketch("Opening", plane=plate.top) as opening:
    Circle2D(d=8)
tool = opening.extrude(3, dir=Direction.NEGATIVE)
with feature("Opening"):
    plate = plate - tool
plate = plate.mirror(Plane.XY, source=tool)
model = plate.fillet(0.5, edges=Edges.from_operation("Opening", faces=(Faces.TOP, Faces.BOTTOM), include_repeated=True))
```

Select the exposed top rim of a named sketch join, excluding the join boundary.

```python
from cbpf import Box, Circle2D, Edges, Faces, Plane, Sketch, feature
plate = Box(80, 60, 20)
with Sketch("Pad profile", plane=Plane.XY, offset=10) as pad:
    Circle2D(d=20)
tool = pad.extrude(5)
with feature("Pad"):
    plate = plate + tool
model = plate.fillet(1, edges=Edges.from_operation("Pad", faces=(Faces.TOP,)))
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

Snapshot: **step0200** · Qualification: **passed**

Qualified source: `6d2b76301be9a7c050006934770d679d36d46f5e`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.79.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-shell-frontend-intent" "Frontend intent" "Frontend unit" "ok" "1 passed" >}}

Inspect neutral shell intent.

**Acceptance criteria**

- Source identity and named wall parameter are retained.

Verification ID: `VER-SHELL-FRONTEND-INTENT`

Verifies: `features.shell`, [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness)

Owner: unit.frontend

Test: **[TEST-SHELL-FRONTEND-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_shell.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_shell_preserves_source_and_symbolic_thickness | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-invalid-opening" "Invalid opening" "Frontend unit" "ok" "5 passed" >}}

Construct shell with invalid opening selectors.

**Acceptance criteria**

- Each of five invalid selectors raises ForgeError.

Verification ID: `VER-SHELL-INVALID-OPENING`

Verifies: [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation)

Owner: unit.frontend

Test: **[TEST-SHELL-INVALID-OPENING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_shell.py#L28)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;Faces.INNER_BOTTOM&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;opening0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;opening1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;opening2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_opening&#91;top&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-invalid-thickness" "Invalid thickness" "Frontend unit" "ok" "3 passed" >}}

Construct shell with invalid wall dimensions.

**Acceptance criteria**

- Zero, negative and boolean wall values raise ForgeError.

Verification ID: `VER-SHELL-INVALID-THICKNESS`

Verifies: [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation)

Owner: unit.frontend

Test: **[TEST-SHELL-INVALID-THICKNESS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_shell.py#L41)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_invalid_shell_thickness&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_thickness&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/frontend/test_shell.py::test_invalid_shell_thickness&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-wire-binding" "Shell wire binding" "Backend unit" "ok" "1 passed" >}}

Serialize the bound shell command.

**Acceptance criteria**

- The solid.shell command, target body and two face names match the stated values.
- Thickness is the named parameter, direction is inside and tangent chain is false.

Verification ID: `VER-SC-SHELL-WIRE-BINDING`

Verifies: [`BKS-SC-SHELL-PARAMETERS`](#bks-sc-shell-parameters)

Owner: unit.backend

Test: **[TEST-SC-SHELL-WIRE-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_shell_binding.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_shell_binding.py::test_shell_binds_symbolic_thickness | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-invalid-bindings" "Shell invalid bindings" "Backend unit" "ok" "4 passed" >}}

Bind incomplete or duplicate identities and attempt serialization without a required binding.

**Acceptance criteria**

- All invalid bindings raise ValueError before execution.

Verification ID: `VER-SC-SHELL-INVALID-BINDINGS`

Verifies: [`BKS-SC-SHELL-PARAMETERS`](#bks-sc-shell-parameters)

Owner: unit.backend

Test: **[TEST-SC-SHELL-INVALID-FACES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_shell_binding.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_shell_binding.py::test_shell_rejects_missing_or_duplicate_bound_faces&#91;names0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_shell_binding.py::test_shell_rejects_missing_or_duplicate_bound_faces&#91;names1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_shell_binding.py::test_shell_rejects_missing_or_duplicate_bound_faces&#91;names2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

Test: **[TEST-SC-SHELL-INCOMPLETE-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_shell_binding.py#L64)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_shell_binding.py::test_shell_requires_target_and_exact_face_bindings | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-lineage" "Shell lineage" "Backend unit" "ok" "1 passed" >}}

Resolve exact source and generated faces in controlled SolidCraft responses.

**Acceptance criteria**

- Inner floor, exterior and rim names match independent expected identities.
- A unique split descendant is accepted; missing, stale or ambiguous lineage is rejected and an unrelated plane is not selected.

Verification ID: `VER-SC-SHELL-LINEAGE`

Verifies: [`BKS-SC-SHELL-LINEAGE`](#bks-sc-shell-lineage), [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage)

Owner: unit.backend

Test: **[TEST-SC-SHELL-LINEAGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/backend/solidcraft/test_shell_binding.py#L80)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_shell_binding.py::test_shell_lineage_distinguishes_floor_rim_and_stale_faces | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-native-wall-edit" "Shell native wall edit" "SolidCraft native" "ok" "2 passed" >}}

Measure rectangular and round annular shells before and after reopening and saved edits.

**Acceptance criteria**

- Closed material volume equals independent annular geometry.
- Height and wall edits retain correct geometry.

Verification ID: `VER-SC-SHELL-NATIVE-WALL-EDIT`

Verifies: [`SPEC-SHELL-INWARD-WALL`](#spec-shell-inward-wall), [`SPEC-SHELL-EDITABLE-THICKNESS`](#spec-shell-editable-thickness)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHELL-NATIVE-WALL-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_shell.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_shell.py::test_adapter_shell_saved_edits&#91;rect&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_shell.py::test_adapter_shell_saved_edits&#91;round&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-shell-impossible" "Shell impossible" "SolidCraft native" "ok" "1 passed" >}}

Request a 40 mm inward wall on an 80 by 50 by 30 mm box.

**Acceptance criteria**

- ForgeError is raised without an earlier successful solid.shell command.

Verification ID: `VER-SC-SHELL-IMPOSSIBLE`

Verifies: [`SPEC-SHELL-OPENING-VALIDATION`](#spec-shell-opening-validation)

Owner: integration.backend.solidcraft

Test: **[TEST-SC-SHELL-IMPOSSIBLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/backend/solidcraft/test_adapter_shell.py#L66)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_shell.py::test_adapter_shell_impossible_thickness | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-native-face-select" "Native face select" "Forge native" "ok" "2 passed" >}}

Resolve shell-relative selectors on the actual rounded tray.

**Acceptance criteria**

- Ten distinct exact face names have expected plane coordinates.
- An ambiguous engraved floor and removed or absent faces produce the expected diagnostics.

Verification ID: `VER-SHELL-NATIVE-FACE-SELECT`

Verifies: [`SPEC-SHELL-FACE-LINEAGE`](#spec-shell-face-lineage), [`BKS-SC-SHELL-LINEAGE`](#bks-sc-shell-lineage)

Owner: integration.forge

Test: **[TEST-SHELL-NATIVE-FACE-ATTACHMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_shell_face_references_native.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-native-attached-cuts" "Native attached cuts" "Forge native" "ok" "2 passed" >}}

Inspect cut geometry and sketch origins before save, after reopen and after five saved edits.

**Acceptance criteria**

- Closed body bounds and independent volume match expected material.
- The three sketch origins match their supporting faces; the engraving retains its text height and font.

Verification ID: `VER-SHELL-NATIVE-ATTACHED-CUTS`

Verifies: [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment)

Owner: integration.forge

Test: **[TEST-SHELL-NATIVE-FACE-ATTACHMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_shell_face_references_native.py#L99)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_exact_face_attachment&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-native-rim" "Native rim" "Forge native" "ok" "1 passed" >}}

Inspect the selected rear rim edge and independent pick rays across saved edits.

**Acceptance criteria**

- The selected edge endpoints and outer-only rounding match expected geometry.
- Reopened and edited bodies retain the intended rounded outer edge.

Verification ID: `VER-SHELL-NATIVE-RIM`

Verifies: [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge)

Owner: integration.forge

Test: **[TEST-SHELL-NATIVE-RIM](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_shell_face_references_native.py#L49)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shell_face_references_native.py::test_shell_outer_rim_edge | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-pair-intent" "Pair intent" "Frontend unit" "ok" "1 passed" >}}

Construct the neutral shell-relative edge pair.

**Acceptance criteria**

- Exact pair is retained and invalid cardinal-only usage raises ForgeError.

Verification ID: `VER-SHELL-PAIR-INTENT`

Verifies: `geometry.edges`, [`SPEC-SHELL-RIM-EDGE`](#spec-shell-rim-edge)

Owner: unit.frontend

Test: **[TEST-SHELL-PAIR-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/unit/frontend/test_shell.py#L53)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_shell_relative_edge_pair_is_explicit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-additive-lineage" "Additive lineage" "Forge native" "ok" "1 passed" >}}

Pattern annular posts on a shelled tray, then cut a port on the exact outer-front face; inspect exterior/rim lineage and reject split inner-floor lineage.

**Acceptance criteria**

- Port cut and four posts retain independently calculated material volume, exact shell plane and closed bounds across wall, pitch and height edits and reopen.

Verification ID: `VER-SHELL-ADDITIVE-LINEAGE`

Verifies: [`BKS-SC-SHELL-ADDITIVE-LINEAGE`](#bks-sc-shell-additive-lineage), [`SPEC-SHELL-FACE-ATTACHMENT`](#spec-shell-face-attachment)

Owner: integration.forge

Test: **[TEST-SHELL-ADDITIVE-LINEAGE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_applied_additive_pattern_native.py#L206)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_shell_face_after_applied_additive_pattern | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-4/tests/backend.xml) |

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

Test: **[TEST-SHELL-PUBLIC-EXAMPLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6d2b76301be9a7c050006934770d679d36d46f5e/tests/integration/forge/test_public_shell.py#L12)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_shell.py::test_documented_shell_box | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8619c00287585af531f34f93711e6b32d02d7aa1/step0200/native-workers/worker-1/tests/backend.xml) |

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

