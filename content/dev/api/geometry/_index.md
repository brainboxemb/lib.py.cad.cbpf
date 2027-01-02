---
title: "Geometry"
---

## Reference {#modeling-api}

Step: **step0199** · Qualification: **passed**

Source revision: `b42ac80d5eb5ce9d2da6161cf7cf61e5ac5d2a1e`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Geometry

#### Anchor {#geometry-anchor}

**Type:** Enum

Choose a point on a body's bounding box as its local origin. Along each axis, select the minimum, midpoint or maximum coordinate. These combinations identify the center, face centers, edge midpoints and corners of the bounding box.

For example, Anchor.BOTTOM places the origin at the center of the bottom face. Anchor.FRONT_BOTTOM_LEFT places it at the minimum X, Y and Z coordinates. The bounding-box point need not lie on a curved surface.

When a primitive is resized using parameters, its selected point remains fixed if the placement is unchanged. For relationships between two bodies, use their named references instead.

| Member | Value | Meaning |
| --- | --- | --- |
| `Anchor.CENTER` | center | X midpoint, Y midpoint, Z midpoint. |
| `Anchor.LEFT` | left | X minimum, Y midpoint, Z midpoint. |
| `Anchor.RIGHT` | right | X maximum, Y midpoint, Z midpoint. |
| `Anchor.BOTTOM` | bottom | X midpoint, Y midpoint, Z minimum. |
| `Anchor.BOTTOM_LEFT` | bottom_left | X minimum, Y midpoint, Z minimum. |
| `Anchor.BOTTOM_RIGHT` | bottom_right | X maximum, Y midpoint, Z minimum. |
| `Anchor.TOP` | top | X midpoint, Y midpoint, Z maximum. |
| `Anchor.TOP_LEFT` | top_left | X minimum, Y midpoint, Z maximum. |
| `Anchor.TOP_RIGHT` | top_right | X maximum, Y midpoint, Z maximum. |
| `Anchor.FRONT` | front | X midpoint, Y minimum, Z midpoint. |
| `Anchor.FRONT_LEFT` | front_left | X minimum, Y minimum, Z midpoint. |
| `Anchor.FRONT_RIGHT` | front_right | X maximum, Y minimum, Z midpoint. |
| `Anchor.FRONT_BOTTOM` | front_bottom | X midpoint, Y minimum, Z minimum. |
| `Anchor.FRONT_BOTTOM_LEFT` | front_bottom_left | X minimum, Y minimum, Z minimum. |
| `Anchor.FRONT_BOTTOM_RIGHT` | front_bottom_right | X maximum, Y minimum, Z minimum. |
| `Anchor.FRONT_TOP` | front_top | X midpoint, Y minimum, Z maximum. |
| `Anchor.FRONT_TOP_LEFT` | front_top_left | X minimum, Y minimum, Z maximum. |
| `Anchor.FRONT_TOP_RIGHT` | front_top_right | X maximum, Y minimum, Z maximum. |
| `Anchor.BACK` | back | X midpoint, Y maximum, Z midpoint. |
| `Anchor.BACK_LEFT` | back_left | X minimum, Y maximum, Z midpoint. |
| `Anchor.BACK_RIGHT` | back_right | X maximum, Y maximum, Z midpoint. |
| `Anchor.BACK_BOTTOM` | back_bottom | X midpoint, Y maximum, Z minimum. |
| `Anchor.BACK_BOTTOM_LEFT` | back_bottom_left | X minimum, Y maximum, Z minimum. |
| `Anchor.BACK_BOTTOM_RIGHT` | back_bottom_right | X maximum, Y maximum, Z minimum. |
| `Anchor.BACK_TOP` | back_top | X midpoint, Y maximum, Z maximum. |
| `Anchor.BACK_TOP_LEFT` | back_top_left | X minimum, Y maximum, Z maximum. |
| `Anchor.BACK_TOP_RIGHT` | back_top_right | X maximum, Y maximum, Z maximum. |
| `Anchor.UP` | top | X midpoint, Y midpoint, Z maximum. Alias of Anchor.TOP. |
| `Anchor.DOWN` | bottom | X midpoint, Y midpoint, Z minimum. Alias of Anchor.BOTTOM. |

| Field | Type |
| --- | --- |
| `vector` | tuple&#91;int, int, int&#93; |

Select the minimum of all three axes.

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.FRONT_BOTTOM_LEFT)
```

Cardinal constants are aliases for the corresponding Anchor values.

```python
from cbpf import Box, FRONT, LEFT

