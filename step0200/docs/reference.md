# API reference

## cbpf.Anchor

Choose a point on a body's bounding box as its local origin. Along each axis, select the minimum, midpoint or maximum coordinate. These combinations identify the center, face centers, edge midpoints and corners of the bounding box.

For example, Anchor.BOTTOM places the origin at the center of the bottom face. Anchor.FRONT_BOTTOM_LEFT places it at the minimum X, Y and Z coordinates. The bounding-box point need not lie on a curved surface.

When a primitive is resized using parameters, its selected point remains fixed if the placement is unchanged. For relationships between two bodies, use their named references instead.


### `__add__(other: object) -> Anchor`

Combine selectors on distinct axes, rejecting repeated selections.

- `vector: tuple[int, int, int]`
## cbpf.AnchorFrame

Define a fixed attachment coordinate system in a component. Origin specifies its position in millimeters. The Z vector defines the axis of rotation; the X vector fixes the angular orientation around that axis.

Supply finite numeric XYZ tuples. X and Z must be perpendicular unit vectors. Y is determined from Z cross X to form a right-handed coordinate system. For example, z=(1, 0, 0) defines a hinge axis along the component's X direction.


### `to_frame() -> Frame`

Return a right-handed frame with Y derived from Z cross X.

### `to_dict() -> dict[str, object]`

Return the origin and axis vectors as numeric coordinates.

### `__init__(origin: XYZ, z: XYZ, x: XYZ) -> None`



- `origin: XYZ`
- `z: XYZ`
- `x: XYZ`
## cbpf.ArcBy

Draw an exact circular arc through relative coordinates.

### `__init__(through: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar], name: str | None) -> None`

Define an arc through a point and ending at a point.

Args:
    through: Relative XY point on the arc.
    end: Relative XY endpoint.
    name: Optional semantic arc name.

## cbpf.ArcTo

Draw an exact circular arc through absolute coordinates.

### `__init__(through: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar], name: str | None) -> None`

Define an arc through a point and ending at a point.

Args:
    through: Absolute XY point on the arc.
    end: Absolute XY endpoint.
    name: Optional semantic arc name.

## cbpf.Assembly

Own named subassembly members, or select siblings with addition.

An unnamed sum is a document selection, not another native occurrence.
Use an explicit named Assembly scope or @assembly for group placement.

### `__init__(name: str, occurrence_name: str | None) -> None`

Create a named assembly authoring scope.

Args:
    name: User-facing assembly definition name.
    occurrence_name: Optional semantic label of its first occurrence.

### `with_exploded_view(name: str, scale: float | None, moves: Iterable[tuple[Component | Occurrence | ChildReference, tuple[float, float, float]]] | None) -> Assembly`

Declare a named view with automatic scale or exact world-space moves.

### `show_exploded(name: str) -> Assembly`

Select one declared exploded view for the final presentation.

### `show_assembled() -> Assembly`

Select assembled presentation without removing stored views.

### `to_ir() -> ComponentIR`

Return the named assembly's reusable component intent.

## cbpf.Axis

Select one of the positive Cartesian directions in the coordinate system of the operation. Axis.X, Axis.Y and Axis.Z are unit directions.

Use a leading minus sign, such as -Axis.Z, to obtain a Vector pointing in the opposite direction. This is valid for operations accepting Vector. Operations accepting only Axis require one of the three positive directions.


### `unit_vector() -> tuple[float, float, float]`

Return the unit Cartesian direction.

## cbpf.AxisLine

Define an infinite straight line by a point and a direction in the owning coordinate system. Use Axis or a fixed nonzero Vector for the direction. The origin is a tuple of three coordinates in millimeters and may contain parameter expressions.

For example, AxisLine(Axis.X, origin=(0, 0, 5)) runs parallel to X through the point (0, 0, 5). It is not limited to the length of a body or sketch.


### `__init__(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar]) -> None`

Create a line in the current owner frame.

Args:
    direction: Principal Axis or fixed nonzero Vector.
    origin: XYZ coordinates in mm, retaining length expressions.

- `direction: Axis | Vector`
- `origin: tuple[Scalar, Scalar, Scalar]`
## cbpf.BACK

Alias for Anchor.BACK.

## cbpf.BOTTOM

Alias for Anchor.BOTTOM.

## cbpf.Boss

Create a screw boss to be placed on a receiving surface.

### `Boss(d: Scalar, h: Scalar, hole_d: Scalar | None, direction: XYZ | None) -> PlasticFeature`

Create a screw boss to be placed on a receiving surface.

## cbpf.Box

A rectangular solid intent, centered by default.

Dimensions are in millimeters. Construction does not execute geometry.

### `__init__(length: Scalar, width: Scalar, height: Scalar, anchor: Anchor | str, name: str | None) -> None`

Create a box intent.

Args:
    length: Positive dimension along X.
    width: Positive dimension along Y.
    height: Positive dimension along Z.
    anchor: Bounds datum placed at the local origin.
    name: Optional authored body name.

Raises:
    ForgeError: A dimension is not a finite positive number.

## cbpf.ChildReference

Read-only semantic occurrence path; no native handles or mutation.

### `feature(name: str) -> Feature`

Resolve one named feature in this child's shared definition.

### `datum(anchor: Anchor, body: str | None) -> OccurrenceDatum`

Select a cardinal datum through this exact semantic occurrence path.

### `child(name: str) -> ChildReference`

Select exactly one direct child by semantic name.

### `__init__(path: tuple[ComponentIR | OccurrenceIR, ...]) -> None`



- `path: tuple[ComponentIR | OccurrenceIR, ...]`
- `name: str`
## cbpf.Circle2D

Create one centered circle, optionally in an active sketch.

### `__init__(d: Scalar | None, r: Scalar | None) -> None`

Register a circle.

Args:
    d: Positive diameter in mm; alternative to r.
    r: Positive radius in mm; alternative to d.

## cbpf.Close

Close the path with a straight segment if necessary.

### `__init__(radius: Scalar | None, name: str | None) -> None`

Close the path.

Args:
    radius: Optional rounding into the closing line.
    name: Optional closing line name.

## cbpf.Coil

Wind round wire about Z using exactly two of pitch, height and turns.

Args:
    d: Diameter of the wire centerline in mm.
    section_d: Wire diameter in mm.
    axis: Helix axis, currently Axis.Z.
    pitch: Axial rise per turn in mm.
    height: Centerline rise in mm. Overall height includes the wire diameter.
    turns: Positive number of turns, including fractions.
    name: Optional body name.

Returns:
    One helical solid.

### `Coil(d: Scalar, section_d: Scalar, axis: Axis, pitch: Scalar | None, height: Scalar | None, turns: Scalar | None, name: str | None) -> Shape3D`

Wind round wire about Z using exactly two of pitch, height and turns.

Args:
    d: Diameter of the wire centerline in mm.
    section_d: Wire diameter in mm.
    axis: Helix axis, currently Axis.Z.
    pitch: Axial rise per turn in mm.
    height: Centerline rise in mm. Overall height includes the wire diameter.
    turns: Positive number of turns, including fractions.
    name: Optional body name.

Returns:
    One helical solid.

## cbpf.Compensation

Immutable signed correction per affected side, in canonical mm.

### `__init__(fixed: float, relative: float, minimum: float | None, maximum: float | None) -> None`

Define a reusable fixed, proportional and optionally bounded policy.

Args:
    fixed: Fixed correction in mm per side.
    relative: Dimensionless fraction of the nominal size.
    minimum: Optional lower bound on the per-side correction in mm.
    maximum: Optional upper bound on the per-side correction in mm.

- `fixed: float`
- `relative: float`
- `minimum: float | None`
- `maximum: float | None`
## cbpf.Component

Own independently authored solid shapes, not a Boolean shape.

### `__init__(name: str, occurrence_name: str | None, material: MaterialIR | None, appearance: str | None) -> None`

Create a named, single-use component context.

Args:
    name: User-facing component definition name.
    occurrence_name: Optional semantic label of its first occurrence.
    material: Default physical material for directly owned final bodies.
    appearance: Default explicit RGB display color for those bodies.

### `__add__(other: Component | Occurrence) -> Assembly`

Compose independent sibling instances without fusing material.

### `with_material(material: MaterialIR) -> Component`

Assign a default physical material before exposing this definition.

Args:
    material: Immutable Material value; body assignments take precedence.

Returns:
    The same completed component handle.

### `with_appearance(color: str) -> Component`

Assign a default RGB color independently of physical material.

Args:
    color: Opaque hex RGB color; explicit body appearance wins.

Returns:
    The same completed component handle.

### `set(changes: Scalar) -> Component`

Change existing model parameters after native construction.

Args:
    **changes: Named numeric or symbolic parameter values.

Returns:
    The same completed component.

### `configure(active: str, columns: tuple[Parameter | Feature, ...], rows: dict[str, tuple[Cell, ...]], drives: dict[str, tuple[Parameter, Cell]] | None) -> Component`

Attach one configuration to this completed final component.

Args:
    active: Default named row.
    columns: Editable parameters or exact named features.
    rows: Ordered row values; True means a suppressed feature.
    drives: Independent checkbox overrides.

Returns:
    The same final component.

### `with_drawing(target: Component | Occurrence | None, name: str | None, template: str, sheet_name: str, scale: str | None, gap_mm: float, views: dict[str, DrawingView] | None, properties: dict[str, str] | None, title_block: dict[str, str | None] | None, title_block_style: str | None, revision: DrawingRevision | None, notes: Iterable[DrawingNote] | None, dimensions: Iterable[DrawingDimension] | None, tangent_edges: bool | None) -> Component`

Declare a technical drawing of a final occurrence without creating it.

A standalone component targets itself. An unnamed assembly selection
can select one of its exact member handles. No reusable component
definition or native geometry is modified.

### `feature(name: str) -> Feature`

Resolve one exact local named feature in this component definition.

### `linear_pattern(count: Scalar, spacing: Scalar, direction: Axis | Vector) -> OccurrencePattern`

Repeat this root occurrence, retaining its shared definition.

Args:
    count: Original-inclusive positive integer or expression.
    spacing: Signed nonzero pitch between consecutive occurrences.
    direction: Direction in the parent coordinate frame.

Returns:
    Terminal occurrence pattern identifying the complete producer.

### `to_ir() -> ComponentIR`

Return the completed immutable component definition.

### `copy(name: str | None) -> Occurrence`

Create a linked occurrence with an optional new semantic name.

### `child(name: str) -> ChildReference`

Find a named direct child in this exact occurrence path.

### `datum(anchor: Anchor, body: str | None) -> OccurrenceDatum`

Select an authored cardinal datum on one exact local final body.

### `attach(target: Component | Occurrence, parent: str | AnchorFrame, child: str | AnchorFrame, kind: str, value: float, limits: tuple[float, float] | None, flip: bool, name: str) -> Self`

Attach this moving occurrence with a persistent revolute joint.

Args:
    target: Stationary sibling occurrence.
    parent: Named or explicit component-local target frame.
    child: Named or explicit component-local moving frame.
    kind: Currently only "revolute" is supported.
    value: Initial angle in degrees.
    limits: Optional minimum and maximum angles in degrees.
    flip: Mating orientation override.
    name: Unique joint name within the owner.

Returns:
    This physical occurrence, with its relationship authored.

### `align(target: OccurrenceDatum, child: OccurrenceDatum) -> Self`

Align parallel datum planes without rotating or joining occurrences.

### `on(target: OccurrenceDatum, x: Scalar, y: Scalar, child: OccurrenceDatum | None) -> Self`

Place a local bottom datum on another occurrence, without a joint.

### `move(x: Scalar, y: Scalar, z: Scalar) -> Self`

Translate this placement in parent axes, in mm.

### `rotate(axis: Axis | None, angle: float | None, x: float | None, y: float | None, z: float | None) -> Self`

Rotate about this origin in parent axes using degrees.

Args:
    axis: Principal parent axis, together with angle.
    angle: Degrees about axis.
    x: Rotation about parent X; omitted means zero.
    y: Rotation about parent Y; omitted means zero.
    z: Rotation about parent Z; omitted means zero.

Returns:
    The same placement handle, without changing its definition.

Raises:
    ForgeError: Invalid or mixed rotation forms, or invalid angles.

### `at(x: Scalar, y: Scalar, z: Scalar, rotation: tuple[float, float, float] | None) -> Self`

Set absolute origin and optionally absolute XYZ orientation.

## cbpf.ComponentProperties

Group physical material, explicit look and opt-in scalar compensation.

### `__init__(material: MaterialIR | None, appearance: str | None, compensation: Compensation | None) -> None`

Create an immutable complete property profile.

Args:
    material: Default physical material, or None.
    appearance: Opaque RGB or the existing Red/Blue factory names.
    compensation: Explicit per-side correction policy; None is identity.

- `material: MaterialIR | None`
- `appearance: str | None`
- `compensation: Compensation`
## cbpf.Cone

A cone or frustum centered on its oriented bounds by default.

### `__init__(d: Scalar | None, r: Scalar | None, h: Scalar, top_d: Scalar | None, top_r: Scalar | None, axis: Axis | Vector | str, anchor: Anchor | str, name: str | None) -> None`

Create a native cone or frustum intent.

Args:
    d: Positive base diameter in millimeters; alternative to r.
    r: Positive base radius in millimeters; alternative to d.
    h: Positive axial height in millimeters.
    top_d: Nonnegative top diameter; alternative to top_r.
    top_r: Nonnegative top radius; omission of both gives an apex.
    axis: Direction from base to top.
    anchor: Oriented Cartesian bounds datum.
    name: Optional authored body name.

## cbpf.ConstructionPlane

Define a reusable plane by translating or rotating one of the standard planes. Create it using Plane.move or Plane.rotate.

**Translation.** Move offsets are measured in millimeters along the owning coordinate system's X, Y and Z axes, not along the rotated plane axes. Successive translations are added.

**Rotation.** Angles are in degrees. Each rotate call applies X, then Y, then Z rotation about the plane's own origin. Successive calls retain their order.

Coordinates and angles may contain parameter expressions. Each call returns a new plane without changing the original, so the same plane definition can be reused for sketches and supported body operations.


### `move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane`

Return a translated plane without changing its orientation.

### `rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane`

Apply X, then Y, then Z about the current plane origin.

### `__init__(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...]) -> None`



- `base: Plane`
- `moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...]`
- `rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...]`
## cbpf.CounterboreHole

Describe a drilled hole with a larger cylindrical head recess.

### `__init__(d: Scalar | None, r: Scalar | None, counterbore_d: Scalar | None, counterbore_r: Scalar | None, counterbore_depth: Scalar, depth: Scalar | None, through_all: bool | None, direction: Axis | Vector | None, tip_angle_deg: Scalar | None) -> None`

