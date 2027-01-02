---
title: "Cheatsheet"
type: "docs"
---

## Syntax {#modeling-cheatsheet}

Step: **step0199**

Source revision: `b42ac80d5eb5ce9d2da6161cf7cf61e5ac5d2a1e`

Qualification: **passed**

{{< forge-anchor "forge-api-cheatsheet-marker" "" >}}


## Primitives 2D

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Circle2D](../api/primitives2d/#primitives2d-circle) | Constructor | `Circle2D(*, d=None, r=None)` | Create a circle centered at the local origin. |
| [Ellipse2D](../api/primitives2d/#primitives2d-ellipse) | Constructor | `Ellipse2D(length, width)` | Create an ellipse with specified X and Y diameters. |
| [Path2D](../api/primitives2d/#primitives2d-path) | Constructor | `Path2D(elements)` | Create a closed profile from connected lines and circular arcs. |
| [Polygon2D](../api/primitives2d/#primitives2d-polygon) | Constructor | `Polygon2D(points)` | Create a closed profile from an ordered list of vertices. |
| [Rectangle2D](../api/primitives2d/#primitives2d-rectangle) | Constructor | `Rectangle2D(length, width)` | Create a rectangle centered at the local origin. |
| [RegularPolygon2D](../api/primitives2d/#primitives2d-regular-polygon) | Constructor | `RegularPolygon2D(*, sides, across_flats=None, across_corners=None)` | Create a regular polygon from a flat-to-flat or corner-to-corner dimension. |
| [RoundedRectangle2D](../api/primitives2d/#primitives2d-rounded-rectangle) | Constructor | `RoundedRectangle2D(length, width, *, radius)` | Create a rectangle with four equal corner radii. |
| [SlotArcCenter2D](../api/primitives2d/#primitives2d-slot-arc-center) | Constructor | `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)` | Create a curved slot from its arc center, start and sweep. |
| [SlotArcThreePoint2D](../api/primitives2d/#primitives2d-slot-arc-three-point) | Constructor | `SlotArcThreePoint2D(start, through, end, width)` | Create a curved slot through three centerline points. |
| [SlotCenterPoint2D](../api/primitives2d/#primitives2d-slot-center-point) | Constructor | `SlotCenterPoint2D(center, end, width)` | Create a straight slot from its midpoint and one end center. |
| [SlotCenterToCenter2D](../api/primitives2d/#primitives2d-slot-center-to-center) | Constructor | `SlotCenterToCenter2D(p0, p1, width)` | Create a straight slot between two semicircle centers. |
| [SlotOverall2D](../api/primitives2d/#primitives2d-slot-overall) | Constructor | `SlotOverall2D(p0, p1, width)` | Create a straight slot between its outermost endpoints. |
| [Text2D](../api/primitives2d/#primitives2d-text) | Constructor | `Text2D(text, *, height=6, font='DejaVu Sans Bold')` | Create editable lettering in a sketch. |

## Path elements

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [ArcBy](../api/path-elements/#primitives2d-arc-by) | Path element | `ArcBy(*, through, end, name=None)` | Draw a circular arc through relative XY points. |
| [ArcTo](../api/path-elements/#primitives2d-arc-to) | Path element | `ArcTo(*, through, end, name=None)` | Draw a circular arc through absolute XY points. |
| [Close](../api/path-elements/#primitives2d-close) | Path element | `Close(*, radius=None, name=None)` | Finish a closed path and add a closing line if needed. |
| [Down](../api/path-elements/#primitives2d-down) | Path element | `Down(distance, *, radius=None, name=None)` | Draw a line in the negative local Y direction. |
| [Left](../api/path-elements/#primitives2d-left) | Path element | `Left(distance, *, radius=None, name=None)` | Draw a line in the negative local X direction. |
| [LineBy](../api/path-elements/#primitives2d-line-by) | Path element | `LineBy(dx, dy, *, radius=None, name=None)` | Draw a straight line using relative XY displacements. |
| [LineTo](../api/path-elements/#primitives2d-line-to) | Path element | `LineTo(x, y, *, radius=None, name=None)` | Draw a straight line to an absolute XY point. |
| [Right](../api/path-elements/#primitives2d-right) | Path element | `Right(distance, *, radius=None, name=None)` | Draw a line in the positive local X direction. |
| [Start](../api/path-elements/#primitives2d-start) | Path element | `Start(x, y, *, radius=None, name=None)` | Set the starting point of a closed path. |
| [Up](../api/path-elements/#primitives2d-up) | Path element | `Up(distance, *, radius=None, name=None)` | Draw a line in the positive local Y direction. |

## Shape2D

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Path2D.copy](../api/shape2d/#shape2d-copy) | Method | `contour.copy()` | Create an independent copy of a closed contour. |
| [Path2D.mirror](../api/shape2d/#shape2d-mirror) | Method | `contour.mirror(axis)` | Reflect a closed contour across a local sketch axis. |

## Shape2D / Named Geometry

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Path2D.segments](../api/shape2d/named-geometry/#shape2d-named-geometry-segments) | Property | `profile.segments` | Read the original named profile segments. |
| [Path2D.vertices](../api/shape2d/named-geometry/#shape2d-named-geometry-vertices) | Property | `profile.vertices` | Read the original named profile vertices. |

## Primitives 3D — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Box](../api/primitives3d/#primitives3d-box) | Constructor | `Box(length, width, height, *, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a selectable origin. |
| [Cone](../api/primitives3d/#primitives3d-cone) | Constructor | `Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a cone or truncated cone with a selectable origin. |
| [CounterboreHole](../api/primitives3d/#primitives3d-counterbore-hole) | Constructor | `CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None, tip_angle_deg=None)` | Create a drilled hole with a larger cylindrical head recess. |
| [CountersinkHole](../api/primitives3d/#primitives3d-countersink-hole) | Constructor | `CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None, tip_angle_deg=None)` | Create a drilled hole with a conical head recess. |
| [Cylinder](../api/primitives3d/#primitives3d-cylinder) | Constructor | `Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a circular cylinder with a selectable axis and origin. |
| [Hole](../api/primitives3d/#primitives3d-hole) | Constructor | `Hole(*, d=None, r=None, depth=None, through_all=None, direction=None, tip_angle_deg=None)` | Create a drilled through-hole or blind hole. |
| [OvalTube](../api/primitives3d/#primitives3d-oval-tube) | Function | `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create an elliptical tube with constant wall thickness. |
| [RectTube](../api/primitives3d/#primitives3d-rect-tube) | Function | `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a rectangular tube with both ends open. |
| [Sphere](../api/primitives3d/#primitives3d-sphere) | Constructor | `Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)` | Create a sphere with a selectable origin. |
| [TaperedBox](../api/primitives3d/#primitives3d-tapered-box) | Function | `TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a straight base and inward-sloping upper sides. |
| [ThreadedHole](../api/primitives3d/#primitives3d-threaded-hole) | Constructor | `ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, tip_angle_deg=None, hand='right', thread_depth=None, modeled=False, ease_out=None)` | Create a drilled hole with an internal thread. |
| [Torus](../api/primitives3d/#primitives3d-torus) | Constructor | `Torus(*, major, minor, anchor=Anchor.CENTER, name=None)` | Create a ring-shaped solid with a circular cross-section. |
| [Tube](../api/primitives3d/#primitives3d-tube) | Function | `Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create a circular tube with both ends open. |

## Primitives 3D — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Hole.at](../api/primitives3d/#primitives3d-hole-at) | Method | `hole.at(x, y, z)` | Position a hole using an absolute surface entry point. |
| [Composition](../api/primitives3d/#primitives3d-hole-compose) | Operator | `a + b` | Combine placed holes into an ordered group for reuse. |
| [PlacedHole.copy](../api/primitives3d/#primitives3d-hole-copy) | Method | `placed_hole.copy()` | Copy a placed hole or group of holes. |
| [PlacedHole.move](../api/primitives3d/#primitives3d-hole-move) | Method | `placed_hole.move(x=0, y=0, z=0)` | Translate hole entry points without changing drilling directions. |
| [Hole.on](../api/primitives3d/#primitives3d-hole-on) | Method | `hole.on(target, *, x=0, y=0)` | Position a hole on a planar face. |
| [PlacedHole.at](../api/primitives3d/#primitives3d-hole-placed-at) | Method | `placed_hole.at(x, y, z)` | Move the first hole entry to an absolute position. |
| [PlacedHole.rotate](../api/primitives3d/#primitives3d-hole-rotate) | Method | `placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)` | Rotate hole entries and drilling directions around the first entry. |

## Sketch — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Sketch](../api/sketch/#sketch-sketch) | Constructor | `Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)` | Define planar geometry on a sketch plane or body reference. |

## Sketch — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Sketch.chain](../api/sketch/#sketch-chain) | Method | `sketch.chain(*, start)` | Start an open sequence of connected sketch segments. |
| [PathBuilder.finish](../api/sketch/#sketch-chain-finish) | Method | `chain.finish()` | Complete an open sequence of connected segments. |
| [PathBuilder.line_to](../api/sketch/#sketch-chain-line-to) | Method | `chain.line_to(end)` | Append a straight segment to an open chain. |
| [PathBuilder.tangent_arc_to](../api/sketch/#sketch-chain-tangent-arc-to) | Method | `chain.tangent_arc_to(end)` | Append a circular arc tangent to the preceding line. |
| [Sketch.circular_pattern](../api/sketch/#sketch-circular-pattern) | Method | `sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)` | Repeat sketch geometry around a center. |
| [OperationReference.exclude](../api/sketch/#sketch-exclude) | Method | `grid.exclude(indices)` | Select the initial grid regions except those specified. |
| [Sketch.line](../api/sketch/#sketch-line) | Method | `sketch.line(*, start, end)` | Define a single open line in a sketch. |
| [Sketch.linear_pattern](../api/sketch/#sketch-linear-pattern) | Method | `sketch.linear_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)` | Repeat sketch geometry along a straight row. |
| [Sketch.mirror](../api/sketch/#sketch-mirror) | Method | `sketch.mirror(source, axis)` | Create linked reflected copies of sketch geometry. |
| [Sketch.rectangular_pattern](../api/sketch/#sketch-rectangular-pattern) | Method | `sketch.rectangular_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, alignment='start', reversed=False, suppress=None)` | Repeat sketch geometry in a rectangular grid. |
| [OperationReference.select](../api/sketch/#sketch-select) | Method | `grid.select(indices)` | Select specified regions from the initial grid. |

## Component — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Assembly](../api/components/#components-assembly) | Constructor | `Assembly(name, *, occurrence_name=None)` | Define a named assembly of component occurrences. |
| [assembly](../api/components/#components-assembly-decorator) | Decorator | `assembly(cls=None, *, name=None)` | Turn a class with build() into a named assembly factory. |
| [Component](../api/components/#components-component) | Constructor | `Component(name, *, occurrence_name=None, material=None, appearance=None)` | Define a named component containing separate bodies. |
| [ComponentProperties](../api/components/#components-component-properties) | Constructor | `ComponentProperties(*, material=None, appearance=None, compensation=None)` | Collect material, appearance and compensation in a reusable profile. |
| [component](../api/components/#components-decorator) | Decorator | `component(cls=None, *, name=None)` | Turn a class with build() into a reusable component factory. |

## Component — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Component.align](../api/components/#components-align-component) | Method | `component.align(target, child)` | Align two parallel occurrence datum planes without a joint. |
| [Occurrence.align](../api/components/#components-align-occurrence) | Method | `occurrence.align(target, child)` | Align two parallel occurrence datum planes without a joint. |
| [Component.at](../api/components/#components-at-component) | Method | `component.at(x=0, y=0, z=0, *, rotation=None)` | Set an occurrence's absolute position in its parent. |
| [Occurrence.at](../api/components/#components-at-occurrence) | Method | `occurrence.at(x=0, y=0, z=0, *, rotation=None)` | Set an occurrence's absolute position in its parent. |
| [Component.attach](../api/components/#components-attach-component) | Method | `component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [Occurrence.attach](../api/components/#components-attach-occurrence) | Method | `occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [Component.child](../api/components/#components-child-component) | Method | `component.child(name)` | Select a direct child occurrence of a component. |
| [Occurrence.child](../api/components/#components-child-occurrence) | Method | `occurrence.child(name)` | Select a direct child of an occurrence. |
| [ChildReference.child](../api/components/#components-child-reference) | Method | `child_reference.child(name)` | Select a direct child within an existing child reference. |
| [Composition](../api/components/#components-compose) | Operator | `a + b` | Compose sibling component occurrences without joining their geometry. |
| [Component.configure](../api/components/#components-configure) | Method | `component.configure(*, active, columns, rows, drives=None)` | Define configurations for a completed final component. |
| [Component.copy](../api/components/#components-copy) | Method | `component.copy(*, name=None)` | Create a linked occurrence of the same component definition. |
| [Occurrence.copy](../api/components/#components-copy-occurrence) | Method | `occurrence.copy(*, name=None)` | Create another linked occurrence of the same definition. |
| [ChildReference.datum](../api/components/#components-datum-child) | Method | `child.datum(anchor, *, body=None)` | Select a cardinal datum on a specific final body. |
| [Component.datum](../api/components/#components-datum-component) | Method | `component.datum(anchor, *, body=None)` | Select a cardinal datum on a specific final body. |
| [Occurrence.datum](../api/components/#components-datum-occurrence) | Method | `occurrence.datum(anchor, *, body=None)` | Select a cardinal datum on a specific final body. |
| [Component.feature](../api/components/#components-feature-component) | Method | `component.feature(name)` | Find a named feature in a component definition. |
| [Occurrence.feature](../api/components/#components-feature-occurrence) | Method | `occurrence.feature(name)` | Find a named feature in the occurrence's shared definition. |
| [ChildReference.feature](../api/components/#components-feature-reference) | Method | `child_reference.feature(name)` | Find a named feature in the referenced child's definition. |
| [Component.linear_pattern](../api/components/#components-linear-pattern-component) | Method | `component.linear_pattern(*, count, spacing, direction=Axis.X)` | Repeat a complete component or named root assembly along a direction. |
| [Component.move](../api/components/#components-move-component) | Method | `component.move(x=0, y=0, z=0)` | Translate an occurrence relative to its current position. |
| [Occurrence.move](../api/components/#components-move-occurrence) | Method | `occurrence.move(x=0, y=0, z=0)` | Translate an occurrence relative to its current position. |
| [Component.on](../api/components/#components-on-component) | Method | `component.on(target, *, x=0, y=0, child=None)` | Place an occurrence's bottom datum on another occurrence. |
| [Occurrence.on](../api/components/#components-on-occurrence) | Method | `occurrence.on(target, *, x=0, y=0, child=None)` | Place an occurrence's bottom datum on another occurrence. |
| [Component.rotate](../api/components/#components-rotate-component) | Method | `component.rotate(axis, angle) / component.rotate(*, x=0, y=0, z=0)` | Rotate an occurrence about its own origin. |
| [Occurrence.rotate](../api/components/#components-rotate-occurrence) | Method | `occurrence.rotate(axis, angle) / occurrence.rotate(*, x=0, y=0, z=0)` | Rotate an occurrence about its own origin. |
| [Component.set](../api/components/#components-set) | Method | `component.set(**changes)` | Change existing model parameters after geometry is created. |
| [Assembly.show_assembled](../api/components/#components-show-assembled) | Method | `assembly.show_assembled()` | Display the physical assembled positions. |
| [Assembly.show_exploded](../api/components/#components-show-exploded) | Method | `assembly.show_exploded(name)` | Display a previously defined exploded view. |
| [Component.with_appearance](../api/components/#components-with-appearance) | Method | `component.with_appearance(color)` | Assign a default display color independently of physical material. |
| [Assembly.with_exploded_view](../api/components/#components-with-exploded-view) | Method | `assembly.with_exploded_view(name, *, scale=None, moves=None)` | Define a named exploded presentation of a completed assembly. |

## Drawing — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [DrawingDimension](../api/drawings/#components-drawing-dimension) | Constructor | `DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Define an associative drawing dimension. |
| [DrawingNote](../api/drawings/#components-drawing-note) | Constructor | `DrawingNote(content, at, cap_mm=3.5, align='left')` | Place a text note on a drawing sheet. |
| [DrawingRevision](../api/drawings/#components-drawing-revision) | Constructor | `DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)` | Define one revision row for a drawing. |
| [DrawingView](../api/drawings/#components-drawing-view) | Constructor | `DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)` | Set drawing view position, scale and display style. |

## Drawing — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [DrawingDimension.faces](../api/drawings/#components-drawing-faces) | Method | `DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the separation between two parallel planar faces. |
| [DrawingDimension.linear](../api/drawings/#components-drawing-linear) | Method | `DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the distance between two model points. |
| [DrawingDimension.radial](../api/drawings/#components-drawing-radial) | Method | `DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the radius or diameter of a circular edge. |
| [Component.with_drawing](../api/drawings/#components-with-drawing) | Method | `component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)` | Define a technical drawing of a completed component or selected occurrence. |

## Material — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Material](../api/materials/#components-material) | Function | `Material(name, *, density_g_cm3, color=None)` | Define a reusable physical material with density and optional color. |

## Material — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Component.with_material](../api/materials/#components-with-material) | Method | `component.with_material(material)` | Assign the default physical material of a component's own bodies. |
| [Shape3D.with_material](../api/materials/#shape3d-with-material) | Method | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to a completed body. |

## Features — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Coil](../api/features/#features-coil) | Function | `Coil(*, d, section_d, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)` | Wind round wire about Z. |
| [feature](../api/features/#features-feature) | Function | `feature(name, *, suppressed=False)` | Name one modeling operation for later reference. |
| [Loft](../api/features/#features-loft) | Function | `Loft(sections, *, name=None)` | Create a solid between two closed sketch sections. |

## Features — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Shape3D.chamfer](../api/features/#features-chamfer) | Method | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with equal or unequal setbacks. |
| [Shape3D.draft](../api/features/#features-draft) | Method | `shape.draft(angle_deg, *, faces, neutral_plane, pull=None)` | Tilt selected planar faces around a neutral plane. |
| [Shape2D.extrude](../api/features/#features-extrude) | Method | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude a planar profile to create a solid. |
| [Sketch.extrude](../api/features/#features-extrude-sketch) | Method | `sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0, start_offset=0, from_object=None, to_next=False)` | Extrude a sketch to create a solid or a cutting tool. |
| [Shape3D.fillet](../api/features/#features-fillet) | Method | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a constant radius. |
| [Sketch.pipe](../api/features/#features-pipe) | Method | `sketch.pipe(*, d, wall=None, name=None)` | Form a hollow tube or a solid rod. |
| [Sketch.revolve](../api/features/#features-revolve) | Method | `sketch.revolve(*, axis, angle=360, sym=False, name=None)` | Revolve one closed sketch profile around a coplanar axis. |
| [Sketch.coil](../api/features/#features-section_coil) | Method | `sketch.coil(*, axis=Axis.Z, pitch=None, height=None, turns=None, name=None)` | Wind a custom radial section about Z. |
| [Shape3D.circular_pattern](../api/features/#features-shape-circular-pattern) | Method | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature around an axis. |
| [Shape3D.linear_pattern](../api/features/#features-shape-linear-pattern) | Method | `shape.linear_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature along a straight line. |
| [Shape3D.path_pattern](../api/features/#features-shape-path-pattern) | Method | `shape.path_pattern(source=None, *, path, count, spacing, feature=None, suppress=None)` | Repeat a body or applied feature along a closed sketch path. |
| [Shape3D.rectangular_pattern](../api/features/#features-shape-rectangular-pattern) | Method | `shape.rectangular_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, plane=Plane.XY, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature in a rectangular grid. |
| [Shape3D.shell](../api/features/#features-shell) | Method | `shape.shell(thickness, *, open=Faces.TOP)` | Hollow a solid with a constant inward wall thickness. |
| [Sketch.sweep](../api/features/#features-sweep) | Method | `sketch.sweep(*, path, scale=1, name=None)` | Sweep a closed section along a guide. |

## Sheet Metal

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Path2D.contour_flange](../api/sheet-metal/#features-contour-flange) | Method | `contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)` | Create sheet metal by sweeping an open sketch contour. |
| [Shape3D.flange](../api/sheet-metal/#features-flange) | Method | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add bent flanges along straight edges of a sheet. |
| [Shape3D.fold](../api/sheet-metal/#features-fold) | Method | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Bend a sheet along a straight fold line. |
| [Shape3D.hem](../api/sheet-metal/#features-hem) | Method | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold a straight sheet edge back through 180 degrees. |
| [Shape3D.path_flange](../api/sheet-metal/#features-path-flange) | Method | `shape.path_flange(*, edge, path, radius=None)` | Add a sheet flange along a connected straight-segment path. |
| [Shape3D.perforate](../api/sheet-metal/#features-perforate) | Method | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Specify a manufacturing perforation pattern on a sheet. |
| [Sketch.sheet_metal](../api/sheet-metal/#features-sheet-metal) | Method | `sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')` | Create a sheet-metal blank from a closed sketch. |

## Plastic — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Boss](../api/plastic/#features-boss) | Function | `Boss(*, d, h, hole_d=None, direction=None)` | Create a cylindrical screw boss on an existing body. |
| [Lip](../api/plastic/#features-lip) | Function | `Lip(*, width, height)` | Create a lip along the opening rim of a shell. |
| [Rest](../api/plastic/#features-rest) | Function | `Rest(*, width, height, length=None, along=None, direction=None)` | Create a round or elongated support pad on an existing body. |
| [SnapFit](../api/plastic/#features-snap-fit) | Function | `SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)` | Create a cantilever snap fit with a directed hook. |

## Plastic — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [PlasticFeature.at](../api/plastic/#features-plastic-at) | Method | `plasticfeature.at(x, y, z)` | Place a plastic feature at a point on the receiving surface. |
| [PlasticFeature.on](../api/plastic/#features-plastic-on) | Method | `plasticfeature.on(target, *, x=0, y=0)` | Place a screw boss on the inner bottom face of a shell. |

## Transformations

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Shape3D.align](../api/transformations/#transformations-align) | Method | `shape.align(target, child)` | Translate a body until two parallel reference planes coincide. |
| [Shape3D.at](../api/transformations/#transformations-at) | Method | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Position a body at absolute coordinates. |
| [Shape3D.attach](../api/transformations/#transformations-attach) | Method | `shape.attach(target, child)` | Position and orient a body using two named references. |
| [ConstructionPlane.move](../api/transformations/#transformations-construction-plane-move) | Method | `construction_plane.move(x=0, y=0, z=0)` | Translate a plane along the owning X, Y and Z axes. |
| [ConstructionPlane.rotate](../api/transformations/#transformations-construction-plane-rotate) | Method | `construction_plane.rotate(x=0, y=0, z=0)` | Rotate a plane around its own origin. |
| [Shape3D.mirror](../api/transformations/#transformations-mirror) | Method | `shape.mirror(plane, *, source=None, feature=None)` | Reflect a body or selected applied features across a plane. |
| [Shape3D.move](../api/transformations/#transformations-move) | Method | `shape.move(x=0, y=0, z=0)` | Translate a body by relative XYZ distances. |
| [Shape2D.move](../api/transformations/#transformations-move2d) | Method | `entity.move(x=0, y=0)` | Translate a planar profile within its sketch plane. |
| [Shape3D.on](../api/transformations/#transformations-on) | Method | `shape.on(target, *, x=0, y=0)` | Place the bottom of a body on a target reference. |
| [Plane.move](../api/transformations/#transformations-plane-move) | Method | `plane.move(x=0, y=0, z=0)` | Translate a plane along the owning X, Y and Z axes. |
| [Plane.rotate](../api/transformations/#transformations-plane-rotate) | Method | `plane.rotate(x=0, y=0, z=0)` | Rotate a plane around its own origin. |
| [Shape3D.rotate](../api/transformations/#transformations-rotate) | Method | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body about its local origin. |
| [Shape3D.scale](../api/transformations/#transformations-scale) | Method | `shape.scale(factor, *, origin=(0, 0, 0))` | Scale material about a fixed or associative point. |
| [Shape3D.split](../api/transformations/#transformations-split) | Method | `shape.split(plane, *, keep=Keep.BOTH)` | Partition a solid with an owner-local plane. |

## Shape3D

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Shape3D.configure](../api/shape3d/#shape3d-configure) | Method | `shape.configure(*, active, columns, rows, drives=None)` | Define editable configurations for a completed body. |
| [Shape3D.copy](../api/shape3d/#shape3d-copy) | Method | `shape.copy(*, name=None)` | Create an independent copy of a body. |
| [Shape3D.face](../api/shape3d/#shape3d-face) | Method | `shape.face(selector)` | Select a planar face of a body. |
| [Shape3D.feature_suppress_when](../api/shape3d/#shape3d-feature-suppress-when) | Method | `shape.feature_suppress_when(source, parameter, *, below)` | Suppress an applied cut when an input is below a threshold. |
| [Shape3D.name](../api/shape3d/#shape3d-name) | Property | `shape.name` | Read the explicitly assigned body name. |
| [Shape3D.rename](../api/shape3d/#shape3d-rename) | Method | `shape.rename(name)` | Assign a new name to a body. |
| [Shape3D.segments](../api/shape3d/#shape3d-segments) | Property | `shape.segments` | Read the names and references of original profile segments. |
| [Shape3D.set](../api/shape3d/#shape3d-set) | Method | `shape.set(**changes)` | Change existing model parameters after geometry is created. |
| [Shape3D.vertices](../api/shape3d/#shape3d-vertices) | Property | `shape.vertices` | Read the names and references of original profile vertices. |
| [Shape3D.with_appearance](../api/shape3d/#shape3d-with-appearance) | Method | `shape.with_appearance(color)` | Set the display color of a completed body. |

## Booleans — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [cut](../api/booleans/#booleans-joint_cut) | Function | `cut(*, targets, tool)` | Remove material from several separate solids in one operation. |

## Booleans — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Addition](../api/booleans/#booleans-add) | Operator | `a + b` | Join two solids or apply a placed feature. |
| [Cut](../api/booleans/#booleans-cut) | Operator | `a - b` | Remove the right solid from the left solid. |
| [Cut 2D](../api/booleans/#booleans-cut2d) | Operator | `a - b` | Subtract one planar region from another. |
| [Intersect](../api/booleans/#booleans-intersect) | Operator | `a & b` | Keep only the overlapping material of two solids. |
| [Intersect 2D](../api/booleans/#booleans-intersect2d) | Operator | `a & b` | Keep only the overlapping area of two planar profiles. |
| [Union](../api/booleans/#booleans-union) | Operator | `a \| b` | Join two solids into one part. |
| [Union 2D](../api/booleans/#booleans-union2d) | Operator | `a + b / a \| b` | Combine the material areas of two planar profiles. |

## Parameters

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Compensation](../api/parameters/#parameters-compensation) | Constructor | `Compensation(fixed=0, relative=0, minimum=None, maximum=None)` | Define a reusable dimensional correction per affected side. |
| [grow](../api/parameters/#parameters-grow) | Function | `grow(nominal, corr, *, faces=2)` | Increase a dimension by a correction per affected side. |
| [half](../api/parameters/#parameters-half) | Function | `half(value)` | Return half of a dimension or numeric value. |
| [midpoint](../api/parameters/#parameters-midpoint) | Function | `midpoint(a, b)` | Return the arithmetic mean of two values. |
| [num](../api/parameters/#parameters-num) | Function | `num(value)` | Read the current numeric value of an expression. |
| [Parameter](../api/parameters/#parameters-parameter) | Constructor | `Parameter(name, value, *, unit=None)` | Declare a named model parameter or dependent dimension. |
| [shrink](../api/parameters/#parameters-shrink) | Function | `shrink(nominal, corr, *, faces=2)` | Decrease a dimension by a correction per affected side. |

## CADMath

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [cadmath.abs](../api/cadmath/#cadmath-abs) | Function | `cadmath.abs(value)` | Return the absolute value of a scalar. |
| [cadmath.atan](../api/cadmath/#cadmath-atan) | Function | `cadmath.atan(value)` | Return the inverse tangent in degrees. |
| [cadmath.floor](../api/cadmath/#cadmath-floor) | Function | `cadmath.floor(value)` | Round a dimensionless value down to an integer. |
| [cadmath.max](../api/cadmath/#cadmath-max) | Function | `cadmath.max(*values)` | Return the largest of two or more values. |
| [cadmath.min](../api/cadmath/#cadmath-min) | Function | `cadmath.min(*values)` | Return the smallest of two or more values. |
| [cadmath.round](../api/cadmath/#cadmath-round) | Function | `cadmath.round(value)` | Round a dimensionless value to the nearest integer. |
| [cadmath.sqrt](../api/cadmath/#cadmath-sqrt) | Function | `cadmath.sqrt(value)` | Return the square root of a dimensionless value. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](../api/geometry/anchor/#geometry-anchor) | `Anchor.CENTER` |
| [AnchorFrame](../api/geometry/anchorframe/#geometry-anchorframe) | `AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)` |
| [Axis](../api/geometry/axis/#geometry-axis) | `Axis.X` |
| [AxisLine](../api/geometry/axisline/#geometry-axisline) | `AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])` |
| [ConstructionPlane](../api/geometry/constructionplane/#geometry-constructionplane) | `ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])` |
| [Direction](../api/geometry/direction/#geometry-direction) | `Direction.POSITIVE` |
| [Edges](../api/geometry/edges/#geometry-edges) | `Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'profile_group', 'profile_between', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference | ProfileReference | ProfileAddress, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], include_repeated: bool, VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)` |
| [Faces](../api/geometry/faces/#geometry-faces) | `Faces.TOP` |
| [Keep](../api/geometry/keep/#geometry-keep) | `Keep.POSITIVE` |
| [Plane](../api/geometry/plane/#geometry-plane) | `Plane.XY` |
| [Reference](../api/geometry/reference/#geometry-reference) | `Reference(owner: Shape3DIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)` |
| [ScalePivot](../api/geometry/scalepivot/#geometry-scalepivot) | `ScalePivot(kind: Literal['center', 'vertex'], anchor: Anchor | None)` |
| [ToObject](../api/geometry/toobject/#geometry-toobject) | `ToObject(reference: Plane | ConstructionPlane, offset: Scalar)` |
| [Vector](../api/geometry/vector/#geometry-vector) | `Vector(x: float, y: float, z: float)` |

## Examples

Open an operation in the API Reference for its complete examples.