model = Box(60, 40, 10).fillet(1, edges=FRONT + LEFT)
```

#### AnchorFrame {#geometry-anchorframe}

**Type:** Value object

Define a fixed attachment coordinate system in a component. Origin specifies its position in millimeters. The Z vector defines the axis of rotation; the X vector fixes the angular orientation around that axis.

Supply finite numeric XYZ tuples. X and Z must be perpendicular unit vectors. Y is determined from Z cross X to form a right-handed coordinate system. For example, z=(1, 0, 0) defines a hinge axis along the component's X direction.

```python
AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)
```

| Field | Type |
| --- | --- |
| `origin` | XYZ |
| `z` | XYZ |
| `x` | XYZ |

```python
AnchorFrame.to_frame() -> Frame
```

Return a right-handed frame with Y derived from Z cross X.

```python
AnchorFrame.to_dict() -> dict[str, object]
```

Return the origin and axis vectors as numeric coordinates.

Define the hinge rotation axis and its angular orientation.

```python
from cbpf import AnchorFrame

hinge_axis = AnchorFrame(origin=(0, 33, 4), z=(1, 0, 0), x=(0, 0, -1))
```

#### Axis {#geometry-axis}

**Type:** Enum

Select one of the positive Cartesian directions in the coordinate system of the operation. Axis.X, Axis.Y and Axis.Z are unit directions.

Use a leading minus sign, such as -Axis.Z, to obtain a Vector pointing in the opposite direction. This is valid for operations accepting Vector. Operations accepting only Axis require one of the three positive directions.

| Member | Value | Meaning |
| --- | --- | --- |
| `Axis.X` | X | Positive X direction. |
| `Axis.Y` | Y | Positive Y direction. |
| `Axis.Z` | Z | Positive Z direction. |

```python
Axis.unit_vector() -> tuple[float, float, float]
```

Return the unit Cartesian direction.

Orient a cylinder along X.

```python
from cbpf import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

Compose blind holes drilling from opposite sides of a plate.

```python
from cbpf import Axis, Box, Hole

seat = (
    Hole(d=8, depth=2, direction=-Axis.Z).at(0, 0, 5)
    + Hole(d=5, depth=2, direction=Axis.Z).at(0, 0, -5)
)
model = Box(60, 40, 10) + seat
```

#### AxisLine {#geometry-axisline}

**Type:** Value object

Define an infinite straight line by a point and a direction in the owning coordinate system. Use Axis or a fixed nonzero Vector for the direction. The origin is a tuple of three coordinates in millimeters and may contain parameter expressions.

For example, AxisLine(Axis.X, origin=(0, 0, 5)) runs parallel to X through the point (0, 0, 5). It is not limited to the length of a body or sketch.

```python
AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])
```

| Field | Type |
| --- | --- |
| `direction` | Axis &#124; Vector |
| `origin` | tuple&#91;Scalar, Scalar, Scalar&#93; |

Revolve around a shifted coplanar axis.

```python
from cbpf import Axis, AxisLine, Plane, Rectangle2D, Sketch

with Sketch("Turned", plane=Plane.XY, offset=5) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=AxisLine(Axis.X, origin=(0, 0, 5)))
```

#### ConstructionPlane {#geometry-constructionplane}

**Type:** Value object

Define a reusable plane by translating or rotating one of the standard planes. Create it using Plane.move or Plane.rotate.

**Translation.** Move offsets are measured in millimeters along the owning coordinate system's X, Y and Z axes, not along the rotated plane axes. Successive translations are added.

**Rotation.** Angles are in degrees. Each rotate call applies X, then Y, then Z rotation about the plane's own origin. Successive calls retain their order.

Coordinates and angles may contain parameter expressions. Each call returns a new plane without changing the original, so the same plane definition can be reused for sketches and supported body operations.

```python
ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])
```

| Field | Type |
| --- | --- |
| `base` | Plane |
| `moves` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |
| `rotations` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |

```python
ConstructionPlane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a translated plane without changing its orientation.

```python
ConstructionPlane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Apply X, then Y, then Z about the current plane origin.

Reuse the same plane value for different sketches or a body reflection.

```python
from cbpf import Plane, Parameter

angle_deg = Parameter("angle_deg", 45)
plane = Plane.XZ.move(z=20).rotate(z=angle_deg)
```

#### Direction {#geometry-direction}

**Type:** Enum

Choose the direction of an extrusion relative to the normal of its sketch plane. POSITIVE follows that normal; NEGATIVE extends in the opposite direction. BOTH divides the specified total thickness equally between the two sides.