Create a counterbored hole with independent drill and recess depths.

## cbpf.CountersinkHole

Describe a drilled hole with a conical head recess.

### `__init__(d: Scalar | None, r: Scalar | None, countersink_d: Scalar | None, countersink_r: Scalar | None, countersink_angle: Scalar, depth: Scalar | None, through_all: bool | None, direction: Axis | Vector | None, tip_angle_deg: Scalar | None) -> None`

Create a countersunk hole; the angle is included degrees.

## cbpf.Cylinder

A cylinder centered by default, with an oriented bounds anchor.

### `__init__(d: Scalar | None, r: Scalar | None, h: Scalar, axis: Axis | Vector | str, anchor: Anchor | str, name: str | None) -> None`

Create a cylinder without executing geometry.

Args:
    d: Positive diameter in millimeters; alternative to r.
    r: Positive radius in millimeters; alternative to d.
    h: Positive axial height in millimeters.
    axis: Principal Axis, uppercase axis token or nonzero Cartesian Vector.
    anchor: Bounds datum selected after orientation.
    name: Optional authored body name.

## cbpf.Direction

Choose the direction of an extrusion relative to the normal of its sketch plane. POSITIVE follows that normal; NEGATIVE extends in the opposite direction. BOTH divides the specified total thickness equally between the two sides.

For example, a 40 mm extrusion with Direction.BOTH extends 20 mm on each side of the sketch.


## cbpf.Down

Draw a relative line down along a sketch axis.

### `__init__(distance: Scalar, radius: Scalar | None, name: str | None) -> None`

Draw a line of positive length.

Args:
    distance: Positive length in mm.
    radius: Optional rounding of the transition into this line.
    name: Optional semantic segment name.

## cbpf.DrawingDimension

Associative native dimension selected by model-space picks.

### `__init__(view: str, kind: str, a: XYZ | None, b: XYZ | None, edge: XYZ | None, direction: str, diameter: bool | None, offset_mm: float, override_text: str | None, decimals: int, line_through_mm: XY | None) -> None`

Initialize and validate the immutable drawing value.

### `linear(view: str, a: XYZ, b: XYZ, direction: str, offset_mm: float, override_text: str | None, decimals: int, line_through_mm: XY | None) -> DrawingDimension`

Dimension two model points in the selected drawing view.

### `faces(view: str, a: XYZ, b: XYZ, direction: str, offset_mm: float, override_text: str | None, decimals: int, line_through_mm: XY | None) -> DrawingDimension`

Dimension two parallel planar faces selected by model picks.

### `radial(view: str, edge: XYZ, diameter: bool | None, offset_mm: float, override_text: str | None, decimals: int, line_through_mm: XY | None) -> DrawingDimension`

Dimension a circular edge seen face-on.

- `view: str`
- `kind: str`
- `a: XYZ | None`
- `b: XYZ | None`
- `edge: XYZ | None`
- `direction: str`
- `diameter: bool | None`
- `offset_mm: float`
- `override_text: str | None`
- `decimals: int`
- `line_through_mm: XY | None`
## cbpf.DrawingNote

Native sheet note positioned in paper millimeters.

### `__init__(content: str, at: XY, cap_mm: float, align: str) -> None`

Initialize and validate the immutable drawing value.

- `content: str`
- `at: XY`
- `cap_mm: float`
- `align: str`
## cbpf.DrawingRevision

One native revision row, optionally hidden on the sheet.

### `__init__(revision: str | None, description: str | None, designer: str | None, checker: str | None, date: str | None, hidden: bool) -> None`

Initialize and validate the immutable drawing value.

- `revision: str | None`
- `description: str | None`
- `designer: str | None`
- `checker: str | None`
- `date: str | None`
- `hidden: bool`
## cbpf.DrawingView

Paper position, scale and display override for one standard view.

### `__init__(at: XY | None, scale: str | None, visual_style: str | None, tangent_edges: bool | None) -> None`

Initialize and validate the immutable drawing value.

- `at: XY | None`
- `scale: str | None`
- `visual_style: str | None`
- `tangent_edges: bool | None`
## cbpf.Edges

Select edges for modeling operations such as fillet and chamfer. Use the constants and selection methods below rather than constructing the selection directly. The selection describes geometry rather than a SolidCraft edge index. Direction-based selections use the coordinate system of the owning component.

**Groups and directions.** Use VERTICAL, HORIZONTAL or ALL for groups of edges. Use parallel with an Axis or Vector to select straight edges parallel or antiparallel to that direction. Use from_faces to select the boundaries of specified planar faces.

**Named profile geometry.** Use from_vertices to select edges generated from the theoretical vertices of an extruded contour or complete revolution. For a full-turn named contour, from_vertices, between, at_start and at_end select surviving circular edges from off-axis vertices. Vertices on the axis, partial turns and extrusion-cap selectors on revolutions are unsupported. Use from_profile to select the edges generated by named segments at the extrusion ends. The sides argument selects both ends, top or bottom along the original sketch normal. Sheet flanges and hems require one explicit surface per named straight base segment.

**Original entities.** Store the sketch entity in a variable and use its profile property with from_profile to select surviving extrusion cap rims. Use between with two profile references, or with a profile reference and a named segment, to select their shared side boundary. These selectors use the original directly applied finite sketch extrusion, not a fixed edge index or coordinate. Existing named segment selection is unchanged. Generated sketch patterns and transformed or independent copied results are not supported.

**Adjacent geometry.** Use between, at_start and at_end for shared boundaries or directed segment endpoints. The examples below distinguish original profile segments, named operations, shell surfaces and joined bodies.

**Named cuts.** Name an applied through hole or direct face-attached sketch cut with feature and select its top rim using from_operation and Faces.TOP. A slot cut selects its two straight and two semicircular upper edges, not the lower rim or unrelated openings. The original rim can also be selected after a feature pattern if its exact geometry survives. Copies of the rim are not selected implicitly. For a directly applied sketch cut followed by its single-source feature mirror, pass include_repeated=True and explicit cardinal faces to select the original and mirrored entrance rims together. Only adjacent receiver faces qualify; blind floors and unrelated rims are excluded. Other repeat histories are rejected with this option.

**Combining selections.** Use + to combine supported selectors for one operation. An edge selected more than once is used only once. Fixed coordinate-point lists cannot be combined this way.

A selection must resolve to the intended surviving geometry. Missing names, removed geometry and ambiguous boundaries are rejected. The supported cases are shown below; the selectors do not identify arbitrary edges of all possible resulting shapes.


### `from_faces(cls, faces: Faces) -> Edges`

Select all boundary edges of unique planar faces.

### `parallel(cls, direction: Axis | Vector) -> Edges`

Select straight edges parallel or antiparallel to a direction.

### `from_anchor(cls, anchor: Anchor) -> Edges`

Select the shared edge of two perpendicular cardinal faces.

### `from_vertices(cls, names: str | VertexReference) -> Edges`

Select edges generated by named vertices of the original profile.

### `from_profile(cls, names: str | SegmentReference | ProfileReference, sides: Literal['both', 'top', 'bottom']) -> Edges`

Select named profile edges at one or both ends of an extrusion.

### `between(cls, first: str | Faces | ProfileReference | SegmentReference, second: str | Faces | ProfileReference | SegmentReference, faces: tuple[Faces, Faces] | None) -> Edges`

Select a shared edge of named segments or selected faces.

With faces, supply the names of two joined bodies and their
original face directions in component coordinates.

### `at_start(cls, segment: str) -> Edges`

Select the extrusion edge at the start of the named segment.

### `at_end(cls, segment: str) -> Edges`

Select the extrusion edge at the end of the named segment.

### `from_operation(cls, name: str, faces: tuple[Faces, ...], include_repeated: bool) -> Edges`

Select named operation boundaries, optionally including applied mirrors.

### `__add__(other: Edges) -> Edges`

Combine selectors without changing either operand.

### `constituents() -> tuple[Edges, ...]`

Return the individual selectors in their original order.

### `to_dict() -> dict[str, object]`

Return the edge selection as a dictionary for inspection.

### `__init__(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'profile_group', 'profile_between', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference | ProfileReference | ProfileAddress, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], include_repeated: bool) -> None`



- `kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'profile_group', 'profile_between', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation']`
- `faces: tuple[Faces, ...]`
- `points: tuple[tuple[float, float, float], ...]`
- `direction: tuple[float, float, float] | None`
- `names: tuple[str | VertexReference | SegmentReference | ProfileReference | ProfileAddress, ...]`
- `sides: Literal['both', 'top', 'bottom']`
- `members: tuple[Edges, ...]`
- `include_repeated: bool`
- `VERTICAL: Edges`
- `HORIZONTAL: Edges`
- `ALL: Edges`
## cbpf.Ellipse2D

Create one centered exact ellipse.

### `__init__(length: Scalar, width: Scalar) -> None`

Local X and Y diameters in mm; use Circle2D for equal dimensions.

## cbpf.FRONT

Alias for Anchor.FRONT.

## cbpf.Face

An unresolved native planar face on an exact authored Shape snapshot.

### `__init__(owner: Shape3DIR, selector: Faces, local: bool) -> None`



- `owner: Shape3DIR`
- `selector: Faces`
- `local: bool`
## cbpf.Faces

Select a planar face by its outward direction, or identify a surface produced by a shell operation. The six standard directions refer to the coordinate system used by the operation.

After shelling, INNER identifies the inward-offset surface of an original face, OUTER identifies its surviving exterior surface, and RIM identifies the rim created where an original face was removed. These selectors refer to the original face, not just to the direction of the resulting surface.


## cbpf.Feature

Context handle referring to one authored operation, not its body result.

### `__init__(name: str, suppressed: bool) -> None`

Initialize an unbound semantic feature label.

## cbpf.ForgeError

A failure with a stable code and optional model source location.

### `__init__(code: str, message: str, phase: str, details: dict[str, object] | None) -> None`

Initialize an actionable diagnostic.

Args:
    code: Stable machine-readable error code.
    message: Human-readable explanation.
    phase: Phase where the failure occurred.
    details: Additional structured context.

### `locate(path: Path | str, line: int | None, column: int | None) -> None`

Attach a known source location without overwriting existing context.

### `to_dict() -> dict[str, object]`

Return the diagnostic for structured consumers.

### `render() -> str`

Return a concise human-readable diagnostic.

- `location: dict[str, object] | None`
## cbpf.Hole

Describe a drilled hole without creating an independent solid.

### `__init__(d: Scalar | None, r: Scalar | None, depth: Scalar | None, through_all: bool | None, direction: Axis | Vector | None, tip_angle_deg: Scalar | None) -> None`

Create a through-all or blind hole.

Args:
    d: Positive diameter in mm; alternative to r.
    r: Positive radius in mm; alternative to d.
    depth: Positive blind cylindrical depth in mm, excluding the tip.
    tip_angle_deg: Optional included drill point angle in degrees.
    through_all: True for through-all; omit both extent arguments for through-all.
    direction: Optional drilling direction; otherwise resolve at execution.

### `at(x: Scalar, y: Scalar, z: Scalar) -> PlacedHole`

Set the actual entry point in owner coordinates.

Args:
    x: Entry X in mm.
    y: Entry Y in mm.
    z: Entry Z in mm.

Returns:
    A placed operation that can be applied to a receiver using +.

### `on(target: Face | Reference, x: Scalar, y: Scalar) -> PlacedHole`

Place one hole in an exact receiver's attached face sketch.

Args:
    target: Actual planar face or a cardinal support datum.
    x: Face-local X offset in mm.
    y: Face-local Y offset in mm.

Returns:
    A placed operation bound to the receiver snapshot.

- `diameter: ScalarValue | None`
- `depth: ScalarValue | Depth`
- `direction: XYZ | None`
- `options: CounterboreIR | CountersinkIR | HoleThreadIR | None`
- `tip_angle_deg: ScalarValue | None`
## cbpf.Keep

Select the material retained by an oriented plane partition. POSITIVE follows the plane normal; NEGATIVE retains the opposite half-space. BOTH retains the complete partition.


## cbpf.LEFT

Alias for Anchor.LEFT.

## cbpf.Left

Draw a relative line left along a sketch axis.

### `__init__(distance: Scalar, radius: Scalar | None, name: str | None) -> None`

Draw a line of positive length.

Args:
    distance: Positive length in mm.
    radius: Optional rounding of the transition into this line.
    name: Optional semantic segment name.

## cbpf.LineBy

Draw a line by a relative XY displacement.

### `__init__(dx: Scalar, dy: Scalar, radius: Scalar | None, name: str | None) -> None`

Draw a line by a relative XY displacement.

Args:
    dx: Relative X coordinate in mm.
    dy: Relative Y coordinate in mm.
    radius: Optional transition radius at the theoretical start.
    name: Optional semantic segment name.

## cbpf.LineTo

Draw a line to an absolute sketch-local point.

### `__init__(x: Scalar, y: Scalar, radius: Scalar | None, name: str | None) -> None`

Draw a line to an absolute sketch-local point.

Args:
    x: Absolute X coordinate in mm.
    y: Absolute Y coordinate in mm.
    radius: Optional transition radius at the theoretical start.
    name: Optional semantic segment name.

## cbpf.Lip

Create a lip to be placed on an actual shell rim.

### `Lip(width: Scalar, height: Scalar) -> PlasticFeature`

Create a lip to be placed on an actual shell rim.

## cbpf.Loft

Connect two completed closed profiles with one solid loft.

Args:
    sections: Two standalone sketches on distinct parallel principal planes.
    name: Optional name of a standalone new body.

Returns:
    One Shape3D with ordered section dependencies, usable in a join or cut.

### `Loft(sections: list[Sketch], name: str | None) -> Shape3D`

Connect two completed closed profiles with one solid loft.

Args:
    sections: Two standalone sketches on distinct parallel principal planes.
    name: Optional name of a standalone new body.

Returns:
    One Shape3D with ordered section dependencies, usable in a join or cut.

## cbpf.Material

Create a reusable physical material definition.

Args:
    name: Design-owned material name.
    density_g_cm3: Positive density in grams per cubic centimeter.
    color: Optional opaque RGB default look.

Returns:
    An immutable neutral material value, not a CAD parameter.

### `Material(name: str, density_g_cm3: float, color: str | None) -> MaterialIR`

Create a reusable physical material definition.

Args:
    name: Design-owned material name.
    density_g_cm3: Positive density in grams per cubic centimeter.
    color: Optional opaque RGB default look.

Returns:
    An immutable neutral material value, not a CAD parameter.

## cbpf.Occurrence

A distinct placement of an existing component definition.

### `__init__(_source: ComponentIR | OccurrenceIR, name: str | None, inherit_pose: bool) -> None`

Initialize an occurrence from its internal source intent.

### `__add__(other: Component | Occurrence) -> Assembly`

