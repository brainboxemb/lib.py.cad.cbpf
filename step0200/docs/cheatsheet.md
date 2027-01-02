# Modeling cheatsheet

Snapshot: **step0200**


## Primitives 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [ArcBy](modeling.md#primitives2d-arc-by) | `ArcBy(*, through, end, name=None)` | Draw a circular arc through relative XY points. |
| [ArcTo](modeling.md#primitives2d-arc-to) | `ArcTo(*, through, end, name=None)` | Draw a circular arc through absolute XY points. |
| [Circle2D](modeling.md#primitives2d-circle) | `Circle2D(*, d=None, r=None)` | Create a circle centered at the local origin. |
| [Close](modeling.md#primitives2d-close) | `Close(*, radius=None, name=None)` | Finish a closed path and add a closing line if needed. |
| [Down](modeling.md#primitives2d-down) | `Down(distance, *, radius=None, name=None)` | Draw a line in the negative local Y direction. |
| [Ellipse2D](modeling.md#primitives2d-ellipse) | `Ellipse2D(length, width)` | Create an ellipse with specified X and Y diameters. |
| [Left](modeling.md#primitives2d-left) | `Left(distance, *, radius=None, name=None)` | Draw a line in the negative local X direction. |
| [LineBy](modeling.md#primitives2d-line-by) | `LineBy(dx, dy, *, radius=None, name=None)` | Draw a straight line using relative XY displacements. |
| [LineTo](modeling.md#primitives2d-line-to) | `LineTo(x, y, *, radius=None, name=None)` | Draw a straight line to an absolute XY point. |
| [Path2D](modeling.md#primitives2d-path) | `Path2D(elements)` | Create a closed profile from connected lines and circular arcs. |
| [Polygon2D](modeling.md#primitives2d-polygon) | `Polygon2D(points)` | Create a closed profile from an ordered list of vertices. |
| [Rectangle2D](modeling.md#primitives2d-rectangle) | `Rectangle2D(length, width)` | Create a rectangle centered at the local origin. |
| [RegularPolygon2D](modeling.md#primitives2d-regular-polygon) | `RegularPolygon2D(*, sides, across_flats=None, across_corners=None)` | Create a regular polygon from a flat-to-flat or corner-to-corner dimension. |
| [Right](modeling.md#primitives2d-right) | `Right(distance, *, radius=None, name=None)` | Draw a line in the positive local X direction. |
| [RoundedRectangle2D](modeling.md#primitives2d-rounded-rectangle) | `RoundedRectangle2D(length, width, *, radius)` | Create a rectangle with four equal corner radii. |
| [SlotArcCenter2D](modeling.md#primitives2d-slot-arc-center) | `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)` | Create a curved slot from its arc center, start and sweep. |
| [SlotArcThreePoint2D](modeling.md#primitives2d-slot-arc-three-point) | `SlotArcThreePoint2D(start, through, end, width)` | Create a curved slot through three centerline points. |
| [SlotCenterPoint2D](modeling.md#primitives2d-slot-center-point) | `SlotCenterPoint2D(center, end, width)` | Create a straight slot from its midpoint and one end center. |
| [SlotCenterToCenter2D](modeling.md#primitives2d-slot-center-to-center) | `SlotCenterToCenter2D(p0, p1, width)` | Create a straight slot between two semicircle centers. |
| [SlotOverall2D](modeling.md#primitives2d-slot-overall) | `SlotOverall2D(p0, p1, width)` | Create a straight slot between its outermost endpoints. |
| [Start](modeling.md#primitives2d-start) | `Start(x, y, *, radius=None, name=None)` | Set the starting point of a closed path. |
| [Text2D](modeling.md#primitives2d-text) | `Text2D(text, *, height=6, font='DejaVu Sans Bold')` | Create editable lettering in a sketch. |
| [Up](modeling.md#primitives2d-up) | `Up(distance, *, radius=None, name=None)` | Draw a line in the positive local Y direction. |

## Shape 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [copy](modeling.md#shape2d-copy) | `contour.copy()` | Create an independent copy of a closed contour. |
| [mirror](modeling.md#shape2d-mirror) | `contour.mirror(axis)` | Reflect a closed contour across a local sketch axis. |

## Shape 2D / Named Geometry

| Operation | Syntax | Description |
| --- | --- | --- |
| [segments](modeling.md#shape2d-named-geometry-segments) | `profile.segments` | Read the original named profile segments. |
| [vertices](modeling.md#shape2d-named-geometry-vertices) | `profile.vertices` | Read the original named profile vertices. |

## Primitives 3D

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](modeling.md#primitives3d-box) | `Box(length, width, height, *, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a selectable origin. |
| [Cone](modeling.md#primitives3d-cone) | `Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a cone or truncated cone with a selectable origin. |
| [CounterboreHole](modeling.md#primitives3d-counterbore-hole) | `CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None, tip_angle_deg=None)` | Create a drilled hole with a larger cylindrical head recess. |
| [CountersinkHole](modeling.md#primitives3d-countersink-hole) | `CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None, tip_angle_deg=None)` | Create a drilled hole with a conical head recess. |
| [Cylinder](modeling.md#primitives3d-cylinder) | `Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a circular cylinder with a selectable axis and origin. |
| [Hole](modeling.md#primitives3d-hole) | `Hole(*, d=None, r=None, depth=None, through_all=None, direction=None, tip_angle_deg=None)` | Create a drilled through-hole or blind hole. |
| [at](modeling.md#primitives3d-hole-at) | `hole.at(x, y, z)` | Position a hole using an absolute surface entry point. |
| [Composition](modeling.md#primitives3d-hole-compose) | `a + b` | Combine placed holes into an ordered group for reuse. |
| [copy](modeling.md#primitives3d-hole-copy) | `placed_hole.copy()` | Copy a placed hole or group of holes. |
| [move](modeling.md#primitives3d-hole-move) | `placed_hole.move(x=0, y=0, z=0)` | Translate hole entry points without changing drilling directions. |
| [on](modeling.md#primitives3d-hole-on) | `hole.on(target, *, x=0, y=0)` | Position a hole on a planar face. |
| [at](modeling.md#primitives3d-hole-placed-at) | `placed_hole.at(x, y, z)` | Move the first hole entry to an absolute position. |
| [rotate](modeling.md#primitives3d-hole-rotate) | `placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)` | Rotate hole entries and drilling directions around the first entry. |
| [OvalTube](modeling.md#primitives3d-oval-tube) | `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create an elliptical tube with constant wall thickness. |
| [RectTube](modeling.md#primitives3d-rect-tube) | `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a rectangular tube with both ends open. |
| [Sphere](modeling.md#primitives3d-sphere) | `Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)` | Create a sphere with a selectable origin. |
| [TaperedBox](modeling.md#primitives3d-tapered-box) | `TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a straight base and inward-sloping upper sides. |
| [ThreadedHole](modeling.md#primitives3d-threaded-hole) | `ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, tip_angle_deg=None, hand='right', thread_depth=None, modeled=False, ease_out=None)` | Create a drilled hole with an internal thread. |
| [Torus](modeling.md#primitives3d-torus) | `Torus(*, major, minor, anchor=Anchor.CENTER, name=None)` | Create a ring-shaped solid with a circular cross-section. |
| [Tube](modeling.md#primitives3d-tube) | `Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create a circular tube with both ends open. |

## Sketch

| Operation | Syntax | Description |
| --- | --- | --- |
| [chain](modeling.md#sketch-chain) | `sketch.chain(*, start)` | Start an open sequence of connected sketch segments. |
| [finish](modeling.md#sketch-chain-finish) | `chain.finish()` | Complete an open sequence of connected segments. |
| [line_to](modeling.md#sketch-chain-line-to) | `chain.line_to(end)` | Append a straight segment to an open chain. |
| [tangent_arc_to](modeling.md#sketch-chain-tangent-arc-to) | `chain.tangent_arc_to(end)` | Append a circular arc tangent to the preceding line. |
| [circular_pattern](modeling.md#sketch-circular-pattern) | `sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)` | Repeat sketch geometry around a center. |
| [exclude](modeling.md#sketch-exclude) | `grid.exclude(indices)` | Select the initial grid regions except those specified. |
| [line](modeling.md#sketch-line) | `sketch.line(*, start, end)` | Define a single open line in a sketch. |
| [linear_pattern](modeling.md#sketch-linear-pattern) | `sketch.linear_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)` | Repeat sketch geometry along a straight row. |
| [mirror](modeling.md#sketch-mirror) | `sketch.mirror(source, axis)` | Create linked reflected copies of sketch geometry. |
| [rectangular_pattern](modeling.md#sketch-rectangular-pattern) | `sketch.rectangular_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, alignment='start', reversed=False, suppress=None)` | Repeat sketch geometry in a rectangular grid. |
| [select](modeling.md#sketch-select) | `grid.select(indices)` | Select specified regions from the initial grid. |
| [Sketch](modeling.md#sketch-sketch) | `Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)` | Define planar geometry on a sketch plane or body reference. |

## Components

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](modeling.md#components-align-component) | `component.align(target, child)` | Align two parallel occurrence datum planes without a joint. |
| [align](modeling.md#components-align-occurrence) | `occurrence.align(target, child)` | Align two parallel occurrence datum planes without a joint. |
| [Assembly](modeling.md#components-assembly) | `Assembly(name, *, occurrence_name=None)` | Define a named assembly of component occurrences. |
| [assembly](modeling.md#components-assembly-decorator) | `assembly(cls=None, *, name=None)` | Turn a class with build() into a named assembly factory. |
| [at](modeling.md#components-at-component) | `component.at(x=0, y=0, z=0, *, rotation=None)` | Set an occurrence's absolute position in its parent. |
| [at](modeling.md#components-at-occurrence) | `occurrence.at(x=0, y=0, z=0, *, rotation=None)` | Set an occurrence's absolute position in its parent. |
| [attach](modeling.md#components-attach-component) | `component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [attach](modeling.md#components-attach-occurrence) | `occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [child](modeling.md#components-child-component) | `component.child(name)` | Select a direct child occurrence of a component. |
| [child](modeling.md#components-child-occurrence) | `occurrence.child(name)` | Select a direct child of an occurrence. |
| [child](modeling.md#components-child-reference) | `child_reference.child(name)` | Select a direct child within an existing child reference. |
| [Component](modeling.md#components-component) | `Component(name, *, occurrence_name=None, material=None, appearance=None)` | Define a named component containing separate bodies. |
| [ComponentProperties](modeling.md#components-component-properties) | `ComponentProperties(*, material=None, appearance=None, compensation=None)` | Collect material, appearance and compensation in a reusable profile. |
| [Composition](modeling.md#components-compose) | `a + b` | Compose sibling component occurrences without joining their geometry. |
| [configure](modeling.md#components-configure) | `component.configure(*, active, columns, rows, drives=None)` | Define configurations for a completed final component. |
| [copy](modeling.md#components-copy) | `component.copy(*, name=None)` | Create a linked occurrence of the same component definition. |
| [copy](modeling.md#components-copy-occurrence) | `occurrence.copy(*, name=None)` | Create another linked occurrence of the same definition. |
| [datum](modeling.md#components-datum-child) | `child.datum(anchor, *, body=None)` | Select a cardinal datum on a specific final body. |
| [datum](modeling.md#components-datum-component) | `component.datum(anchor, *, body=None)` | Select a cardinal datum on a specific final body. |
| [datum](modeling.md#components-datum-occurrence) | `occurrence.datum(anchor, *, body=None)` | Select a cardinal datum on a specific final body. |
| [component](modeling.md#components-decorator) | `component(cls=None, *, name=None)` | Turn a class with build() into a reusable component factory. |
| [DrawingDimension](modeling.md#components-drawing-dimension) | `DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Define an associative drawing dimension. |
| [faces](modeling.md#components-drawing-faces) | `DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the separation between two parallel planar faces. |
| [linear](modeling.md#components-drawing-linear) | `DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the distance between two model points. |
| [DrawingNote](modeling.md#components-drawing-note) | `DrawingNote(content, at, cap_mm=3.5, align='left')` | Place a text note on a drawing sheet. |
| [radial](modeling.md#components-drawing-radial) | `DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the radius or diameter of a circular edge. |
| [DrawingRevision](modeling.md#components-drawing-revision) | `DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)` | Define one revision row for a drawing. |
| [DrawingView](modeling.md#components-drawing-view) | `DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)` | Set drawing view position, scale and display style. |
| [feature](modeling.md#components-feature-component) | `component.feature(name)` | Find a named feature in a component definition. |
| [feature](modeling.md#components-feature-occurrence) | `occurrence.feature(name)` | Find a named feature in the occurrence's shared definition. |
| [feature](modeling.md#components-feature-reference) | `child_reference.feature(name)` | Find a named feature in the referenced child's definition. |
| [linear_pattern](modeling.md#components-linear-pattern-component) | `component.linear_pattern(*, count, spacing, direction=Axis.X)` | Repeat a complete component or named root assembly along a direction. |
| [Material](modeling.md#components-material) | `Material(name, *, density_g_cm3, color=None)` | Define a reusable physical material with density and optional color. |
| [move](modeling.md#components-move-component) | `component.move(x=0, y=0, z=0)` | Translate an occurrence relative to its current position. |
| [move](modeling.md#components-move-occurrence) | `occurrence.move(x=0, y=0, z=0)` | Translate an occurrence relative to its current position. |
| [on](modeling.md#components-on-component) | `component.on(target, *, x=0, y=0, child=None)` | Place an occurrence's bottom datum on another occurrence. |
| [on](modeling.md#components-on-occurrence) | `occurrence.on(target, *, x=0, y=0, child=None)` | Place an occurrence's bottom datum on another occurrence. |
| [rotate](modeling.md#components-rotate-component) | `component.rotate(axis, angle) / component.rotate(*, x=0, y=0, z=0)` | Rotate an occurrence about its own origin. |
| [rotate](modeling.md#components-rotate-occurrence) | `occurrence.rotate(axis, angle) / occurrence.rotate(*, x=0, y=0, z=0)` | Rotate an occurrence about its own origin. |
| [set](modeling.md#components-set) | `component.set(**changes)` | Change existing model parameters after geometry is created. |
| [show_assembled](modeling.md#components-show-assembled) | `assembly.show_assembled()` | Display the physical assembled positions. |
| [show_exploded](modeling.md#components-show-exploded) | `assembly.show_exploded(name)` | Display a previously defined exploded view. |
| [with_appearance](modeling.md#components-with-appearance) | `component.with_appearance(color)` | Assign a default display color independently of physical material. |
| [with_drawing](modeling.md#components-with-drawing) | `component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)` | Define a technical drawing of a completed component or selected occurrence. |
| [with_exploded_view](modeling.md#components-with-exploded-view) | `assembly.with_exploded_view(name, *, scale=None, moves=None)` | Define a named exploded presentation of a completed assembly. |
| [with_material](modeling.md#components-with-material) | `component.with_material(material)` | Assign the default physical material of a component's own bodies. |

## Features

| Operation | Syntax | Description |
| --- | --- | --- |
| [Boss](modeling.md#features-boss) | `Boss(*, d, h, hole_d=None, direction=None)` | Create a cylindrical screw boss on an existing body. |
| [chamfer](modeling.md#features-chamfer) | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with equal or unequal setbacks. |
| [Coil](modeling.md#features-coil) | `Coil(*, d, section_d, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)` | Wind round wire about Z. |
| [contour_flange](modeling.md#features-contour-flange) | `contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)` | Create sheet metal by sweeping an open sketch contour. |
| [draft](modeling.md#features-draft) | `shape.draft(angle_deg, *, faces, neutral_plane, pull=None)` | Tilt selected planar faces around a neutral plane. |
| [extrude](modeling.md#features-extrude) | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude a planar profile to create a solid. |
| [extrude](modeling.md#features-extrude-sketch) | `sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0, start_offset=0, from_object=None, to_next=False)` | Extrude a sketch to create a solid or a cutting tool. |
| [feature](modeling.md#features-feature) | `feature(name, *, suppressed=False)` | Name one modeling operation for later reference. |
| [fillet](modeling.md#features-fillet) | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a constant radius. |
| [flange](modeling.md#features-flange) | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add bent flanges along straight edges of a sheet. |
| [fold](modeling.md#features-fold) | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Bend a sheet along a straight fold line. |
| [hem](modeling.md#features-hem) | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold a straight sheet edge back through 180 degrees. |
| [Lip](modeling.md#features-lip) | `Lip(*, width, height)` | Create a lip along the opening rim of a shell. |
| [Loft](modeling.md#features-loft) | `Loft(sections, *, name=None)` | Create a solid between two closed sketch sections. |
| [path_flange](modeling.md#features-path-flange) | `shape.path_flange(*, edge, path, radius=None)` | Add a sheet flange along a connected straight-segment path. |
| [perforate](modeling.md#features-perforate) | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Specify a manufacturing perforation pattern on a sheet. |
| [pipe](modeling.md#features-pipe) | `sketch.pipe(*, d, wall=None, name=None)` | Form a hollow tube or a solid rod. |
| [at](modeling.md#features-plastic-at) | `plasticfeature.at(x, y, z)` | Place a plastic feature at a point on the receiving surface. |
| [on](modeling.md#features-plastic-on) | `plasticfeature.on(target, *, x=0, y=0)` | Place a screw boss on the inner bottom face of a shell. |
| [Rest](modeling.md#features-rest) | `Rest(*, width, height, length=None, along=None, direction=None)` | Create a round or elongated support pad on an existing body. |
| [revolve](modeling.md#features-revolve) | `sketch.revolve(*, axis, angle=360, sym=False, name=None)` | Revolve one closed sketch profile around a coplanar axis. |
| [coil](modeling.md#features-section_coil) | `sketch.coil(*, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)` | Wind a custom radial section about Z. |
| [circular_pattern](modeling.md#features-shape-circular-pattern) | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature around an axis. |
| [linear_pattern](modeling.md#features-shape-linear-pattern) | `shape.linear_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature along a straight line. |
| [path_pattern](modeling.md#features-shape-path-pattern) | `shape.path_pattern(source=None, *, path, count, spacing, feature=None, suppress=None)` | Repeat a body or applied feature along a closed sketch path. |
| [rectangular_pattern](modeling.md#features-shape-rectangular-pattern) | `shape.rectangular_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, plane=Plane.XY, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature in a rectangular grid. |
| [sheet_metal](modeling.md#features-sheet-metal) | `sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')` | Create a sheet-metal blank from a closed sketch. |
| [shell](modeling.md#features-shell) | `shape.shell(thickness, *, open=Faces.TOP)` | Hollow a solid with a constant inward wall thickness. |
| [SnapFit](modeling.md#features-snap-fit) | `SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)` | Create a cantilever snap fit with a directed hook. |
| [sweep](modeling.md#features-sweep) | `sketch.sweep(*, path, scale=1, name=None)` | Sweep a closed section along a guide. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](modeling.md#transformations-align) | `shape.align(target, child)` | Translate a body until two parallel reference planes coincide. |
| [at](modeling.md#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Position a body at absolute coordinates. |
| [attach](modeling.md#transformations-attach) | `shape.attach(target, child)` | Position and orient a body using two named references. |
| [move](modeling.md#transformations-construction-plane-move) | `construction_plane.move(x=0, y=0, z=0)` | Translate a plane along the owning X, Y and Z axes. |
| [rotate](modeling.md#transformations-construction-plane-rotate) | `construction_plane.rotate(x=0, y=0, z=0)` | Rotate a plane around its own origin. |
| [mirror](modeling.md#transformations-mirror) | `shape.mirror(plane, *, source=None, feature=None)` | Reflect a body or selected applied features across a plane. |
| [move](modeling.md#transformations-move) | `shape.move(x=0, y=0, z=0)` | Translate a body by relative XYZ distances. |
| [move](modeling.md#transformations-move2d) | `entity.move(x=0, y=0)` | Translate a planar profile within its sketch plane. |
| [on](modeling.md#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the bottom of a body on a target reference. |
| [move](modeling.md#transformations-plane-move) | `plane.move(x=0, y=0, z=0)` | Translate a plane along the owning X, Y and Z axes. |
| [rotate](modeling.md#transformations-plane-rotate) | `plane.rotate(x=0, y=0, z=0)` | Rotate a plane around its own origin. |
| [rotate](modeling.md#transformations-rotate) | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body about its local origin. |
| [scale](modeling.md#transformations-scale) | `shape.scale(factor, *, origin=(0, 0, 0))` | Scale material about a fixed or associative point. |
| [split](modeling.md#transformations-split) | `shape.split(plane, *, keep=Keep.BOTH)` | Partition a solid with an owner-local plane. |

## Shape3D

| Operation | Syntax | Description |
| --- | --- | --- |
| [configure](modeling.md#shape3d-configure) | `shape.configure(*, active, columns, rows, drives=None)` | Define editable configurations for a completed body. |
| [copy](modeling.md#shape3d-copy) | `shape.copy(*, name=None)` | Create an independent copy of a body. |
| [face](modeling.md#shape3d-face) | `shape.face(selector)` | Select a planar face of a body. |
| [feature_suppress_when](modeling.md#shape3d-feature-suppress-when) | `shape.feature_suppress_when(source, parameter, *, below)` | Suppress an applied cut when an input is below a threshold. |
| [name](modeling.md#shape3d-name) | `shape.name` | Read the explicitly assigned body name. |
| [rename](modeling.md#shape3d-rename) | `shape.rename(name)` | Assign a new name to a body. |
| [segments](modeling.md#shape3d-segments) | `shape.segments` | Read the names and references of original profile segments. |
| [set](modeling.md#shape3d-set) | `shape.set(**changes)` | Change existing model parameters after geometry is created. |
| [vertices](modeling.md#shape3d-vertices) | `shape.vertices` | Read the names and references of original profile vertices. |
| [with_appearance](modeling.md#shape3d-with-appearance) | `shape.with_appearance(color)` | Set the display color of a completed body. |
| [with_material](modeling.md#shape3d-with-material) | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to a completed body. |

## Booleans

| Operation | Syntax | Description |
| --- | --- | --- |
| [Addition](modeling.md#booleans-add) | `a + b` | Join two solids or apply a placed feature. |
| [Cut](modeling.md#booleans-cut) | `a - b` | Remove the right solid from the left solid. |
| [Cut 2D](modeling.md#booleans-cut2d) | `a - b` | Subtract one planar region from another. |
| [Intersect](modeling.md#booleans-intersect) | `a & b` | Keep only the overlapping material of two solids. |
| [Intersect 2D](modeling.md#booleans-intersect2d) | `a & b` | Keep only the overlapping area of two planar profiles. |
| [cut](modeling.md#booleans-joint_cut) | `cut(*, targets, tool)` | Remove material from several separate solids in one operation. |
| [Union](modeling.md#booleans-union) | `a \| b` | Join two solids into one part. |
| [Union 2D](modeling.md#booleans-union2d) | `a + b / a \| b` | Combine the material areas of two planar profiles. |

## Parameters

| Operation | Syntax | Description |
| --- | --- | --- |
| [Compensation](modeling.md#parameters-compensation) | `Compensation(fixed=0, relative=0, minimum=None, maximum=None)` | Define a reusable dimensional correction per affected side. |
| [grow](modeling.md#parameters-grow) | `grow(nominal, corr, *, faces=2)` | Increase a dimension by a correction per affected side. |
| [half](modeling.md#parameters-half) | `half(value)` | Return half of a dimension or numeric value. |
| [midpoint](modeling.md#parameters-midpoint) | `midpoint(a, b)` | Return the arithmetic mean of two values. |
| [num](modeling.md#parameters-num) | `num(value)` | Read the current numeric value of an expression. |
| [Parameter](modeling.md#parameters-parameter) | `Parameter(name, value, *, unit=None)` | Declare a named model parameter or dependent dimension. |
| [shrink](modeling.md#parameters-shrink) | `shrink(nominal, corr, *, faces=2)` | Decrease a dimension by a correction per affected side. |

## CADMath

| Operation | Syntax | Description |
| --- | --- | --- |
| [cadmath.abs](modeling.md#cadmath-abs) | `cadmath.abs(value)` | Return the absolute value of a scalar. |
| [cadmath.atan](modeling.md#cadmath-atan) | `cadmath.atan(value)` | Return the inverse tangent in degrees. |
| [cadmath.floor](modeling.md#cadmath-floor) | `cadmath.floor(value)` | Round a dimensionless value down to an integer. |
| [cadmath.max](modeling.md#cadmath-max) | `cadmath.max(*values)` | Return the largest of two or more values. |
| [cadmath.min](modeling.md#cadmath-min) | `cadmath.min(*values)` | Return the smallest of two or more values. |
| [cadmath.round](modeling.md#cadmath-round) | `cadmath.round(value)` | Round a dimensionless value to the nearest integer. |
| [cadmath.sqrt](modeling.md#cadmath-sqrt) | `cadmath.sqrt(value)` | Return the square root of a dimensionless value. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](modeling.md#geometry-anchor) | `Anchor.CENTER` |
| [AnchorFrame](modeling.md#geometry-anchorframe) | `AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)` |
| [Axis](modeling.md#geometry-axis) | `Axis.X` |
| [AxisLine](modeling.md#geometry-axisline) | `AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])` |
| [ConstructionPlane](modeling.md#geometry-constructionplane) | `ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])` |
| [Direction](modeling.md#geometry-direction) | `Direction.POSITIVE` |
| [Edges](modeling.md#geometry-edges) | `Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'profile_group', 'profile_between', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference | ProfileReference | ProfileAddress, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], include_repeated: bool, VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)` |
| [Faces](modeling.md#geometry-faces) | `Faces.TOP` |
| [Keep](modeling.md#geometry-keep) | `Keep.POSITIVE` |
| [Plane](modeling.md#geometry-plane) | `Plane.XY` |
| [Reference](modeling.md#geometry-reference) | `Reference(owner: Shape3DIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)` |
| [ScalePivot](modeling.md#geometry-scalepivot) | `ScalePivot(kind: Literal['center', 'vertex'], anchor: Anchor | None)` |
| [ToObject](modeling.md#geometry-toobject) | `ToObject(reference: Plane | ConstructionPlane, offset: Scalar)` |
| [Vector](modeling.md#geometry-vector) | `Vector(x: float, y: float, z: float)` |

## Examples

**ArcBy**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**ArcTo**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

**Circle2D**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Close**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**Down**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

**Ellipse2D**

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

**Left**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**LineBy**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

**LineTo**

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D([
    Start(0, 0),
    LineTo(40, 0),
    ArcTo(through=(50, 10), end=(40, 20)),
    LineBy(-40, 0),
    Down(20),
    Close(),
])
model = profile.extrude(10)
```

**Path2D**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**Polygon2D**

```python
from cbpf import Polygon2D
model = Polygon2D([("bottom", (0, 0)), (60, 0), (60, 20), (0, 20)]).extrude(10)
```

**Rectangle2D**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**RegularPolygon2D**

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

**Right**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**RoundedRectangle2D**

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

**SlotArcCenter2D**

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

**SlotArcThreePoint2D**

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

**SlotCenterPoint2D**

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**SlotCenterToCenter2D**

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**SlotOverall2D**

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

**Start**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**Text2D**

```python
from cbpf import Plane, Sketch, Text2D

with Sketch("Letters", plane=Plane.XY) as text:
    Text2D("HELLO", height=20, font="DejaVu Sans Bold")

model = text.extrude(3)
```

**Up**

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D([
    Start(0, 0),
    Right(60, name="bottom"),
    ArcBy(through=(5, 10), end=(0, 20), name="curve"),
    Left(40, name="shoulder"),
    Up(20, radius=2, name="inner"),
    Left(20, radius=5, name="top"),
    Close(name="left"),
])
model = profile.extrude(10)
```

**copy**

```python
from cbpf import Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().move(x=30)
model = sketch
```

**mirror**

```python
from cbpf import Axis, Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().mirror(Axis.Y)
model = sketch
```

**segments**

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(profile.segments.names)
reference = profile.segments["b"]
model = body
```

**vertices**

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(profile.vertices.names)
reference = profile.vertices["b"]
model = body
```

**Box**

```python
from cbpf import Box

model = Box(60, 40, 10)
```

**Cone**

```python
from cbpf import Cone

model = Cone(d=40, h=30, top_d=20)
```

**CounterboreHole**

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**CountersinkHole**

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Cylinder**

```python
from cbpf import Cylinder

model = Cylinder(d=10, h=20)
```

**Hole**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**at**

```python
from cbpf import Box, Hole

model = Box(60, 40, 10) + Hole(d=6, through_all=True).at(0, 0, 5)
```

**Composition**

```python
from cbpf import Axis, Box, Hole

seat = Hole(d=6, direction=-Axis.Z).at(0, 0, 0) + Hole(d=6, direction=-Axis.Z).at(
    10, 0, 0
)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**copy**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**move**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**on**

```python
from cbpf import Box, Hole
plate = Box(60, 40, 10)
hole = Hole(d=6).on(plate.top, x=10, y=5)
plate = plate + hole
```

**at**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**rotate**

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

**OvalTube**

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

**RectTube**

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

**Sphere**

```python
from cbpf import Sphere

model = Sphere(10)
```

**TaperedBox**

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

**ThreadedHole**

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Torus**

```python
from cbpf import Torus

model = Torus(major=30, minor=5)
```

**Tube**

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

**chain**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**finish**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**line_to**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**tangent_arc_to**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**circular_pattern**

```python
from cbpf import Box, Circle2D, Faces, Sketch

count_count = 4
angle_deg = 360
radius_mm = 30

plate = Box(120, 120, 10)
with Sketch("Circular holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8).move(x=radius_mm)
    sketch.circular_pattern(seed, count=count_count, angle=angle_deg)

model = plate - sketch.extrude(through_all=True)
```

**exclude**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True, profiles=grid.exclude([(0, 0), (8, 6)]))
```

**line**

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

**linear_pattern**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**mirror**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

**rectangular_pattern**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**select**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    grid = sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True, profiles=grid.select([(0, 0), (8, 6)]))
```

**Sketch**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**align**

```python
part.align(base.datum(Anchor.TOP), part.datum(Anchor.BOTTOM))
```

**align**

```python
linked.align(base.datum(Anchor.TOP), linked.datum(Anchor.BOTTOM))
```

**Assembly**

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    board.copy(name="Second").at(x=80)
```

**assembly**

```python
from cbpf import Box, assembly, component

@component
class Plate:
    def build(self):
        return Box(60, 40, 10)

@assembly
class Frame:
    def build(self):
        first = Plate()
        return first + first.copy().at(x=80)

model = Frame()
```

**at**

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**at**

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**attach**

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

**attach**

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

**child**

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

**child**

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

**child**

```python
from cbpf import Box, Component, component


@component(name="Bracket")
class Mount:
    def __init__(self, width=20):
        self.width = width

    def build(self):
        Box(self.width, 10, 6)


with Component("Frame", occurrence_name="First") as frame:
    Box(80, 40, 4)
    left = Mount(name="Left", width=20)
    left.at(x=-25, z=5)
    right = left.copy(name="Right")
    right.at(x=25, z=5)

frame.at(x=100).rotate(z=90)
second = frame.copy(name="Second")
second.at(x=-100, rotation=(0, 0, 0))
assert frame.child("Left").name == "Left"
assert second.child("Right").name == "Right"
```

**Component**

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)
```

**ComponentProperties**

```python
from cbpf import Compensation, ComponentProperties, Material

PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
# PrintedPin = Pin.with_properties(PRINT)
```

**Composition**

```python
from cbpf import Box, assembly, component

@component
class Plate:
    def build(self):
        return Box(60, 40, 10)

@assembly
class Frame:
    def build(self):
        first = Plate()
        return first + first.copy(name="Right").at(x=80)

model = Frame()
```

**configure**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

**copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**datum**

```python
datum = group.child("Base").datum(Anchor.TOP)
```

**datum**

```python
datum = part.datum(Anchor.TOP)
```

**datum**

```python
datum = linked.datum(Anchor.TOP)
```

**component**

```python
from cbpf import Box, component

@component
class Bracket:
    def build(self):
        return Box(60, 40, 10)

Bracket()
```

**DrawingDimension**

```python
from cbpf import DrawingDimension

width = DrawingDimension(
    "front", "faces", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
```

**faces**

```python
from cbpf import DrawingDimension

width = DrawingDimension.faces(
    "front", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
```

**linear**

```python
from cbpf import DrawingDimension

width = DrawingDimension.linear(
    "top", (-40, -25, 4), (40, -25, 4),
    direction="horizontal",
)
```

**DrawingNote**

```python
from cbpf import DrawingNote

note = DrawingNote("All dimensions in mm", (20, 25))
```

**radial**

```python
from cbpf import DrawingDimension

bore = DrawingDimension.radial(
    "top", (3, 4, 4), diameter=True,
    line_through_mm=(115, 165),
)
```

**DrawingRevision**

```python
from cbpf import DrawingRevision

revision = DrawingRevision(revision="A", hidden=True)
```

**DrawingView**

```python
from cbpf import DrawingView

views = {
    "front": DrawingView(at=(65, 110)),
    "iso": DrawingView(at=(220, 150), visual_style="shaded"),
}
```

**feature**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

**feature**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

**feature**

```python
from cbpf import Box, Component, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
with Component("Assembly") as model:
    with Component("Coupler", occurrence_name="Left") as left:
        body = Box(size_mm, 20, 4)
        cutter = Cylinder(d=5, h=20)
        with feature("panel_pin"):
            body = body - cutter
    right = left.copy(name="Right")
    right.at(x=120)
pin = model.child("Right").feature("panel_pin")
assert pin is not None
assert left.feature("panel_pin") is not None
assert right.feature("panel_pin") is not None
model.configure(active="Medium", columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)})
```

**linear_pattern**

```python
from cbpf import Axis, Box, Component

with Component("Part") as part:
    Box(6, 4, 4)

row = part.linear_pattern(count=3, spacing=15, direction=Axis.X)
model = row
```

**Material**

```python
from cbpf import Box, Component, Material

petg = Material("PETG", density_g_cm3=1.27, color="#30343B")
with Component("Bracket", material=petg):
    Box(10, 10, 5)
```

**move**

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**move**

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**on**

```python
part.on(base.datum(Anchor.TOP), x=8, y=4)
```

**on**

```python
linked.on(base.datum(Anchor.TOP), x=8, y=4)
```

**rotate**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**rotate**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**set**

```python
from cbpf import Box, Component

length_mm = 250
with Component("Rail") as model:
    Box(length_mm, 27, 4)
model.set(length_mm=50)
```

**show_assembled**

```python
model = assembly.show_assembled()
```

**show_exploded**

```python
model = assembly.show_exploded("Manual")
```

**with_appearance**

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_appearance("#FF8000")
```

**with_drawing**

```python
from cbpf import Box, Component, DrawingView

with Component("SamplePlate") as model:
    Box(80, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate", scale="1:1",
    views={"front": DrawingView(at=(65, 110))},
)
```

**with_exploded_view**

```python
assembly.with_exploded_view("Automatic", scale=1.5)
```

**with_material**

```python
from cbpf import Box, Component, Material

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_material(Material("PETG", density_g_cm3=1.27))
```

**Boss**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

**chamfer**

```python
from cbpf import Box, Edges
model = Box(80, 50, 15).chamfer(1, edges=Edges.VERTICAL)
```

**Coil**

```python
from cbpf import Coil

model = Coil(d=40, section_d=2, pitch=8, turns=3)
```

**contour_flange**

```python
from cbpf import Plane, Sketch

end_height_mm = 30

with Sketch("Contour", plane=Plane.XZ) as sketch:
    chain = sketch.chain(start=(0, 0))
    chain.line_to((35, 0))
    chain.tangent_arc_to((40, 5))
    chain.line_to((40, end_height_mm))
    contour = chain.finish()

model = contour.contour_flange(
    distance=50, thickness=2.5, bend_radius=2.5, k_factor=0.44
)
```

**draft**

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

**extrude**

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

**extrude**

```python
from cbpf import Circle2D, Sketch

with Sketch(name="Tube") as sketch:
    Circle2D(d=10)
    Circle2D(d=8)

model = sketch.extrude(40)
```

**feature**

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

**fillet**

```python
from cbpf import Box, Edges
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
```

**flange**

```python
from cbpf import Rectangle2D, Sketch

height_mm = 20

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=[(40, 0, 2)], height=height_mm)
```

**fold**

```python
from cbpf import Rectangle2D, Sketch

angle_deg = 90

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Fold line") as sketch:
    line = sketch.line(start=(20, -20), end=(20, 20))
model = sheet.fold(line=line, angle=angle_deg, fixed=(-30, 0, 0))
```

**hem**

```python
from cbpf import Rectangle2D, Sketch

length_mm = 12

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.hem(edges=[(40, 0, 2)], length=length_mm, gap=4)
```

**Lip**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

**Loft**

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

**path_flange**

```python
from cbpf import Plane, Rectangle2D, Sketch

radius_mm = 3

with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)

with Sketch("Path", plane=Plane.XZ) as sketch:
    path = sketch.chain(start=(40, 2)).line_to((40, 14)).finish()
model = sheet.path_flange(edge=(40, 0, 2), path=path, radius=radius_mm)
```

**perforate**

```python
from cbpf import Rectangle2D, Sketch

diameter_mm = 5

with Sketch("Blank") as blank:
    Rectangle2D(60, 40)
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.perforate(diameter=diameter_mm, pitch=10, margin=5, pattern="square")
```

**pipe**

```python
from cbpf import Plane, Sketch

with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = guide.pipe(d=10, wall=2)
```

**at**

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

**on**

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

**Rest**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

**revolve**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial", plane=Plane.XZ) as profile:
    Rectangle2D(10, 4).move(x=5, y=2)
model = profile.revolve(axis=Axis.X, name="Turned")
```

**coil**

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Section", plane=Plane.YZ) as section:
    Rectangle2D(1, 1).move(x=10.5)
model = section.coil(axis=Axis.Z, pitch=8, height=20)
```

**circular_pattern**

```python
from cbpf import Box, Hole

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top, x=25)
plate = plate + hole
model = plate.circular_pattern(hole, count=4, suppress=[2])
```

**linear_pattern**

```python
from cbpf import Box, Hole

plate = Box(100, 80, 10)
hole = Hole(d=8).on(plate.top)
plate = plate + hole
model = plate.linear_pattern(
    hole, count=5, spacing=18, alignment="center", suppress=[0, 4]
)
```

**path_pattern**

```python
from cbpf import Box, Hole, Polygon2D, Sketch

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top)
plate = plate + hole
with Sketch("Guide") as path:
    Polygon2D([(0, 0), (20, 0), (20, 30), (0, 30)])
model = plate.path_pattern(hole, path=path, count=4, spacing=20, suppress=[1])
```

**rectangular_pattern**

```python
from cbpf import Box, Hole

plate = Box(100, 60, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
```

**sheet_metal**

```python
from cbpf import Rectangle2D, Sketch

thickness_mm = 2
with Sketch("Blank") as blank:
    Rectangle2D(80, 40)
model = blank.sheet_metal(thickness=thickness_mm, bend_radius=2)
```

**shell**

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

**SnapFit**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

**sweep**

```python
from cbpf import Plane, Rectangle2D, Sketch

with Sketch("Section") as section:
    Rectangle2D(4, 2)
with Sketch("Guide", plane=Plane.XZ) as guide:
    guide.line(start=(0, 0), end=(0, -20))
model = section.sweep(path=guide, scale=2)
```

**align**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 40, 20).move(x=40, y=5)
model = b.align(a.top, b.top)
```

**at**

```python
from cbpf import Anchor, Box

model = Box(60, 40, 10, anchor=Anchor.BOTTOM).move(z=5).at(z=20)
```

**attach**

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

**move**

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**rotate**

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**mirror**

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

**move**

```python
from cbpf import Box

model = Box(20, 20, 8).move(z=6.5)
```

**move**

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**on**

```python
from cbpf import Anchor, Box, Hole

base = Box(60, 40, 10, anchor=Anchor.BOTTOM)
upper = Box(20, 20, 8).on(base.top)
joined = base + upper
model = joined + Hole(d=4).on(joined.top)
```

**move**

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**rotate**

```python
from cbpf import Plane

plane = Plane.XY.move(z=20).rotate(x=30)
```

**rotate**

```python
from cbpf import Box

model = Box(60, 40, 10).move(x=100).rotate(z=90)
```

**scale**

```python
from cbpf import Box

model = Box(20, 10, 4).scale((2, 0.5, 1))
```

**split**

```python
from cbpf import Anchor, Box, Plane

model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
```

**configure**

```python
from cbpf import Box, Parameter

size_mm = Parameter("size_mm", 80)
model = Box(size_mm, 20, 4)
model.configure(active="Medium", columns=(size_mm,), rows={"Medium": (80,), "Small": (60,)})
```

**copy**

```python
from cbpf import Box

left = Box(60, 40, 10, name="Left")
right = left.copy(name="Right").move(x=100)
```

**face**

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20)
face = plate.face(Faces.TOP)
```

**feature_suppress_when**

```python
from cbpf import Box, Cylinder

size_mm = 80
body = Box(size_mm, 20, 4)
cutter = Cylinder(d=5, h=20)
model = body - cutter

model.feature_suppress_when(cutter, size_mm, below=60)
model.set(size_mm=50)
```

**name**

```python
from cbpf import Box

plate = Box(60, 40, 10, name="BasePlate")
assert plate.name == "BasePlate"
```

**rename**

```python
from cbpf import Box

plate = Box(60, 40, 10)
plate = plate.rename("BasePlate")
```

**segments**

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(body.segments.names)
reference = body.segments["b"]
model = body
```

**set**

```python
from cbpf import Box

length_mm = 250
model = Box(length_mm, 27, 4)
model.set(length_mm=50)
```

**vertices**

```python
from cbpf import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(body.vertices.names)
reference = body.vertices["b"]
model = body
```

**with_appearance**

```python
from cbpf import Box

body = Box(20, 10, 5).with_appearance("#B80D0A")
```

**with_material**

```python
from cbpf import Box

body = Box(20, 10, 5).with_material("PETG prototype", density_g_cm3=1.27)
```

**Addition**

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

**Cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

**Cut 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

**Intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

**Intersect 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

**cut**

```python
from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(2))
```

**Union**

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

**Union 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

**Compensation**

```python
from cbpf import Compensation

PRINT = Compensation(fixed=0.1)
SLIDE = Compensation(relative=0.005, minimum=0.15)
```

**grow**

```python
from cbpf import Compensation, grow

PRINT = Compensation(fixed=0.1)
_size = grow(10, PRINT)
```

**half**

```python
from cbpf import half, Parameter

width_mm = Parameter("width_mm", 60)
_value = half(width_mm)
```

**midpoint**

```python
from cbpf import midpoint, Parameter

width_mm = Parameter("width_mm", 60)
_value = midpoint(width_mm, 40)
```

**num**

```python
from cbpf import num, Parameter

width_mm = Parameter("width_mm", 60)
_value = num(width_mm)
print(_value)
```

**Parameter**

```python
from cbpf import Box, Parameter

width_mm = Parameter("width_mm", 60)
Box(width_mm, 40, 10)
```

**shrink**

```python
from cbpf import Compensation, shrink

PRINT = Compensation(fixed=0.1)
_size = shrink(10, PRINT)
```

**cadmath.abs**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", -4)
_result = cadmath.abs(value)
```

**cadmath.atan**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.atan(value)
```

**cadmath.floor**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.floor(value)
```

**cadmath.max**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.max(value, 8)
```

**cadmath.min**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.min(value, 8)
```

**cadmath.round**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.round(value)
```

**cadmath.sqrt**

```python
from cbpf import Parameter, cadmath

value = Parameter("value", 4)
_result = cadmath.sqrt(value)
```
