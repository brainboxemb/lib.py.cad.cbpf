---
title: "Edges"
---

### Edges {#geometry-edges}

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