Compose independent sibling instances without fusing material.

### `feature(name: str) -> Feature`

Resolve a named feature in the shared component definition.

### `to_ir() -> OccurrenceIR`

Return the neutral linked occurrence intent.

### `copy(name: str | None) -> Occurrence`

Create a linked occurrence with an optional new semantic name.

### `child(name: str) -> ChildReference`

Find a named direct child in this exact occurrence path.

### `datum(anchor: Anchor, body: str | None) -> OccurrenceDatum`

Select an authored cardinal datum on one exact local final body.

### `attach(target: Component | Occurrence, parent: str | AnchorFrame, child: str | AnchorFrame, kind: str, value: float, limits: tuple[float, float] | None, flip: bool, name: str) -> Self`

Attach this moving occurrence with a persistent revolute joint.

Args:
    target: Stationary sibling occurrence.
    parent: Named or explicit component-local target frame.
    child: Named or explicit component-local moving frame.
    kind: Currently only "revolute" is supported.
    value: Initial angle in degrees.
    limits: Optional minimum and maximum angles in degrees.
    flip: Mating orientation override.
    name: Unique joint name within the owner.

Returns:
    This physical occurrence, with its relationship authored.

### `align(target: OccurrenceDatum, child: OccurrenceDatum) -> Self`

Align parallel datum planes without rotating or joining occurrences.

### `on(target: OccurrenceDatum, x: Scalar, y: Scalar, child: OccurrenceDatum | None) -> Self`

Place a local bottom datum on another occurrence, without a joint.

### `move(x: Scalar, y: Scalar, z: Scalar) -> Self`

Translate this placement in parent axes, in mm.

### `rotate(axis: Axis | None, angle: float | None, x: float | None, y: float | None, z: float | None) -> Self`

Rotate about this origin in parent axes using degrees.

Args:
    axis: Principal parent axis, together with angle.
    angle: Degrees about axis.
    x: Rotation about parent X; omitted means zero.
    y: Rotation about parent Y; omitted means zero.
    z: Rotation about parent Z; omitted means zero.

Returns:
    The same placement handle, without changing its definition.

Raises:
    ForgeError: Invalid or mixed rotation forms, or invalid angles.

### `at(x: Scalar, y: Scalar, z: Scalar, rotation: tuple[float, float, float] | None) -> Self`

Set absolute origin and optionally absolute XYZ orientation.

## cbpf.OccurrenceDatum

A cardinal datum on one exact body in a semantic occurrence path.

### `__init__(path: tuple[ComponentIR | OccurrenceIR, ...], shape: Shape3DIR, anchor: Anchor) -> None`



- `path: tuple[ComponentIR | OccurrenceIR, ...]`
- `shape: Shape3DIR`
- `anchor: Anchor`
## cbpf.OccurrencePattern

Terminal producer of linked occurrences, not an individual component.

### `to_ir() -> OccurrencePatternIR`

Return the immutable occurrence-pattern intent.

### `__init__(_intent: OccurrencePatternIR) -> None`



## cbpf.OperationReference

Owner-local reference to an authored sketch-level operation.

### `select(indices: list[tuple[int, int]]) -> ProfileSelection`

Select initial normal grid positions for extrusion.

### `exclude(indices: list[tuple[int, int]]) -> ProfileSelection`

Select remaining initial normal grid positions for extrusion.

### `__init__(_owner: Sketch, _index: int) -> None`



## cbpf.OvalTube

Create a true elliptical tube with constant inward wall thickness.

Args:
    width: Full major X diameter, greater than depth.
    depth: Full minor Y diameter.
    wall: Positive wall below the minimum radius of curvature.
    h: Positive Z length in mm.
    anchor: Outer bounds datum at the authored origin.

Returns:
    Exact ellipse, signed or symmetric extrusion and native shell.

### `OvalTube(width: Scalar, depth: Scalar, wall: Scalar, h: Scalar, anchor: Anchor | str) -> Shape3D`

Create a true elliptical tube with constant inward wall thickness.

Args:
    width: Full major X diameter, greater than depth.
    depth: Full minor Y diameter.
    wall: Positive wall below the minimum radius of curvature.
    h: Positive Z length in mm.
    anchor: Outer bounds datum at the authored origin.

Returns:
    Exact ellipse, signed or symmetric extrusion and native shell.

## cbpf.Parameter

An explicitly named editable or dependent model parameter.

### `__init__(name: str, value: Scalar, unit: str | None) -> None`

Create a named declaration, retaining its input expression.

Args:
    name: Public identifier.
    value: Literal or symbolic expression defining the parameter.
    unit: Optional explicit unit; otherwise infer from the name or use.

## cbpf.Path2D

A closed authored contour or a completed owner-local open path.

### `__init__(elements: Sequence[PathElement]) -> None`

Create a closed path from Start, line/arc elements and Close.

### `copy() -> Self`

Create an independent authored contour, preserving scalar dependencies.

### `mirror(axis: Axis) -> Self`

Reflect across a local sketch axis through the origin.

Args:
    axis: Axis.X reflects Y; Axis.Y reflects X.

Returns:
    The same active sketch handle, or a new standalone value.

### `contour_flange(distance: Scalar, thickness: Scalar, bend_radius: Scalar, k_factor: Scalar, rule_name: str, flip: bool, reverse: bool) -> Shape3D`

Create a native sheet along the open chain.

- `vertices: NamedReferences[VertexReference]`
- `segments: NamedReferences[SegmentReference]`
## cbpf.PathBuilder

Owner-local builder for one connected open sketch chain.

### `__init__(owner: Sketch, start: tuple[Scalar, Scalar]) -> None`

Start the chain at an authored sketch-local point.

### `line_to(end: tuple[Scalar, Scalar]) -> PathBuilder`

Append a straight segment to an absolute sketch-local point.

### `tangent_arc_to(end: tuple[Scalar, Scalar]) -> PathBuilder`

Append a tangent arc after a line, with a fixed numeric endpoint.

### `finish() -> Path2D`

Freeze this chain without inventing a closing segment.

## cbpf.PlacedHole

A placed drilling intent or ordered composition, not a material body.

### `__add__(other: PlacedHole) -> PlacedHole`

Compose ordered drilling intents without creating a body.

### `copy() -> PlacedHole`

Copy the authored intent, preserving dimensions and dependencies.

### `at(x: Scalar, y: Scalar, z: Scalar) -> PlacedHole`

Set the first entry absolutely, preserving all relative entries.

### `move(x: Scalar, y: Scalar, z: Scalar) -> PlacedHole`

Translate all entries relatively in owner coordinates.

### `rotate(axis: Axis | None, angle: float | None, x: float | None, y: float | None, z: float | None) -> PlacedHole`

Rotate entries and drill directions about the first entry, in XYZ order.

### `to_ir(source: Shape3DIR) -> HoleIR`

Bind one operation to the exact authored receiver.

### `__init__(hole: Hole, entry: ScalarXYZ, direction: XYZ | None, face: Face | None, _identity: object, _following: tuple[PlacedHole, ...]) -> None`



- `hole: Hole`
- `entry: ScalarXYZ`
- `direction: XYZ | None`
- `face: Face | None`
## cbpf.PlacedPlasticFeature

Apply a placed feature to its receiver with +.

### `to_ir(source: Shape3DIR) -> PlasticIR`

Retain the exact source body and native feature intent.

### `__init__(feature: PlasticSpec, position: XYZ, face: Face | None, _identity: object) -> None`



- `feature: PlasticSpec`
- `position: XYZ`
- `face: Face | None`
## cbpf.Plane

Choose a standard right-handed coordinate system for a sketch. Sketch X and Y coordinates are measured within this plane. The normal is perpendicular to the plane and determines the positive extrusion direction.

For Plane.XZ, local X follows the owning X axis and local Y follows the owning Z axis. Its positive normal therefore points along negative Y of the owning coordinate system. Right and Up follow the local X and Y directions, independently of the camera.

Use move and rotate to derive a reusable construction plane from a standard plane.


### `move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane`

Return a plane translated along the owning XYZ axes in mm.

### `rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane`

Return a plane rotated in degrees about its own origin.

## cbpf.PlasticFeature

An unapplied plastic feature, not an independent solid.

### `at(x: float, y: float, z: float) -> PlacedPlasticFeature`

Place at a literal XYZ point on the receiver in its owner frame.

### `on(target: Face, x: float, y: float) -> PlacedPlasticFeature`

Place a Boss on the exact shell inner bottom in owner XY coordinates.

### `__init__(feature: PlasticSpec) -> None`



- `feature: PlasticSpec`
## cbpf.Polygon2D

Create a closed contour from ordered local XY vertices.

### `__init__(points: Sequence[tuple[Scalar, Scalar] | tuple[Scalar, Scalar, Scalar] | tuple[str, tuple[Scalar, Scalar] | tuple[Scalar, Scalar, Scalar]]]) -> None`

Create a closed polygon.

Args:
    points: Named or unnamed vertices; names also label outgoing edges.

## cbpf.ProfileSelection

Owner-local selection for a subsequent sketch extrusion.

### `__init__(_owner: Sketch, _intent: ProfileSelectionIR) -> None`



## cbpf.RIGHT

Alias for Anchor.RIGHT.

## cbpf.RectTube

Create a sharp-corner rectangular tube with native inward wall thickness.

Args:
    width: Outer X dimension in mm.
    depth: Outer Y dimension in mm.
    wall: Positive wall thickness below half either outer dimension.
    h: Positive Z length in mm.
    anchor: Outer bounds datum at the authored origin.

Returns:
    One native box followed by an inward shell.

### `RectTube(width: Scalar, depth: Scalar, wall: Scalar, h: Scalar, anchor: Anchor | str) -> Shape3D`

Create a sharp-corner rectangular tube with native inward wall thickness.

Args:
    width: Outer X dimension in mm.
    depth: Outer Y dimension in mm.
    wall: Positive wall thickness below half either outer dimension.
    h: Positive Z length in mm.
    anchor: Outer bounds datum at the authored origin.

Returns:
    One native box followed by an inward shell.

## cbpf.Rectangle2D

Create one centered rectangle, optionally in an active sketch.

### `__init__(length: Scalar, width: Scalar) -> None`

Register a rectangle with positive local X and Y dimensions.

Args:
    length: Local X size in mm.
    width: Local Y size in mm.

## cbpf.Reference

Use a named point and orientation belonging to a particular body definition. Obtain references from the body, such as box.right or cylinder.bottom, rather than constructing them manually.

**Placement.** References can position or orient another shape relative to the source body. Supported references retain the relationship to the source geometry.

**Sketch support.** A reference can also define the coordinate system of a sketch. The selected reference belongs to the particular body version from which it was obtained. A supported historical reference can therefore remain useful after a later Boolean operation; the examples below distinguish an earlier extrusion reference from a reference on the current combined body.

Not all shapes and resulting surfaces support all reference operations. Use the supported cases described by the receiving operation.


### `extrusion_datum() -> tuple[ScalarXYZ, Frame]`

Return the extrusion reference, retaining parameter expressions.

### `orientation_frame() -> Frame`

Return the orientation of the named reference.

### `primitive_datum() -> tuple[ScalarXYZ, Frame] | None`

Return the reference coordinates and orientation of a supported primitive.

### `frame() -> Frame`

Return the reference point and its outward-facing coordinate system.

### `to_dict() -> dict[str, object]`

Return the reference name and body definition as a dictionary.

### `__init__(owner: Shape3DIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back']) -> None`



- `owner: Shape3DIR`
- `name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back']`
- `is_extrusion_datum: bool`
## cbpf.RegularPolygon2D

Create a regular polygon with fixed even side count.

### `__init__(sides: int, across_flats: Scalar | None, across_corners: Scalar | None) -> None`

Specify exactly one opposing flats or corners dimension in mm.

## cbpf.Rest

Create a round or elongated support pad.

### `Rest(width: Scalar, height: Scalar, length: Scalar | None, along: XYZ | None, direction: XYZ | None) -> PlasticFeature`

Create a round or elongated support pad.

## cbpf.Right

Draw a relative line right along a sketch axis.

### `__init__(distance: Scalar, radius: Scalar | None, name: str | None) -> None`

Draw a line of positive length.

Args:
    distance: Positive length in mm.
    radius: Optional rounding of the transition into this line.
    name: Optional semantic segment name.

## cbpf.RoundedRectangle2D

Create one centered rectangle with four equal corner radii.

### `__init__(length: Scalar, width: Scalar, radius: Scalar) -> None`

Local X size, local Y size and positive corner radius in mm.

## cbpf.ScalePivot

Select the point that remains fixed during a scale operation on the current body.
Use ScalePivot.center() for the midpoint of the current bounding box. This is not a mass centroid.
Use ScalePivot.vertex(anchor) for an original Box material corner. Choose a full three-axis Anchor, such as Anchor.BACK_TOP_RIGHT. After rotation, this point follows the original corner rather than a corner of the current bounding box.
Center selection supports Box, Sphere, Cylinder and ring Torus with ordered move, rotate and scale operations. Vertex selection supports Box only.
A ScalePivot belongs to the receiving scale operation and cannot select another body.


### `center(cls) -> ScalePivot`

Select the midpoint of the receiver's current bounds.

### `vertex(cls, anchor: Anchor) -> ScalePivot`

Select a material corner of the original authored Box.

### `to_dict() -> dict[str, object]`

Retain the semantic point selection, not observed topology.

### `__init__(kind: Literal['center', 'vertex'], anchor: Anchor | None) -> None`



- `kind: Literal['center', 'vertex']`
- `anchor: Anchor | None`
## cbpf.Sketch

Collect ordered 2D entities in a single authoring context.

### `__init__(name: str, plane: Plane | ConstructionPlane | Reference | Face, offset: Scalar, origin: tuple[Scalar, Scalar, Scalar] | None, rotation: tuple[float, float, float] | None) -> None`

Create a named sketch on a plane, object datum or native face.

Args:
    name: User-facing sketch name.
    plane: Local coordinate plane.
    offset: Signed length along a standard plane normal.
    origin: Explicit owner-local XYZ coordinates in mm.
    rotation: Fixed owner-axis XYZ rotation in degrees, applied X, Y, Z.

### `to_ir() -> SketchIR`

Return the completed immutable sketch.

Raises:
    ForgeError: The context has not successfully completed.

### `chain(start: tuple[Scalar, Scalar]) -> PathBuilder`

Start one connected open chain within this standalone sketch.

### `line(start: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar]) -> Path2D`

Author one straight line using the existing open-chain lifecycle.

Args:
    start: Initial local XY point in mm.
    end: Final local XY point in mm.

Returns:
    The finished owner-local line.

### `sheet_metal(thickness: Scalar, bend_radius: Scalar, k_factor: Scalar, rule_name: str) -> Shape3D`

Create a native sheet from one completed standalone XY blank.