For example, a 40 mm extrusion with Direction.BOTH extends 20 mm on each side of the sketch.

| Member | Value | Meaning |
| --- | --- | --- |
| `Direction.POSITIVE` | positive | Extend from the sketch along its positive normal. |
| `Direction.NEGATIVE` | negative | Extend from the sketch against its normal. |
| `Direction.BOTH` | both | Split the specified total thickness equally on both sides. |

Extrude a rectangle symmetrically to total thickness 40 mm.

```python
from cbpf import Direction, Rectangle2D

model = Rectangle2D(60, 40).extrude(40, dir=Direction.BOTH)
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

#### Keep {#geometry-keep}

**Type:** Enum

Select the material retained by an oriented plane partition. POSITIVE follows the plane normal; NEGATIVE retains the opposite half-space. BOTH retains the complete partition.

| Member | Value | Meaning |
| --- | --- | --- |
| `Keep.POSITIVE` | positive | Retain the positive half-space. |
| `Keep.NEGATIVE` | negative | Retain the negative half-space. |
| `Keep.BOTH` | both | Retain both half-spaces. |

Retain the positive side of a rectangular solid.

```python
from cbpf import Box, Keep, Plane

model = Box(20, 8, 6).split(Plane.YZ, keep=Keep.POSITIVE)
```

#### Plane {#geometry-plane}

**Type:** Enum

Choose a standard right-handed coordinate system for a sketch. Sketch X and Y coordinates are measured within this plane. The normal is perpendicular to the plane and determines the positive extrusion direction.

For Plane.XZ, local X follows the owning X axis and local Y follows the owning Z axis. Its positive normal therefore points along negative Y of the owning coordinate system. Right and Up follow the local X and Y directions, independently of the camera.

Use move and rotate to derive a reusable construction plane from a standard plane.

| Member | Value | Meaning |
| --- | --- | --- |
| `Plane.XY` | XY | Local X = owning +X; local Y = owning +Y; normal = owning +Z. |
| `Plane.XZ` | XZ | Local X = owning +X; local Y = owning +Z; normal = owning -Y. |
| `Plane.YZ` | YZ | Local X = owning +Y; local Y = owning +Z; normal = owning +X. |

```python
Plane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane translated along the owning XYZ axes in mm.

```python
Plane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane rotated in degrees about its own origin.

Use a standard right-handed sketch plane.

```python
from cbpf import Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    pass
```

Right and Up follow the positive named axes, not camera orientation. Positive XZ extrusion runs toward negative Y in the owning coordinate system; use BOTH for symmetric width.

```python
from cbpf import Close, Direction, Path2D, Plane, Right, Sketch, Start, Up
with Sketch(plane=Plane.XZ) as sketch:
    Path2D([Start(0, 0), Right(20), Up(10), Close()])
model = sketch.extrude(8, dir=Direction.BOTH)
```

Reuse a translated and rotated plane.

```python
from cbpf import Parameter, Plane, Rectangle2D, Sketch

angle_deg = Parameter("angle_deg", 30)
plane = Plane.XY.move(z=20).rotate(x=angle_deg)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(40, 20)
model = sketch.extrude(3)
```

#### Reference {#geometry-reference}

**Type:** Value object

Use a named point and orientation belonging to a particular body definition. Obtain references from the body, such as box.right or cylinder.bottom, rather than constructing them manually.

**Placement.** References can position or orient another shape relative to the source body. Supported references retain the relationship to the source geometry.

**Sketch support.** A reference can also define the coordinate system of a sketch. The selected reference belongs to the particular body version from which it was obtained. A supported historical reference can therefore remain useful after a later Boolean operation; the examples below distinguish an earlier extrusion reference from a reference on the current combined body.

Not all shapes and resulting surfaces support all reference operations. Use the supported cases described by the receiving operation.

```python
Reference(owner: Shape3DIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)
```

| Field | Type |
| --- | --- |
| `owner` | Shape3DIR |
| `name` | Literal&#91;'origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'&#93; |
| `is_extrusion_datum` | bool |

```python
Reference.extrusion_datum() -> tuple[ScalarXYZ, Frame]
```

Return the extrusion reference, retaining parameter expressions.

```python
Reference.orientation_frame() -> Frame
```

Return the orientation of the named reference.

```python
Reference.primitive_datum() -> tuple[ScalarXYZ, Frame] | None
```

Return the reference coordinates and orientation of a supported primitive.

```python
Reference.frame() -> Frame
```

Return the reference point and its outward-facing coordinate system.

```python
Reference.to_dict() -> dict[str, object]
```

Return the reference name and body definition as a dictionary.

Attach a cylinder using named references on both bodies.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

Use an earlier extrusion's face reference for a finite cut after joining another body.

```python
from cbpf import Circle2D, Direction, Plane, Rectangle2D, Sketch