Args:
    thickness: Positive sheet thickness in mm.
    bend_radius: Positive default inside bend radius in mm.
    k_factor: Neutral-axis ratio strictly between zero and one.
    rule_name: Explicit native sheet rule name.

Returns:
    The authored native sheet body.

### `extrude(distance: Scalar | tuple[ExtentSide, ExtentSide] | None, through_all: bool, dir: Direction | None, name: str | None, profiles: list[tuple[float, float]] | ProfileSelection | None, taper_deg: Scalar, start_offset: Scalar, from_object: Plane | ConstructionPlane | None, to_next: bool) -> Shape3D`

Extrude a completed sketch into solid geometry.

Args:
    distance: Signed length or independent signed extent bounds in mm.
    through_all: Deferred through extent for a same-source subtraction.
    start_offset: Signed distance along the sketch normal from the start.
    from_object: Reusable plane defining the start.
    to_next: Stop at the next body in the chosen direction.
    dir: Optional explicit direction; BOTH means total thickness.
    name: Optional authored body name.
    profiles: Exact closed regions containing local XY points, or an
        owner-local grid selection.
    taper_deg: Signed draft angle in degrees; positive expands away
        from the start plane. Nonzero taper requires a finite one-sided
        rectangle or circle without pattern or region selection.

Returns:
    An extrusion Shape3D, including separate independent text solids,
    or a deferred through-all tool for subtraction.

### `sweep(path: Sketch, scale: Scalar, name: str | None) -> Shape3D`

Carry a closed section along a straight or tangent guide.

Args:
    path: Completed open guide sketch starting at the section.
    scale: Ratio of end size to start size.
    name: Optional body name.

Returns:
    One swept solid.

### `pipe(d: Scalar, wall: Scalar | None, name: str | None) -> Shape3D`

Carry a circular section along this open guide.

Args:
    d: Outside diameter in mm.
    wall: Inward thickness below half the diameter. Omit for solid stock.
    name: Optional body name.

Returns:
    One rod or hollow tube.

### `coil(axis: Axis, pitch: Scalar | None, height: Scalar | None, turns: Scalar | None, name: str | None) -> Shape3D`

Wind this radial profile using exactly two of pitch, height and turns.

Args:
    axis: Helix axis, currently Axis.Z.
    pitch: Rise per turn in mm.
    height: Helix rise in mm, excluding the section's axial span.
    turns: Positive turn count, including fractions.
    name: Optional body name.

Returns:
    One helical solid with the original section.

### `revolve(axis: Axis | AxisLine, angle: Scalar, sym: bool, name: str | None) -> Shape3D`

Revolve a completed closed profile around a coplanar axis.

Args:
    axis: Owner-local principal direction through a positioned sketch
        origin, or an explicit coplanar AxisLine.
    angle: Positive sweep in degrees, at most 360; may be symbolic.
    sym: Split the total sweep equally either side of the sketch.
    name: Optional name of a new standalone body.

Returns:
    A Shape3D, usable directly in an explicit join or cut.

### `linear_pattern(source: Shape2D | OperationReference, count: Scalar | None, spacing: Scalar | None, extent: Scalar | None, spacing_list: list[Scalar] | None, copy_at_end: bool, direction: Axis | Vector, alignment: str, reversed: bool, auto_suppress: bool) -> OperationReference`

Repeat sketch geometry along one local in-plane direction.

Args:
    source: Earlier geometry in this Sketch.
    count: Original-inclusive number of instances, or omit with spacing and extent.
    spacing: Distance between adjacent instances in mm.
    extent: Total first-to-last distance in mm.
    spacing_list: Cyclic list of gaps in mm, with count.
    copy_at_end: Add an exact endpoint with spacing and extent.
    direction: Local Axis.X, Axis.Y or nonzero planar Vector.
    alignment: Start, center or end position of the original.
    reversed: Reverse the direction.
    auto_suppress: Suppress its exclusive applied cut on later zero count.
        Initial count must still be positive.

Returns:
    Handle to the associative row and its original source.

### `rectangular_pattern(source: Shape2D | OperationReference, count: tuple[Scalar | None, Scalar | None] | None, spacing: Scalar | tuple[Scalar | None, Scalar | None] | None, extent: tuple[Scalar | None, Scalar | None] | None, spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None, copy_at_end: bool | tuple[bool, bool], alignment: str | tuple[str, str], reversed: bool | tuple[bool, bool], suppress: list[tuple[int, int]] | None) -> OperationReference`

Repeat geometry along the two orthogonal local sketch axes.

Args:
    source: Earlier geometry in this Sketch.
    count: Original-inclusive counts along X and Y; None for a derived count.
    spacing: Shared pitch or (X pitch, Y pitch) in mm.
    extent: Independent total spans in mm.
    spacing_list: Independent cyclic gap lists in mm.
    copy_at_end: Include exact endpoints for spacing/extent directions.
    alignment: Shared alignment or (X alignment, Y alignment).
    reversed: Shared reversal or (X reversal, Y reversal).
    suppress: Initial generated circle positions to omit, by (i, j).

Returns:
    Handle to the associative grid and its original source.

### `circular_pattern(source: Shape2D | OperationReference, count: Scalar, center: tuple[float, float] | None, angle: Scalar, alignment: str, reversed: bool) -> OperationReference`

Repeat sketch geometry around a fixed local center.

### `mirror(source: Shape2D | OperationReference, axis: Axis) -> OperationReference`

Return only reflected copies across a local X or Y axis.

## cbpf.SlotArcCenter2D

A curved slot defined by its centre, start and end or sweep.

### `__init__(center: tuple[Scalar, Scalar], start: tuple[Scalar, Scalar], width: Scalar, end: tuple[Scalar, Scalar] | None, sweep: Scalar | None) -> None`

Use exactly one end direction or positive counter-clockwise sweep.

## cbpf.SlotArcThreePoint2D

A curved slot whose centreline passes through three points.

### `__init__(start: tuple[Scalar, Scalar], through: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar], width: Scalar) -> None`

Use three centreline points and the full slot width.

## cbpf.SlotCenterPoint2D

A straight slot defined by its midpoint and one cap center.

### `__init__(center: tuple[Scalar, Scalar], end: tuple[Scalar, Scalar], width: Scalar) -> None`

Use the midpoint, one semicircle center and full slot width.

## cbpf.SlotCenterToCenter2D

A straight slot between two semicircle centers.

### `__init__(p0: tuple[Scalar, Scalar], p1: tuple[Scalar, Scalar], width: Scalar) -> None`

Use two cap centers and the full slot width.

## cbpf.SlotOverall2D

A straight slot defined by its two overall endpoints.

### `__init__(p0: tuple[Scalar, Scalar], p1: tuple[Scalar, Scalar], width: Scalar) -> None`

Use overall axial ends and the full slot width.

## cbpf.SnapFit

Create a cantilever snap fit with a directed hook.

### `SnapFit(length: Scalar, thickness: Scalar, width: Scalar, catch_depth: Scalar, catch_length: Scalar, hook: XYZ, direction: XYZ | None) -> PlasticFeature`

Create a cantilever snap fit with a directed hook.

## cbpf.Sphere

A sphere centered by default, with a bounds anchor.

### `__init__(radius: Scalar | None, r: Scalar | None, d: Scalar | None, anchor: Anchor | str, name: str | None) -> None`

Create a sphere without executing geometry.

Args:
    radius: Legacy positional or keyword radius in millimeters.
    r: Positive radius; alternative to radius and d.
    d: Positive diameter; alternative to radius and r.
    anchor: Bounds datum placed at the local origin.
    name: Optional authored body name.

## cbpf.Start

Set the initial sketch-local point.

### `__init__(x: Scalar, y: Scalar, radius: Scalar | None, name: str | None) -> None`

Set the initial sketch-local point.

Args:
    x: Absolute X coordinate in mm.
    y: Absolute Y coordinate in mm.
    radius: Optional transition radius at the theoretical start.
    name: Optional semantic vertex name.

## cbpf.TOP

Alias for Anchor.TOP.

## cbpf.TaperedBox

Create a rectangular solid with a straight base and inward drafted top.

Args:
    length: Outer X dimension in mm.
    width: Outer Y dimension in mm.
    height: Total Z dimension in mm.
    from_z: Transition height measured from the bottom in mm.
    inset: Inward offset of each side at the top in mm.
    anchor: Outer bounds datum at the authored origin.
    name: Optional body name.

Returns:
    One solid composed of two native extrusions.

### `TaperedBox(length: Scalar, width: Scalar, height: Scalar, from_z: Scalar, inset: Scalar, anchor: Anchor | str, name: str | None) -> Shape3D`

Create a rectangular solid with a straight base and inward drafted top.

Args:
    length: Outer X dimension in mm.
    width: Outer Y dimension in mm.
    height: Total Z dimension in mm.
    from_z: Transition height measured from the bottom in mm.
    inset: Inward offset of each side at the top in mm.
    anchor: Outer bounds datum at the authored origin.
    name: Optional body name.

Returns:
    One solid composed of two native extrusions.

## cbpf.Text2D

Author editable text in an explicit sketch for extruded lettering.

### `__init__(text: str, height: Scalar, font: str) -> None`

Register literal text, capital height in mm and explicit font.

## cbpf.ThreadedHole

Describe a tapped hole using a native thread designation.

### `__init__(thread: str, d: Scalar | None, r: Scalar | None, depth: Scalar | None, through_all: bool | None, direction: Axis | Vector | None, tip_angle_deg: Scalar | None, hand: Literal['right', 'left'], thread_depth: Scalar | None, modeled: bool, ease_out: Scalar | Literal['standard', 'short'] | None) -> None`

Use the standard drill diameter unless an explicit d or r is supplied.

## cbpf.ToObject

Select the end of one side of a Sketch extrusion. The reference is
a standard or reusable construction plane parallel to the sketch.
The optional signed offset is measured in that side's travel
direction: positive extends past the plane, negative stops short.
Use the value in the lower or upper position of the signed extent tuple.
The reference follows its authored parameters; it is not a frozen
initial distance. Body-face termination is not included.


### `__init__(reference: Plane | ConstructionPlane, offset: Scalar) -> None`



- `reference: Plane | ConstructionPlane`
- `offset: Scalar`
## cbpf.Torus

A native ring torus around Z with an oriented bounds anchor.

### `__init__(major: Scalar, minor: Scalar, anchor: Anchor | str, name: str | None) -> None`

Create a torus intent.

Args:
    major: Radius from the axis to the tube center.
    minor: Positive tube radius smaller than major.
    anchor: Bounds datum at the local origin.
    name: Optional authored body name.

## cbpf.Tube

Create a round tube using an inward shell with both axial ends open.

Args:
    d: Positive outer diameter in mm.
    wall: Positive radial wall thickness below half the diameter.
    h: Positive axial length in mm.
    axis: Principal cylinder axis.
    anchor: Outer bounds datum at the authored origin.

Returns:
    One native cylinder followed by an inward shell.

### `Tube(d: Scalar, wall: Scalar, h: Scalar, axis: Axis, anchor: Anchor | str) -> Shape3D`

Create a round tube using an inward shell with both axial ends open.

Args:
    d: Positive outer diameter in mm.
    wall: Positive radial wall thickness below half the diameter.
    h: Positive axial length in mm.
    axis: Principal cylinder axis.
    anchor: Outer bounds datum at the authored origin.

Returns:
    One native cylinder followed by an inward shell.

## cbpf.Up

Draw a relative line up along a sketch axis.

### `__init__(distance: Scalar, radius: Scalar | None, name: str | None) -> None`

Draw a line of positive length.

Args:
    distance: Positive length in mm.
    radius: Optional rounding of the transition into this line.
    name: Optional semantic segment name.

## cbpf.Vector

Represent a Cartesian vector using three finite numeric components X, Y and Z. The components are not angles.

For example, Vector(1, 1, 0) points diagonally in the XY plane. The vector retains its magnitude, but operations that require only a direction normalize it to unit length. Vector(2, 2, 0) therefore specifies the same direction. A zero vector is valid as a value but cannot specify a direction.


### `unit_vector() -> tuple[float, float, float]`

Return the unit direction without changing this vector.

### `__init__(x: float, y: float, z: float) -> None`



- `x: float`
- `y: float`
- `z: float`
## cbpf.assembly

Turn a class with build() into a reusable named assembly factory.

Args:
    cls: Model class that authors local component occurrences.
    name: Optional assembly definition name instead of the class name.

Returns:
    An assembly factory, or a decorator constructing such factories.

### `assembly(cls: type | None, name: str | None) -> ComponentFactory[Assembly] | Callable[[type], ComponentFactory[Assembly]]`

Turn a class with build() into a reusable named assembly factory.

Args:
    cls: Model class that authors local component occurrences.
    name: Optional assembly definition name instead of the class name.

Returns:
    An assembly factory, or a decorator constructing such factories.

## cbpf.backend.solidcraft.Connector

Transport only; no model, command or protocol interpretation.

### `open() -> None`

Open the transport.

### `send(line: str) -> None`

Send one serialized message.

### `receive() -> str`

Receive one serialized message or raise a transport error.

### `close() -> None`

Release transport resources.

## cbpf.backend.solidcraft.EmbeddedConnector

Use a host command callback without MCP negotiation or a subprocess.

The callback receives the actual native command name and JSON arguments.
It returns the actual JSON object from the host, or raises an exception.
Opening and closing only delimit a guest execution; the host owns the
document, permission boundary and transaction/rollback lifecycle.

### `__init__(run: Callable[[str, str], str], logger: Logger | None) -> None`

Inject the native command runner, for example WIT commands.run.

### `configure_logging(logger: Logger) -> None`

Use the owning backend's optional logger.

### `open() -> None`

Start recording a guest session without modifying the design.

### `close() -> None`

Release the guest session without closing the host document.

### `call(name: str, arguments: dict[str, Any]) -> dict[str, Any]`

Adapt a native result to the backend's existing tool-result contract.

- `trace: list[dict[str, Any]]`
## cbpf.backend.solidcraft.SolidCraftBackend

Own a persistent native session and its supported operations.

### `__init__(command: tuple[str, ...], workspace: Path | None, connector: Connector | EmbeddedConnector | None) -> None`

Configure the executable and native filesystem permission boundary.

### `configure_logging(logger: Logger) -> None`

Use the owning Forge session's logger.

### `write_session_evidence(directory: Path) -> None`

Write exact protocol exchanges and captured runtime diagnostics.

### `open() -> None`

Start a new native design session if not already active.

### `close() -> None`

Release the session without saving or changing the design.

### `execute(model: ModelIR) -> Design`

Translate and execute geometry; return actual native identities.

### `create_drawings(model: ModelIR, name: str | None) -> tuple[Drawing, ...]`

Create declared sheets only after executing the exact model.

### `inspect_drawing(drawing: Drawing) -> dict[str, object]`

Read an explicitly created sheet from its native observed identity.

### `export(source: ExportSource, path: Path | None, format: str | None, view: str, width: int, height: int, grid: bool, axes: bool, quality: str | None, chord_mm: float | None) -> bytes | None`

Export an observed handle without starting another CAD session.

### `measure() -> tuple[BodyMeasurement, ...]`

Query actual geometry without altering the active design.

### `save(path: Path) -> None`

Save the native design only when explicitly requested.

### `screenshot(view: str, width: int, height: int, grid: bool, axes: bool) -> bytes`

Request a PNG using the supplied options; do not write files.

- `trace: tuple[dict[str, Any], ...]`
- `stderr: str`
- `last_commands: tuple[Command, ...]`
## cbpf.backend.solidcraft.SolidCraftConnector

Own SolidCraft-specific startup arguments.

### `__init__(command: tuple[str, ...], workspace: Path, timeout: float, allowed_paths: tuple[str, ...]) -> None`

Configure native startup using explicit trusted host directory grants.

Additional roots grant general native file access, not just font access.
The connector does not read host environment or discover directories.

## cbpf.backend.solidcraft.StubConnector

Replay independently authored request/response exchanges exactly.

### `__init__(exchanges: list[dict[str, Any]]) -> None`

Copy the expected wire messages without inspecting CAD intent.

### `open() -> None`

Start a fresh scripted session.

### `send(line: str) -> None`

Check the serialized request against the next fixture.

### `receive() -> str`

Return the next scripted response line.

### `close() -> None`

Release the session and reject incomplete fixture consumption.

## cbpf.cadmath

Symbolic CAD mathematics over ordinary numbers or editable parameters.

### `min(values: Scalar) -> Scalar`

Return the smallest of at least two scalar values.

### `max(values: Scalar) -> Scalar`

Return the largest of at least two scalar values.

### `sqrt(value: Scalar) -> Scalar`

Return the nonnegative square root of a unitless value.

### `abs(value: Scalar) -> Scalar`

Return the magnitude, preserving the dimensional role.

### `round(value: Scalar) -> Scalar`

Round to the nearest integer, with ties away from zero.

### `floor(value: Scalar) -> Scalar`

Round a unitless value down to an integer.

### `atan(value: Scalar) -> Scalar`

Return the inverse tangent of a unitless value, in degrees.

## cbpf.cadmath.abs

Return the magnitude, preserving the dimensional role.

### `abs(value: Scalar) -> Scalar`

Return the magnitude, preserving the dimensional role.

## cbpf.cadmath.atan

Return the inverse tangent of a unitless value, in degrees.

### `atan(value: Scalar) -> Scalar`

Return the inverse tangent of a unitless value, in degrees.

## cbpf.cadmath.floor

Round a unitless value down to an integer.

### `floor(value: Scalar) -> Scalar`

Round a unitless value down to an integer.

## cbpf.cadmath.max

Return the largest of at least two scalar values.

### `max(values: Scalar) -> Scalar`

Return the largest of at least two scalar values.

## cbpf.cadmath.min

Return the smallest of at least two scalar values.

### `min(values: Scalar) -> Scalar`

Return the smallest of at least two scalar values.

## cbpf.cadmath.round

Round to the nearest integer, with ties away from zero.

### `round(value: Scalar) -> Scalar`

Round to the nearest integer, with ties away from zero.

## cbpf.cadmath.sqrt

Return the nonnegative square root of a unitless value.

### `sqrt(value: Scalar) -> Scalar`

Return the nonnegative square root of a unitless value.

## cbpf.component

Turn a class with build() into a component authoring factory.

Args:
    cls: Model class with build(), a constructor or declared fields.
    name: Optional definition name instead of the class name.

Returns:
    A component factory, or a decorator constructing such factories.

### `component(cls: type | None, name: str | None) -> ComponentFactory[Component] | Callable[[type], ComponentFactory[Component]]`

Turn a class with build() into a component authoring factory.

Args:
    cls: Model class with build(), a constructor or declared fields.
    name: Optional definition name instead of the class name.

Returns:
    A component factory, or a decorator constructing such factories.

## cbpf.cut

Remove material from several distinct shapes with one cutting tool.

Args:
    targets: Two or more distinct current shapes in the same owner.
    tool: Separate finite cutting extrusion.

Returns:
    The terminal remaining material, which may contain zero or more bodies.

Raises:
    ForgeError: Invalid ownership, operand identity or final metadata.

### `cut(targets: tuple[Shape3D, ...], tool: Shape3D) -> Shape3D`

Remove material from several distinct shapes with one cutting tool.

Args:
    targets: Two or more distinct current shapes in the same owner.
    tool: Separate finite cutting extrusion.

Returns:
    The terminal remaining material, which may contain zero or more bodies.

Raises:
    ForgeError: Invalid ownership, operand identity or final metadata.

## cbpf.feature

Name one supported operation; initial suppression is available for cuts.

Args:
    name: Owner-local semantic feature label.
    suppressed: Initial native suppression state (for cuts).

### `feature(name: str, suppressed: bool) -> Feature`

Name one supported operation; initial suppression is available for cuts.

Args:
    name: Owner-local semantic feature label.
    suppressed: Initial native suppression state (for cuts).

## cbpf.forge.Forge

Load model intent and control an optional configured CAD backend.

### `__init__() -> None`

Create a backend-free Forge instance.

### `configure_logging(directory: Path | str, level: str) -> None`

Enable logging to a new timestamped session under a base directory.

### `configure_backend(backend: Backend) -> None`

Select a backend without opening its runtime.

Args:
    backend: Backend implementation to use for subsequent operations.

Raises:
    ForgeError: A backend session is already active.

### `open() -> None`

Start the configured backend once; no backend is also valid.

### `close() -> None`

Close the active backend, if any.

### `set_import_paths(paths: Sequence[Path | str]) -> None`

Configure ordered directories and glob patterns for model imports.

Resolve relative paths against the current directory at configuration
time. Each pattern must match at least one directory. Sort matches
within a pattern, preserve pattern order, and remove duplicates.
An empty sequence clears the configuration.

### `get_import_paths() -> tuple[Path, ...]`

Return the resolved search directories in Python lookup order.

### `load_model(source: str | bytes, filename: str | None) -> ModelIR`

Compile trusted source bytes, using configured imports if present.

### `load_file_model(path: Path | str) -> ModelIR`

Read a Python model file and delegate to the source-first API.

### `execute(model: ModelIR) -> Design`

Execute model intent without implicit output or measurement.

### `create_drawings(model: ModelIR) -> tuple[Drawing, ...]`

Create all declared drawings after successful geometry execution.

### `create_drawing(model: ModelIR, name: str) -> Drawing`

Create one explicitly named drawing of the executed model.

### `inspect_drawing(drawing: Drawing) -> dict[str, object]`

Inspect one drawing without exporting it.

### `set_export_dir(directory: Path | str) -> None`

Set the root for relative file exports; do not write anything yet.

### `export(source: ExportSource, path: Path | str | None, format: str | None, view: str, width: int, height: int, grid: bool, axes: bool, quality: str | None, chord_mm: float | None) -> Path | bytes`

Export synchronously to an absolute file path or in-memory bytes.

A filename selects the format by its extension. Without a filename,
format is required. Render options apply to design PNG only.
Mesh quality or chord_mm applies to STL only, and they are exclusive.

### `measure() -> tuple[BodyMeasurement, ...]`

Measure geometry in the active design.

### `save(path: Path | str) -> None`

Compatibility API: save the active native design to a chosen path.

### `screenshot(path: Path | str, view: str, width: int, height: int, grid: bool, axes: bool) -> None`

Compatibility API: capture a PNG to a chosen path.

- `session_directory: Path | None`
## cbpf.frontend.shapes.shape3d.Shape3D

A geometry object with shared placement and composition operations.

### `__init__(intent: Shape3DIR) -> None`

Own one immutable backend-neutral shape definition.

### `set(changes: Scalar) -> Shape3D`

Change existing model parameters after native construction.

Args:
    **changes: Named numeric or symbolic parameter values.

Returns:
    The same completed shape.

### `feature_suppress_when(source: Shape3D | PlacedHole, parameter: Scalar, below: float) -> Shape3D`

Switch the final applied cut below an existing parameter threshold.

Args:
    source: Exact previously applied cutter or placed Hole.
    parameter: Editable input or parameter-free fixed sheet length.
    below: Threshold in the declared input unit, or mm for fixed lengths.

Returns:
    The same final shape with its automatic native switch.

### `configure(active: str, columns: tuple[Parameter | Feature, ...], rows: dict[str, tuple[Cell, ...]], drives: dict[str, tuple[Parameter, Cell]] | None) -> Shape3D`

Attach one native-editable configuration to the final body.

Args:
    active: Default named row.
    columns: Editable parameters or completed named history features.
    rows: Ordered row values; True means a suppressed feature.
    drives: Independent checkbox overrides of configured parameters.

Returns:
    The same final shape, with document configuration metadata.

### `__add__(other: Shape3D | Hole | PlacedHole | PlasticFeature | PlacedPlasticFeature) -> Shape3D`

Join a shape or apply a placed native feature.

### `__or__(other: Shape3D) -> Shape3D`

Form a Boolean union of two shapes.

### `__sub__(other: Shape3D) -> Shape3D`

Subtract a solid shape; apply native holes using + instead.

### `__and__(other: Shape3D) -> Shape3D`

Keep the geometry shared by both shapes.

### `move(x: Scalar, y: Scalar, z: Scalar) -> Shape3D`

Return a new Shape3D at a relative XYZ displacement in mm.

Retain the source and relative displacement. The backend may use
the calculated initial placement when no earlier result is required.

Args:
    x: Relative displacement along X.
    y: Relative displacement along Y.
    z: Relative displacement along Z.

Returns:
    A translated shape without modifying the original.

### `rotate(axis: Axis | None, angle: Scalar | None, x: Scalar | None, y: Scalar | None, z: Scalar | None) -> Shape3D`

Rotate around the authored origin, using axis-angle or keyword XYZ.

Args:
    axis: One principal owner axis, together with angle.
    angle: Degrees about axis.
    x: Rotation about owner X in degrees; omitted means zero.
    y: Rotation about owner Y in degrees; omitted means zero.
    z: Rotation about owner Z in degrees; omitted means zero.

Returns:
    A new shape retaining the source origin, name and native history.

Raises:
    ForgeError: Invalid or mixed rotation forms, or invalid angles.

### `scale(factor: Scalar | tuple[Scalar, Scalar, Scalar], origin: XYZ | ScalePivot) -> Shape3D`

Scale material uniformly or along owner-local XYZ axes.

Args:
    factor: Positive dimensionless scalar or three XYZ factors.
    origin: Fixed XYZ point in mm or a receiver-relative ScalePivot.

Returns:
    The same material receiver, retaining ordered rigid-transform composition.

### `split(plane: Plane | ConstructionPlane, keep: Keep) -> Shape3D`

Partition the current shape with an editable owner-local plane.

Args:
    plane: Standard or transformed plane in the material owner.
    keep: Retain both sides or one oriented side of supported convex stock.

Returns:
    The partition; select a side before moving either side independently.

Raises:
    ForgeError: Invalid ownership, plane or terminal result use.

### `mirror(plane: Plane | ConstructionPlane, source: Shape3D | PlacedHole | PlacedPlasticFeature | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature] | None, feature: Feature | None) -> Shape3D`

Reflect a body or exact applied operations in its owning component.

Args:
    plane: Standard or transformed owner-local plane.
    source: Applied operand, exact result, or distinct source sequence.
    feature: Completed named feature; mutually exclusive with source.

Returns:
    Reflected body, or the same receiver with reflected features.

### `rename(name: str) -> Shape3D`

Return an immutable handle with a new authored body name.

Args:
    name: Nonempty new body name.

Returns:
    A renamed shape replacing the source among authored roots.

### `with_material(name: str, density_g_cm3: float, color: str | None) -> Shape3D`

Assign physical material intent to the final body.

Args:
    name: Design-owned material name.
    density_g_cm3: Positive density in grams per cubic centimeter.
    color: Optional opaque RGB hex default material look.

Returns:
    A new shape with unchanged geometry.

### `with_appearance(color: str) -> Shape3D`

Override the final body's display color independently of material.

Args:
    color: Opaque RGB hex color.

Returns:
    A new shape with unchanged geometry and density.

### `copy(name: str | None) -> Shape3D`

Return an independent copy without consuming the source body.

Args:
    name: Optional authored name for the independent copy.

Returns:
    A new shape retaining an explicit source dependency.

### `at(x: Scalar, y: Scalar, z: Scalar, anchor: Anchor | str | None) -> Shape3D`

Return a shape positioned at absolute XYZ coordinates in mm.

Args:
    x: Absolute X coordinate.
    y: Absolute Y coordinate.
    z: Absolute Z coordinate.
    anchor: Primitive bounds datum; None uses the inherited local origin.

Returns:
    A new positioned shape, preserving its original local datum.

Raises:
    ForgeError: Invalid coordinates or an explicit composite anchor.

### `attach(target: Reference, child: Reference) -> Shape3D`

Mate two object-owned datums, returning a new positioned child.

Args:
    target: Reference on the target primitive.
    child: Reference on this exact immutable shape.

Returns:
    A new shape with coincident points and opposed outward normals.

Raises:
    ForgeError: Invalid ownership or unsupported attachment.

### `on(target: Reference, x: Scalar, y: Scalar) -> Shape3D`

Place the local bottom on a target datum with local XY offsets.

Args:
    target: Cardinal datum on the target body.
    x: Offset along the target's local X tangent in mm.
    y: Offset along the target's local Y tangent in mm.

Returns:
    A new oriented child, without an implicit Boolean.

### `align(target: Reference, child: Reference) -> Shape3D`

Align parallel datum planes while retaining child orientation.

Args:
    target: Cardinal reference on the target primitive.
    child: Cardinal reference on this exact immutable shape.

Returns:
    A new child translated only along the target normal.

Raises:
    ForgeError: Invalid ownership or nonparallel datum planes.

### `face(selector: Faces) -> Face`

Select a planar cardinal or exact shell-relative face.

Args:
    selector: Cardinal or explicit shell-relative Faces value.

Returns:
    An immutable unresolved face reference, not a construction datum.

### `linear_pattern(source: Shape3D | PlacedHole | PlacedPlasticFeature | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature] | None, count: Scalar | None, spacing: Scalar | None, extent: Scalar | None, spacing_list: list[Scalar] | None, copy_at_end: bool, direction: Axis | Vector, alignment: str, reversed: bool, feature: Feature | None, suppress: list[int] | None) -> Shape3D`

Repeat the body or an applied operation along one local direction.