depth_mm = 10
with Sketch("Base", plane=Plane.XZ) as sketch:
    Rectangle2D(60, 40)
base = sketch.extrude(depth_mm)
with Sketch("Guide", plane=base.back) as sketch:
    Rectangle2D(20, 10)
body = base + sketch.extrude(3)
with Sketch("Marks", plane=base.front) as sketch:
    Circle2D(d=4).move(x=15)
model = body - sketch.extrude(2, dir=Direction.NEGATIVE)
```

Use the current axial cap of a box joined to a two-section loft.

```python
from cbpf import Box, Circle2D, Direction, Loft, Rectangle2D, Sketch

body = Box(60, 40, 5, anchor="bottom")
with Sketch("Lower section", offset=5) as lower:
    Rectangle2D(60, 40)
with Sketch("Upper section", offset=15) as upper:
    Rectangle2D(40, 20)
body = body + Loft([lower, upper])
with Sketch("Current top", plane=body.top) as cut:
    Circle2D(d=4)
model = body - cut.extrude(2, dir=Direction.NEGATIVE)
```

#### ScalePivot {#geometry-scalepivot}

**Type:** Value object

Select the point that remains fixed during a scale operation on the current body. Use ScalePivot.center() for the midpoint of the current bounding box. This is not a mass centroid. Use ScalePivot.vertex(anchor) for an original Box material corner. Choose a full three-axis Anchor, such as Anchor.BACK_TOP_RIGHT. After rotation, this point follows the original corner rather than a corner of the current bounding box. Center selection supports Box, Sphere, Cylinder and ring Torus with ordered move, rotate and scale operations. Vertex selection supports Box only. A ScalePivot belongs to the receiving scale operation and cannot select another body.

```python
ScalePivot(kind: Literal['center', 'vertex'], anchor: Anchor | None)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'center', 'vertex'&#93; |
| `anchor` | Anchor &#124; None |

```python
ScalePivot.center(cls) -> ScalePivot
```

Select the midpoint of the receiver's current bounds.

```python
ScalePivot.vertex(cls, anchor: Anchor) -> ScalePivot
```

Select a material corner of the original authored Box.

```python
ScalePivot.to_dict() -> dict[str, object]
```

Retain the semantic point selection, not observed topology.

Scale around the current center.

```python
from cbpf import Box, ScalePivot

model = Box(60, 40, 10).scale(1.5, origin=ScalePivot.center())
```

Keep an original material corner fixed.

```python
from cbpf import Anchor, Box, ScalePivot

model = Box(60, 40, 10).rotate(z=30).scale(
    1.5, origin=ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)
)
```

#### ToObject {#geometry-toobject}

**Type:** Value object

Select the end of one side of a Sketch extrusion. The reference is a standard or reusable construction plane parallel to the sketch. The optional signed offset is measured in that side's travel direction: positive extends past the plane, negative stops short. Use the value in the lower or upper position of the signed extent tuple. The reference follows its authored parameters; it is not a frozen initial distance. Body-face termination is not included.

```python
ToObject(reference: Plane | ConstructionPlane, offset: Scalar)
```

| Field | Type |
| --- | --- |
| `reference` | Plane &#124; ConstructionPlane |
| `offset` | Scalar |

End a cylinder at an editable reference plane.

```python
from cbpf import Circle2D, Parameter, Plane, Sketch, ToObject

height_mm = Parameter("height_mm", 20)
upper = Plane.XY.move(z=height_mm)
with Sketch("Cylinder") as sketch:
    Circle2D(d=10)
model = sketch.extrude((0, ToObject(upper, offset=2)))
```

#### Vector {#geometry-vector}

**Type:** Value object

Represent a Cartesian vector using three finite numeric components X, Y and Z. The components are not angles.

For example, Vector(1, 1, 0) points diagonally in the XY plane. The vector retains its magnitude, but operations that require only a direction normalize it to unit length. Vector(2, 2, 0) therefore specifies the same direction. A zero vector is valid as a value but cannot specify a direction.

```python
Vector(x: float, y: float, z: float)
```

| Field | Type |
| --- | --- |
| `x` | float |
| `y` | float |
| `z` | float |

```python
Vector.unit_vector() -> tuple[float, float, float]
```

Return the unit direction without changing this vector.

Orient a cylinder diagonally.

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