Specify count and spacing, count and extent, count and a list of gaps,
or spacing and extent with an optional final copy at the end.
Count includes the original; count one retains an editable pattern.

### `rectangular_pattern(source: Shape3D | PlacedHole | PlacedPlasticFeature | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature] | None, count: tuple[Scalar | None, Scalar | None] | None, spacing: Scalar | tuple[Scalar | None, Scalar | None] | None, extent: tuple[Scalar | None, Scalar | None] | None, spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None, copy_at_end: bool | tuple[bool, bool], plane: Plane, alignment: str | tuple[str, str], reversed: bool | tuple[bool, bool], feature: Feature | None, suppress: list[tuple[int, int]] | None) -> Shape3D`

Repeat the body or an applied operation on two local plane axes.

### `circular_pattern(source: Shape3D | PlacedHole | PlacedPlasticFeature | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature] | None, count: Scalar, angle: Scalar, axis: Axis | Vector, alignment: str, reversed: bool, feature: Feature | None, suppress: list[int] | None) -> Shape3D`

Repeat the body or an applied operation around the owner origin.

### `path_pattern(source: Shape3D | PlacedHole | PlacedPlasticFeature | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature] | None, path: Sketch, count: Scalar, spacing: Scalar, feature: Feature | None, suppress: list[int] | None) -> Shape3D`

Repeat a body or applied operation along one completed contour sketch.

The original is included. Spacing is measured along the path.
The initial contract retains identical orientation and uses a
principal-plane, unrounded, closed Polygon2D/Path2D contour.

### `fillet(radius: Scalar, edges: Edges | Anchor | list[tuple[float, float, float]], tangent_chain: bool, name: str | None) -> Shape3D`

Round selected edges with one exact radius in mm.

Combine named or semantic selections with +. Set tangent_chain=True
for native tangent propagation; the default selects exact edges only.
The optional name labels this operation, not the result body.
A list of XYZ points selects
fixed locations in the owning component's coordinates.

### `chamfer(distance: Scalar, distance2: Scalar | None, flip: bool, edges: Edges | Anchor | list[tuple[float, float, float]], tangent_chain: bool, name: str | None) -> Shape3D`

Bevel selected edges with equal or two independent setbacks in mm.

With distance2, flip requests reversed native adjacent-face order.
SolidCraft 0.50.0 rejects flip=True until orientation is qualified.
The same owner-local selection vocabulary as fillet is used.
Set tangent_chain=True to include native tangent continuations.
The optional name labels this operation, not the result body.

### `draft(angle_deg: Scalar, faces: Faces | SegmentReference | list[Faces | SegmentReference] | tuple[Faces | SegmentReference, ...], neutral_plane: Plane | ConstructionPlane, pull: Axis | Vector | None) -> Shape3D`

Tilt selected planar faces about a neutral plane.

Args:
    angle_deg: Signed nonzero draft angle in degrees.
    faces: Distinct cardinal faces or authored straight profile segments.
    neutral_plane: Standard or translated plane retaining its section.
    pull: Direction parallel or opposite to the plane normal.
        Defaults to the plane normal.

Returns:
    The same body history with the Draft operation.

### `shell(thickness: Scalar, open: Faces | list[Faces] | tuple[Faces, ...]) -> Shape3D`

Create a native inward shell with the selected faces removed.

Args:
    thickness: Positive wall thickness in mm.
    open: One or more distinct cardinal faces in component coordinates.

Returns:
    The same body history with the native shell operation.

### `fold(line: Path2D | tuple[FixedPoint, FixedPoint] | list[FixedPoint], angle: Scalar, fixed: FixedPoint | None, position: str, flip: bool) -> Shape3D`

Fold existing sheet material along a straight line.

Args:
    line: Completed Sketch.line or two fixed XY/XYZ points.
    angle: Signed bend angle in degrees.
    fixed: A fixed point on the side that stays put.
    position: Bend-zone reference: centerline, start, end or mould.
    flip: Reverse the bend direction.

Returns:
    The same sheet body with its authored fold history.

### `flange(edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges, height: Scalar, angle: Scalar, height_from: str | None, position: str | None, flip: bool) -> Shape3D`

Add native edge flanges to existing sheet material.

Args:
    edges: Fixed XYZ picks or cardinal edge-pair selectors.
    height: Positive flange height in mm.
    angle: Signed authored bend angle in degrees.
    height_from: Optional outer, inner or tangent height origin.
    position: Optional bend position relative to the selected edge.
    flip: Reverse the flange direction.

Returns:
    The same sheet body with its authored flange history.

### `hem(edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges, length: Scalar, gap: Scalar | None, flip: bool) -> Shape3D`

Fold native sheet edges back through 180 degrees.

Args:
    edges: Fixed XYZ picks or cardinal edge-pair selectors.
    length: Positive hem length in mm.
    gap: Optional positive gap in mm.
    flip: Reverse the hem direction.

Returns:
    The same sheet body with its authored hem history.

### `path_flange(edge: XYZ, path: Path2D, radius: Scalar | None) -> Shape3D`

Add a native flange along a completed straight-segment path.

Args:
    edge: Fixed XYZ point on the source sheet edge.
    path: Completed owned line-only open Sketch chain.
    radius: Optional positive bend radius in mm.

Returns:
    The same sheet body with its authored path flange history.

### `perforate(diameter: Scalar, pitch: Scalar, margin: Scalar | None, pattern: str) -> Shape3D`

Add native sheet manufacturing perforation metadata.

Args:
    diameter: Positive perforation diameter in mm.
    pitch: Positive center spacing in mm.
    margin: Optional positive edge clearance in mm.
    pattern: Staggered or square perforation pattern.

Returns:
    The same sheet body with authored manufacturing intent, not
    physical holes in its 3D boundary representation.

### `to_ir() -> Shape3DIR`

Return the immutable intent; no second tree is built.

- `vertices: NamedReferences[VertexReference]`
- `segments: NamedReferences[SegmentReference]`
- `positive: Shape3D`
- `negative: Shape3D`
- `name: str | None`
- `origin: Reference`
- `center: Reference`
- `top: Reference`
- `bottom: Reference`
- `left: Reference`
- `right: Reference`
- `front: Reference`
- `back: Reference`
## cbpf.grow

Add a signed per-side correction to an explicitly chosen dimension.

Args:
    nominal: Original numeric or symbolic dimension.
    corr: Policy or explicit signed per-side correction.
    faces: One or two affected sides; two for an overall diameter or width.

### `grow(nominal: Scalar, corr: Compensation | Scalar, faces: int) -> Scalar`

Add a signed per-side correction to an explicitly chosen dimension.

Args:
    nominal: Original numeric or symbolic dimension.
    corr: Policy or explicit signed per-side correction.
    faces: One or two affected sides; two for an overall diameter or width.

## cbpf.half

Return one half, preserving symbolic dependencies.

### `half(value: Scalar) -> Scalar`

Return one half, preserving symbolic dependencies.

## cbpf.ir.AlignmentIR

Align two parallel datum planes without rotating the child.

### `center_frame() -> Frame`

Translate the canonical child frame along the target normal.

### `origin_position() -> XYZ`

Preserve the authored origin relative to the child.

### `effective_geometry() -> PrimitiveGeometryIR`

Retain the original primitive geometry and orientation.

### `orientation_frame() -> Frame`

Retain the child's orientation without resolving its translation.

### `displacement() -> XYZ`

Project the reference-point difference onto the target normal.

### `to_dict() -> dict[str, object]`

Retain both authored reference snapshots.

### `__init__(target: Reference, child: Reference) -> None`



- `target: Reference`
- `child: Reference`
## cbpf.ir.ArcThroughSegmentIR

An exact three-point arc, from its vertex to the next vertex.

### `solver_curve_kind() -> Literal['arc']`

Identify an original three-point arc for sketch relationships.

### `solver_seed_values() -> tuple[float | ScalarIR, ...]`

Retain the exact authored intermediate point.

### `to_dict() -> dict[str, object]`

Serialize exact arc intent, not a polyline approximation.

### `__init__(name: str, through: tuple[float | ScalarIR, float | ScalarIR]) -> None`



- `name: str`
- `through: tuple[float | ScalarIR, float | ScalarIR]`
## cbpf.ir.AttachmentIR

Position and orient a child primitive using two owned references.

### `center_frame() -> Frame`

Map the canonical child frame to the mating target frame.

### `origin_position() -> XYZ`

Move the child's authored constructor origin with its geometry.

### `orientation_frame() -> Frame`

Resolve attachment orientation independently of reference coordinates.

### `effective_geometry() -> PrimitiveGeometryIR`

Return the transformed primitive supported by the current proof.

### `to_dict() -> dict[str, object]`

Preserve both reference dependencies, not just resolved coordinates.

### `__init__(target: Reference, child: Reference, surface_offset: tuple[ScalarValue, ScalarValue] | None) -> None`



- `target: Reference`
- `child: Reference`
- `surface_offset: tuple[ScalarValue, ScalarValue] | None`
- `requires_observed_support: bool`
## cbpf.ir.AxisLineIR

An infinite line through a symbolic point in the owner frame.

### `to_dict() -> dict[str, object]`

Retain the authored point and fixed unit direction.

### `__init__(origin: ScalarXYZ, direction: XYZ) -> None`



- `origin: ScalarXYZ`
- `direction: XYZ`
## cbpf.ir.BodyCopyIR

An independent native copy of an authored source body.

### `lineage() -> Lineage`

Expose the dependency without sharing its private receiver history.

### `to_dict() -> dict[str, object]`

Retain the source dependency for inspection.

### `__init__(source: Shape3DIR) -> None`



- `source: Shape3DIR`
## cbpf.ir.BodyMirrorIR

An ordered reflection of one previously constructed body.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the authored plane.

### `lineage() -> Lineage`

Expose the dependency without sharing its private receiver history.

### `origin_position() -> XYZ`

Read a numeric reflected datum for numeric inspection.

### `origin_coordinates() -> ScalarXYZ`

Reflect the authored datum without evaluating symbolic coordinates.

### `to_dict() -> dict[str, object]`

Retain the native reflection dependency.

### `__init__(source: Shape3DIR, plane: Plane | ConstructionPlaneIR) -> None`



- `source: Shape3DIR`
- `plane: Plane | ConstructionPlaneIR`
## cbpf.ir.BodyPatternIR

Repeat one body or exact applied operations in its history.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the optional guide and exact earlier operation snapshots.

### `initial_row(axis: int) -> tuple[tuple[float, ...], float | None]`

Evaluate one authored linear direction without freezing expressions.

### `lineage() -> Lineage`

Distinguish a feature repetition from a whole-body repetition.

### `feature_sources() -> tuple[Shape3DIR, ...]`

Resolve the selected operations using the same offsets as FeatureMirrorIR.

### `feature_source() -> Shape3DIR`

Return the sole selected operation when a command requires one.

### `to_dict() -> dict[str, object]`

Serialize authored pattern quantities, never native IDs.

### `suppression_grid() -> tuple[tuple[int, int], ...]`

Represent omitted positions on a grid, using one row for other modes.

### `suppression_axes() -> tuple[tuple[str, str], tuple[bool, bool]]`

Order initial positions by authored axis or path travel direction.

### `__init__(source: Shape3DIR, kind: Literal['linear', 'rectangular', 'circular', 'path'], counts: tuple[ScalarValue | None, ...], spacing: tuple[ScalarValue | None, ...], direction: XYZ, direction2: XYZ | None, angle: ScalarValue, alignment: tuple[str, ...], reversed: tuple[bool, ...], path: SketchIR | None, operation_refs: tuple[int, ...] | None, suppress: tuple[int | tuple[int, int], ...], extent: ScalarValue | None, spacing_list: tuple[ScalarValue, ...] | None, copy_at_end: bool, extent2: ScalarValue | None, spacing_list2: tuple[ScalarValue, ...] | None, copy_at_end2: bool) -> None`



- `source: Shape3DIR`
- `kind: Literal['linear', 'rectangular', 'circular', 'path']`
- `counts: tuple[ScalarValue | None, ...]`
- `spacing: tuple[ScalarValue | None, ...]`
- `direction: XYZ`
- `direction2: XYZ | None`
- `angle: ScalarValue`
- `alignment: tuple[str, ...]`
- `reversed: tuple[bool, ...]`
- `path: SketchIR | None`
- `operation_refs: tuple[int, ...] | None`
- `suppress: tuple[int | tuple[int, int], ...]`
- `extent: ScalarValue | None`
- `spacing_list: tuple[ScalarValue, ...] | None`
- `copy_at_end: bool`
- `extent2: ScalarValue | None`
- `spacing_list2: tuple[ScalarValue, ...] | None`
- `copy_at_end2: bool`
- `initial_counts: tuple[int, ...]`
- `has_feature_source: bool`
## cbpf.ir.BodyRenameIR

A native body rename retaining its source geometry.

### `lineage() -> Lineage`

Preserve the authored receiver through a transformation.

### `transform_datum(origin: ScalarXYZ, basis: Frame) -> tuple[ScalarXYZ, Frame]`

A label change preserves the source's point and orientation.

### `to_dict() -> dict[str, object]`

Retain the source dependency and requested label.

### `__init__(source: Shape3DIR, name: str) -> None`



- `source: Shape3DIR`
- `name: str`
## cbpf.ir.BodyRotateIR

Ordered rigid body rotation about the source's authored origin.

### `lineage() -> Lineage`

Preserve the authored receiver through a transformation.

### `scale_pivot_relative(anchor: Anchor, pivot: ScalePivot) -> ScalarXYZ`

Rotate the original relative vector, retaining symbolic angles.

### `transform_datum(origin: ScalarXYZ, basis: Frame) -> tuple[ScalarXYZ, Frame]`

Rotate the authored datum about the exact source's authored origin.

### `to_dict() -> dict[str, object]`

Retain the source and degrees, not native identities.

### `__init__(source: Shape3DIR, angles: ScalarXYZ) -> None`



- `source: Shape3DIR`
- `angles: ScalarXYZ`
## cbpf.ir.BooleanIR

Composite geometry with an ordered target and tool Shape.

### `allows_feature_name() -> bool`

Permit existing feature labels and finite sketch joins.

### `is_named_sketch_join() -> bool`

Identify a finite sketch join eligible for a feature label.

### `provides_named_feature_faces() -> bool`

Recognize finite sketch joins and supported sketch cuts.

### `lineage() -> Lineage`

Keep material receiver and tool branches separate by identity.

### `is_direct_revolve_join() -> bool`

Identify an authored join with an unshifted, unnamed revolve operand.

### `origin_coordinates() -> ScalarXYZ`

Keep the authored origin of the Boolean's left operand.

### `has_associative_datum() -> bool`

A join retains the existing associative support eligibility.

### `associative_datum(owner: Shape3DIR, normal: XYZ) -> tuple[ScalarXYZ, Frame] | None`

Resolve the outermost support of an authored join.

### `to_dict() -> dict[str, object]`

Preserve the authored dependency tree.

### `__init__(left: Shape3DIR, right: Shape3DIR, operation: Literal['join', 'cut', 'intersect']) -> None`



- `left: Shape3DIR`
- `right: Shape3DIR`
- `operation: Literal['join', 'cut', 'intersect']`
## cbpf.ir.BoxIR

Immutable box centered on the XYZ origin, in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

### `allows_feature_name() -> bool`

A Box creation retains its existing feature-name eligibility.

### `half_extents() -> ScalarXYZ`

Return exact authored box half dimensions.

### `material_vertex_offset(anchor: Anchor) -> ScalarXYZ`

A complete Box corner is an actual material vertex.

### `local_cardinal_half_extents() -> ScalarXYZ`

Return local box supports; the authored axes are Cartesian.

### `associative_datum(owner: Shape3DIR, normal: XYZ) -> tuple[ScalarXYZ, Frame] | None`

Supply qualified analytic support when participating in a join.

### `reoriented(frame: Frame) -> BoxIR`

Permute authored dimensions for a Cartesian attachment frame.

### `to_dict() -> dict[str, object]`

Return the box inspection representation.

### `__init__(length: float | ScalarIR, width: float | ScalarIR, height: float | ScalarIR) -> None`



- `length: float | ScalarIR`
- `width: float | ScalarIR`
- `height: float | ScalarIR`
## cbpf.ir.Circle2DIR

Circle in sketch-local coordinates.

### `with_position(position: tuple[float | ScalarIR, float | ScalarIR]) -> Self`

Reconstruct this entity with its existing validated constructor.

### `solver_curve_kind() -> Literal['circle']`

Identify a complete circular curve for sketch relationships.

### `solver_seed_values() -> tuple[float | ScalarIR, ...]`

Expose the exact original center coordinates and diameter.

### `to_dict() -> dict[str, object]`

Serialize authored geometry.

### `__init__(diameter: float | ScalarIR, position: tuple[float | ScalarIR, float | ScalarIR]) -> None`



- `diameter: float | ScalarIR`
- `position: tuple[float | ScalarIR, float | ScalarIR]`
## cbpf.ir.ComponentIR

A local solid definition with one implicit identity occurrence.

### `to_dict() -> dict[str, object]`

Return the definition without native identities.

### `__init__(name: str, objects: tuple[Shape3DIR | ComponentIR | OccurrenceOperationIR, ...], occurrence_name: str | None, material: MaterialIR | None, appearance: str | None, assembly: bool, anchors: tuple[tuple[str, AnchorFrame], ...]) -> None`



- `name: str`
- `objects: tuple[Shape3DIR | ComponentIR | OccurrenceOperationIR, ...]`
- `occurrence_name: str | None`
- `material: MaterialIR | None`
- `appearance: str | None`
- `assembly: bool`
- `anchors: tuple[tuple[str, AnchorFrame], ...]`
- `operations: OperationCollection[OccurrenceOperationIR]`
## cbpf.ir.ConeIR

An axial cone or frustum with a positive base and nonnegative top.

### `support_intervals() -> tuple[tuple[Scalar, Scalar], tuple[Scalar, Scalar], tuple[Scalar, Scalar]]`

Return world coordinate bounds relative to the native base center.

### `bounds_midpoint() -> tuple[Scalar, Scalar, Scalar]`

Return the bounds midpoint relative to the base center.

### `half_extents() -> ScalarXYZ`

Return half the exact oriented support intervals.

### `orientation_frame() -> Frame`

Return the authored axial orientation.

### `to_dict() -> dict[str, object]`

Serialize the authored geometry without numeric substitution.

### `__init__(diameter: Scalar, height: Scalar, top_diameter: Scalar, axis: Axis | Vector | str) -> None`



- `diameter: Scalar`
- `height: Scalar`
- `top_diameter: Scalar`
- `axis: Axis | Vector | str`
## cbpf.ir.CylinderIR

A centered cylinder with an authored Cartesian axis direction.

### `half_extents() -> ScalarXYZ`

Return the exact oriented cylindrical support half extents.

### `local_cardinal_half_extents() -> ScalarXYZ`

Return radial and axial supports before applying the authored axis.

### `orientation_frame() -> Frame`

Return the authored axial orientation.

### `reoriented(frame: Frame) -> CylinderIR`

Retain authored dimensions and use the mating frame's axis.

### `to_dict() -> dict[str, object]`

Return dimensions and the authored axis without losing magnitude.

### `__init__(diameter: float | ScalarIR, height: float | ScalarIR, axis: Axis | Vector | str) -> None`



- `diameter: float | ScalarIR`
- `height: float | ScalarIR`
- `axis: Axis | Vector | str`
## cbpf.ir.DraftIR

Tilt selected planar faces about an authored neutral plane.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the selected faces and authored neutral plane.

### `to_dict() -> dict[str, object]`

Retain the authored operation and no transient face identities.

### `__init__(source: Shape3DIR, angle_deg: ScalarValue, faces: tuple[Faces | str, ...], neutral_plane: Plane | ConstructionPlaneIR, pull: XYZ | None) -> None`



- `source: Shape3DIR`
- `angle_deg: ScalarValue`
- `faces: tuple[Faces | str, ...]`
- `neutral_plane: Plane | ConstructionPlaneIR`
- `pull: XYZ | None`
## cbpf.ir.EdgeModifierIR

One native edge modification and its authored selection.

### `operation_name_receiver() -> Shape3DIR`

Expose the exact material receiver of this named modifier.

### `allows_feature_pattern() -> bool`

An applied fillet or chamfer is an eligible repeat source.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the authored selection.

### `to_dict() -> dict[str, object]`

Retain modifier intent rather than transient native edge indices.

### `__init__(source: Shape3DIR, size: ScalarValue, edges: Edges, kind: Literal['fillet', 'chamfer'], distance2: ScalarValue | None, flip: bool, tangent_chain: bool) -> None`



- `source: Shape3DIR`
- `size: ScalarValue`
- `edges: Edges`
- `kind: Literal['fillet', 'chamfer']`
- `distance2: ScalarValue | None`
- `flip: bool`
- `tangent_chain: bool`
## cbpf.ir.ExtrudeIR

One solid extrusion from an immutable sketch or planar expression.

### `has_associative_datum() -> bool`

Keep the existing authored extrusion reference eligibility.

### `associative_datum(owner: Shape3DIR, normal: XYZ) -> tuple[ScalarXYZ, Frame] | None`

Resolve the supported authored cardinal extent in owner coordinates.

### `allows_join_operand_reference() -> bool`

Retain this family's existing independent join-reference eligibility.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the exact profile and authored termination references.

### `bounds() -> tuple[float, float]`

Resolve signed extent along the sketch normal for numeric inspection.

### `authored_interval() -> tuple[ScalarValue, ScalarValue]`

Retain the signed authored extrusion interval.

### `travel_interval() -> tuple[ScalarValue, ScalarValue]`

Retain finite endpoints relative to the selected start.

### `profile_side_extent(sketch_frame: Frame, normal: XYZ) -> ScalarValue`

Resolve only exact side extrema of a single supported profile.

### `to_dict() -> dict[str, object]`

Retain authored distance convention and source dependency.

### `__init__(source: SketchIR | Shape2DIR, distance: ScalarValue | tuple[ExtentSideIR, ExtentSideIR] | None, direction: Direction | None, through_all: bool, profiles: ProfileSelectionIR | None, taper_deg: float | ScalarIR, start_offset: ScalarValue, from_object: Plane | ConstructionPlaneIR | None, to_next: bool) -> None`



- `source: SketchIR | Shape2DIR`
- `distance: ScalarValue | tuple[ExtentSideIR, ExtentSideIR] | None`
- `direction: Direction | None`
- `through_all: bool`
- `profiles: ProfileSelectionIR | None`
- `taper_deg: float | ScalarIR`
- `start_offset: ScalarValue`
- `from_object: Plane | ConstructionPlaneIR | None`
- `to_next: bool`
- `is_unbounded: bool`
- `has_reference_extent: bool`
- `has_extended_extent: bool`
## cbpf.ir.FeatureMirrorIR

Reflect exact applied operations while preserving their receiver.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the mirror plane and exact earlier operation snapshots.

### `lineage() -> Lineage`

Keep the original receiver and its operation history.

### `feature_sources() -> tuple[Shape3DIR, ...]`

Resolve the selected operations in their original timeline order.

### `to_dict() -> dict[str, object]`

Serialize authored selection without backend feature names.

### `__init__(source: Shape3DIR, plane: Plane | ConstructionPlaneIR, operation_refs: tuple[int, ...]) -> None`



- `source: Shape3DIR`
- `plane: Plane | ConstructionPlaneIR`
- `operation_refs: tuple[int, ...]`
## cbpf.ir.HoleIR

Ordered drilling operation on exactly one source body.

### `provides_named_feature_faces() -> bool`

A named hole supplies its qualified generated face references.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the exact placement reference when one was authored.

### `lineage() -> Lineage`

Preserve the applied native operand's exact authored identity.

### `to_dict() -> dict[str, object]`

Retain the receiver, entry and dimensions, not backend identifiers.

### `__init__(source: Shape3DIR, diameter: ScalarValue | None, depth: ScalarValue | Depth, entry: ScalarXYZ, direction: XYZ | None, options: CounterboreIR | CountersinkIR | HoleThreadIR | None, face: Face | None, authored_source: object | None, tip_angle_deg: ScalarValue | None) -> None`



- `source: Shape3DIR`
- `diameter: ScalarValue | None`
- `depth: ScalarValue | Depth`
- `entry: ScalarXYZ`
- `direction: XYZ | None`
- `options: CounterboreIR | CountersinkIR | HoleThreadIR | None`
- `face: Face | None`
- `authored_source: object | None`
- `tip_angle_deg: ScalarValue | None`
## cbpf.ir.LineSegmentIR

One straight segment from its vertex to the next vertex.

### `solver_curve_kind() -> Literal['line']`

Identify a straight curve for sketch relationships.

### `solver_seed_values() -> tuple[float | ScalarIR, ...]`

A straight segment has no additional authored seed coordinates.

### `to_dict() -> dict[str, object]`

Serialize the authored segment.

### `__init__(name: str) -> None`



- `name: str`
## cbpf.ir.LoftIR

Two distinct standalone closed sections in their authored order.

### `has_associative_datum() -> bool`

Keep the existing authored loft reference eligibility.

### `associative_datum(owner: Shape3DIR, normal: XYZ) -> tuple[ScalarXYZ, Frame]`

Resolve the exact authored support of the loft sections.

### `allows_join_operand_reference() -> bool`

Retain this family's existing independent join-reference eligibility.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Retain exact ordered section identities, not merged contour names.

### `support_extent(normal: XYZ) -> ScalarValue`

Resolve qualified cap support along the section axis.

### `to_dict() -> dict[str, object]`

Retain the ordered associative sections.

### `__init__(sections: tuple[SketchIR, SketchIR]) -> None`



- `sections: tuple[SketchIR, SketchIR]`
## cbpf.ir.ModelIR

Ordered immutable collection of model geometry and placement actions.

### `for_local_plan(cls, objects: tuple[OwnerObject, ...]) -> ModelIR`

Project validated geometry without deriving document-level switches.

### `to_dict() -> dict[str, object]`

Return inspection data with owner-local references.

### `__init__(objects: tuple[OwnerObject, ...], configuration: ConfigurationIR | None, drawings: tuple[DrawingIR, ...], parameter_edits: tuple[ParameterEditIR, ...], exploded_views: tuple[ExplodedViewIR, ...], active_exploded_view: str | None, _resolve_automatic_patterns: InitVar[bool]) -> None`



- `objects: tuple[OwnerObject, ...]`
- `configuration: ConfigurationIR | None`
- `drawings: tuple[DrawingIR, ...]`
- `parameter_edits: tuple[ParameterEditIR, ...]`
- `exploded_views: tuple[ExplodedViewIR, ...]`
- `active_exploded_view: str | None`
- `parameters: tuple[ParameterIR, ...]`
- `parameter_edit_values: tuple[tuple[tuple[str, float], ...], ...]`
## cbpf.ir.Move3DIR

An ordered relative translation of a previously constructed body.

### `displacement() -> ScalarXYZ`

Return the originally authored relative offset.

### `to_dict() -> dict[str, object]`

Retain the source history and relative displacement.

### `__init__(source: Shape3DIR, offset: ScalarXYZ) -> None`



- `source: Shape3DIR`
- `offset: ScalarXYZ`
## cbpf.ir.OccurrenceIR

Linked occurrence with copy-time inheritance or fresh identity pose.

### `operands() -> OperandCollection`

Retain the exact source occurrence or definition.

### `validate_in_owner(owner: _OwnerChronology, before: int) -> None`

Validate linked-copy chronology and register the new occurrence.

### `update_poses(poses: OwnerPoses) -> None`

Snapshot the earlier source pose or start a fresh identity instance.

### `to_owner_dict(indices: dict[int, int]) -> dict[str, object]`

Bind the existing linked-copy payload to its exact source index.

### `to_dict(source_index: int) -> dict[str, object]`

Serialize a model-local source reference, not a native ID.

### `__init__(source: ComponentIR | OccurrenceIR, name: str | None, inherit_pose: bool) -> None`



- `source: ComponentIR | OccurrenceIR`
- `name: str | None`
- `inherit_pose: bool`
## cbpf.ir.OccurrencePatternIR

Repeat an exact earlier occurrence along an owner-frame direction.

### `operands() -> OperandCollection`

Retain the exact original-inclusive occurrence seed.

### `validate_in_owner(owner: _OwnerChronology, before: int) -> None`

Require one earlier source and record terminal pattern membership.

### `to_owner_dict(indices: dict[int, int]) -> dict[str, object]`

Bind the existing pattern payload to its exact source index.

### `to_dict(source_index: int) -> dict[str, object]`

Serialize the exact authored reference and symbolic quantities.

### `__init__(source: ComponentIR | OccurrenceIR, count: ScalarValue, spacing: ScalarValue, direction: tuple[float, float, float]) -> None`



- `source: ComponentIR | OccurrenceIR`
- `count: ScalarValue`
- `spacing: ScalarValue`
- `direction: tuple[float, float, float]`
## cbpf.ir.PathIR

One connected planar path, with an explicit material boundary role.

### `is_profile_expression() -> bool`

Only closed paths describe material regions.

### `shared_vertex_index(first: str, second: str) -> int | None`

Resolve authored connectivity, never coordinate coincidence or BRep.

### `segment_names() -> tuple[str, ...]`

Return boundary names including intended fillet arcs.

### `with_position(position: tuple[float | ScalarIR, float | ScalarIR]) -> Self`

Reconstruct a closed path at an absolute local position.

### `reflected(sx: int, sy: int) -> Self`

Calculate reflected closed coordinates without freezing parameters.

### `solver_seed_values() -> tuple[float | ScalarIR, ...]`

Expose original coordinates and segment seeds, excluding fillets.

### `to_dict() -> dict[str, object]`

Keep connectivity tags while serializing only the original geometry.

### `__init__(vertices: tuple[PathVertexIR, ...], segments: tuple[LineSegmentIR | ArcThroughSegmentIR | TangentArcSegmentIR, ...], position: tuple[float | ScalarIR, float | ScalarIR], closed: bool) -> None`



- `vertices: tuple[PathVertexIR, ...]`
- `segments: tuple[LineSegmentIR | ArcThroughSegmentIR | TangentArcSegmentIR, ...]`
- `position: tuple[float | ScalarIR, float | ScalarIR]`
- `closed: bool`
- `points: tuple[tuple[float | ScalarIR, float | ScalarIR], ...]`
## cbpf.ir.PathVertexIR

One vertex of an authored path.

### `to_dict() -> dict[str, object]`

Serialize the authored vertex.

### `__init__(point: tuple[float | ScalarIR, float | ScalarIR], name: str | None, radius: float | ScalarIR | None) -> None`



- `point: tuple[float | ScalarIR, float | ScalarIR]`
- `name: str | None`
- `radius: float | ScalarIR | None`
## cbpf.ir.PlacementIR

An ordered rigid placement action, not a component definition.

### `operands() -> OperandCollection`

Retain the target and any exact relative-placement references.

### `validate_in_owner(owner: _OwnerChronology, before: int) -> None`

Require earlier participants and preserve placement chronology.

### `evaluate(poses: OwnerPoses) -> Pose`

Calculate this action's pose from the preceding owner state.

### `update_poses(poses: OwnerPoses) -> None`

Apply this exact authored action to its earlier occurrence.

### `to_owner_dict(indices: dict[int, int]) -> dict[str, object]`

Bind the existing placement payload to its target and support.

### `to_dict(target_index: int, indices: dict[int, int] | None) -> dict[str, object]`

Serialize target reference and ordered operation.

### `__init__(target: ComponentIR | OccurrenceIR, operation: str, xyz: ScalarXYZ | None, rotation: tuple[float, float, float] | None, relative: RelativePlacementIR | None) -> None`



- `target: ComponentIR | OccurrenceIR`
- `operation: str`
- `xyz: ScalarXYZ | None`
- `rotation: tuple[float, float, float] | None`
- `relative: RelativePlacementIR | None`
## cbpf.ir.Position3DIR

An absolute target for a selected datum on the original shape.

### `displacement() -> ScalarXYZ`

Derive a relative offset from the requested absolute datum.

### `origin_coordinates() -> ScalarXYZ`

Return the requested origin without adding a cancelling displacement.

### `to_dict() -> dict[str, object]`

Retain the absolute coordinates and selected datum, not a derived offset.

### `__init__(source: Shape3DIR, target: ScalarXYZ, anchor: Anchor | str | None) -> None`



- `source: Shape3DIR`
- `target: ScalarXYZ`
- `anchor: Anchor | str | None`
## cbpf.ir.Rectangle2DIR

Centered rectangle in sketch-local coordinates.

### `with_position(position: tuple[float | ScalarIR, float | ScalarIR]) -> Self`

Reconstruct this entity with its existing validated constructor.

### `to_dict() -> dict[str, object]`

Serialize authored geometry.

### `__init__(length: float | ScalarIR, width: float | ScalarIR, position: tuple[float | ScalarIR, float | ScalarIR]) -> None`



- `length: float | ScalarIR`
- `width: float | ScalarIR`
- `position: tuple[float | ScalarIR, float | ScalarIR]`
## cbpf.ir.RevolveIR

One closed sketch revolved about a coplanar owner-local line.

### `allows_join_operand_reference() -> bool`

Retain this family's existing independent join-reference eligibility.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Retain the authored section and axis as distinct roles.

### `to_dict() -> dict[str, object]`

Retain the exact source, axis and sweep.

### `__init__(source: SketchIR, axis: AxisLineIR, angle: ScalarValue, sym: bool) -> None`



- `source: SketchIR`
- `axis: AxisLineIR`
- `angle: ScalarValue`
- `sym: bool`
## cbpf.ir.ScaleIR

Scale one material receiver about a fixed or associated point.

### `material_restriction() -> RestrictedMaterial`

Declare the current scaled-result continuation restriction.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the authored pivot.

### `lineage() -> Lineage`

Retain the same material receiver, not a new partition.

### `origin_coordinates() -> ScalarXYZ`

Transform the authored origin while retaining its dependencies.

### `factors() -> ScalarXYZ`

Return the three factors without changing the authored form.

### `scale_pivot_relative(anchor: Anchor, pivot: ScalePivot) -> ScalarXYZ`

Scale the original material point's relative length vector.

### `pivot_coordinates() -> ScalarXYZ`

Resolve the selected point before this scale, retaining expressions.

### `to_dict() -> dict[str, object]`

Retain the authored factor form, expressions and point selector.

### `__init__(source: Shape3DIR, factor: ScalarValue | ScalarXYZ, origin: XYZ | ScalePivot) -> None`



- `source: Shape3DIR`
- `factor: ScalarValue | ScalarXYZ`
- `origin: XYZ | ScalePivot`
## cbpf.ir.Shape2DIR

A planar geometry definition, not necessarily a material profile.

### `entity_geometry() -> Entity2DIR | None`

Return calculated planar entity geometry, if represented by one entity.

### `is_profile_expression() -> bool`

Identify a material expression without evaluating CAD geometry.

- `operations: OperationCollection[OperationIR]`
## cbpf.ir.Shape3DIR

One primitive or composite geometry with local XYZ position.

### `extrusion_sketch() -> SketchIR | None`

Return the finite sketch applied at this exact history result.

### `operation_names() -> tuple[str, ...]`

Return names on the supported ordered material history.

### `named_operations() -> tuple[tuple[str, Shape3DIR], ...]`

Retain each named operation's exact authored result, newest first.

### `join_operands() -> tuple[Shape3DIR, ...]`

Return the original receiver and the tools of a pure join spine.

### `join_edge_index(selection: Edges) -> int`

Bind named source roles to one authored join, ignoring inherited names.

### `translated(x: ScalarValue, y: ScalarValue, z: ScalarValue) -> Shape3DIR`

Retain the source and relative displacement in the operation history.

### `rotated(x: ScalarValue, y: ScalarValue, z: ScalarValue) -> Shape3DIR`

Rotate about the authored origin, preserving an ordered native feature.

### `positioned(x: ScalarValue, y: ScalarValue, z: ScalarValue, anchor: Anchor | str | None) -> Shape3DIR`

Place the selected datum absolutely, retaining the constructor datum.

### `absolute_placement_coordinates(target: ScalarXYZ, anchor: Anchor | str | None) -> tuple[ScalarXYZ, ScalarXYZ]`

Resolve desired and current coordinates of the authored local origin.

### `scale_pivot_relative(pivot: ScalePivot) -> ScalarXYZ`

Ask the exact producer for a point relative to the authored origin.

### `origin_position() -> XYZ`

Resolve a numeric authored origin for operations requiring a rigid frame.

### `origin_coordinates() -> ScalarXYZ`

Preserve the authored origin through ordered symbolic body moves.

### `literal_placement_source() -> tuple[Shape3DIR, XYZ] | None`

Resolve the original primitive or relative placement and literal moves.

The result is calculated from the original history, not stored as a
second shape. Symbolic displacement retains its separate evaluation path.

### `literal_primitive_placement() -> tuple[Shape3DIR, XYZ] | None`

Resolve a directly constructed analytic primitive and displacement.

### `relative_placement() -> PrimitivePlacementIR | None`

Read the exact Attach or Align operation through literal moves.

### `literal_primitive_geometry() -> PrimitiveGeometryIR | None`

Read the analytic primitive through literal relative translations.

### `center_position() -> tuple[float, float, float]`

Resolve the centered geometry position without backend knowledge.

### `primitive_center_coordinates() -> ScalarXYZ`

Resolve primitive center coordinates while retaining symbolic dimensions.

### `primitive_cardinal_datum(normal: XYZ, snap: bool) -> tuple[ScalarXYZ, Frame] | None`

Resolve an analytic primitive's exact authored local support.

### `has_associative_datum() -> bool`

Ask the exact operation, not a concrete producer list.

### `associative_datum(normal: XYZ) -> tuple[ScalarXYZ, Frame]`

Resolve the operation-owned datum in this exact shape's coordinates.

### `local_frame() -> Frame`

Return the primitive's numeric canonical center frame.

### `orientation_frame() -> Frame`

Resolve orientation without evaluating symbolic lengths or position.

### `primitive_geometry() -> PrimitiveGeometryIR`

Resolve the primitive dimensions and orientation for lowering.

### `to_dict() -> dict[str, object]`

Return inspectable geometry, datum and local placement.

### `__init__(geometry: Shape3DOperationIR | SplitSideIR, position: tuple[float, float, float], anchor: Anchor | str, name: str | None, feature_name: str | None, operation_name: str | None, material: MaterialIR | None, appearance: str | None, feature_suppressed: bool) -> None`



- `producer: Shape3DOperationIR`
- `operations: ShapeOperationCollection`
- `geometry: Shape3DOperationIR | SplitSideIR`
- `position: tuple[float, float, float]`
- `anchor: Anchor | str`
- `name: str | None`
- `feature_name: str | None`
- `operation_name: str | None`
- `material: MaterialIR | None`
- `appearance: str | None`
- `feature_suppressed: bool`
## cbpf.ir.ShapeIR

Common contract for authored geometry in any dimension.

### `to_dict() -> dict[str, object]`

Serialize the authored geometry definition.

- `operations: OperationCollection[OperationIR]`
## cbpf.ir.ShellIR

One native inward shell with exact authored cardinal openings.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the authored selection.

### `to_dict() -> dict[str, object]`

Retain the source history, positive length and cardinal openings.

### `__init__(source: Shape3DIR, thickness: ScalarValue, open_faces: tuple[Faces, ...]) -> None`



- `source: Shape3DIR`
- `thickness: ScalarValue`
- `open_faces: tuple[Faces, ...]`
## cbpf.ir.SketchIR

One named sketch containing ordered authored entities.

Entity identity is its index within this immutable owner, including open paths.

### `entity_source(index: int) -> Shape2DIR`

Return the exact current expression at a local entity index.

### `entity_geometry(index: int) -> Entity2DIR`

Calculate one entity without changing its authored expression.

### `entity_geometries() -> tuple[Entity2DIR, ...]`

Calculate entities in their existing owner order.

### `operation_source(operation: SketchOperationIR) -> Shape2DIR | SketchOperationIR`

Resolve the source of one exact operation in this sketch.

### `standard_basis() -> Frame`

Return the authored standard-plane basis in owner coordinates.

### `standard_origin() -> ScalarXYZ`

Return the owner-local origin without evaluating length expressions.

### `associative_frame() -> tuple[ScalarXYZ, Frame]`

Resolve the existing standard or associated extrusion sketch frame.

### `to_dict() -> dict[str, object]`

Serialize independently of any solid or extrusion.

### `__init__(name: str, plane: Plane | ConstructionPlaneIR | Reference | Face, entities: tuple[Shape2DIR, ...], patterns: tuple[SketchOperationIR, ...], offset: ScalarValue, origin: ScalarXYZ | None, rotation: XYZ | None, dimensions: SketchDimensionsIR | None, projections: tuple[SketchProjectionIR, ...]) -> None`



- `name: str`
- `plane: Plane | ConstructionPlaneIR | Reference | Face`
- `entities: tuple[Shape2DIR, ...]`
- `patterns: tuple[SketchOperationIR, ...]`
- `offset: ScalarValue`
- `origin: ScalarXYZ | None`
- `rotation: XYZ | None`
- `dimensions: SketchDimensionsIR | None`
- `projections: tuple[SketchProjectionIR, ...]`
- `open_path: PathIR | None`
- `operations: OperationCollection[SketchOperationIR]`
## cbpf.ir.SphereIR

A centered sphere defined by its positive radius in millimeters.

### `half_extents() -> ScalarXYZ`

Return the identical support radius on all three axes.

### `local_cardinal_half_extents() -> ScalarXYZ`

Return equal radial supports, retaining the authored datum expression.

### `reoriented(frame: Frame) -> SphereIR`

A sphere retains its original geometry under rotation.

### `to_dict() -> dict[str, object]`

Return the sphere inspection representation.

### `__init__(radius: float | ScalarIR) -> None`



- `radius: float | ScalarIR`
## cbpf.ir.SplitIR

Partition one exact authored material source by an oriented owner-local plane.

### `material_restriction() -> RestrictedMaterial`

Distinguish a complete partition from one retained result.

### `auxiliary_operands() -> tuple[OperandReference, ...]`

Expose the authored plane.

### `lineage() -> Lineage`

Expose a material dependency, not a continuing scalar receiver.

### `to_dict() -> dict[str, object]`

Retain the complete partition intent and editable plane.

### `__init__(source: Shape3DIR, plane: Plane | ConstructionPlaneIR, keep: Keep) -> None`



- `source: Shape3DIR`
- `plane: Plane | ConstructionPlaneIR`
- `keep: Keep`
## cbpf.ir.TorusIR

A ring torus centered around its local Z axis.

### `half_extents() -> ScalarXYZ`

Return the support of the authored ring around local Z.

### `to_dict() -> dict[str, object]`

Retain the two authored radii.

### `__init__(major: float | ScalarIR, minor: float | ScalarIR) -> None`



- `major: float | ScalarIR`
- `minor: float | ScalarIR`
## cbpf.midpoint

Return the mean of two values without flattening expressions.

### `midpoint(a: Scalar, b: Scalar) -> Scalar`

Return the mean of two values without flattening expressions.

## cbpf.num

Return a concrete number without changing the original expression.

### `num(value: Scalar) -> int | float`

Return a concrete number without changing the original expression.

## cbpf.shrink

Subtract a signed per-side correction from a chosen dimension.

Args:
    nominal: Original numeric or symbolic dimension.
    corr: Policy or explicit signed per-side correction.
    faces: One or two affected sides; two for an overall diameter or width.

### `shrink(nominal: Scalar, corr: Compensation | Scalar, faces: int) -> Scalar`

Subtract a signed per-side correction from a chosen dimension.

Args:
    nominal: Original numeric or symbolic dimension.
    corr: Policy or explicit signed per-side correction.
    faces: One or two affected sides; two for an overall diameter or width.
