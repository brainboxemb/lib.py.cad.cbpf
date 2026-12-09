---
title: "Cheatsheet"
---

## Syntax {#modeling-cheatsheet}

Snapshot: **step0130**

Qualified source: `42867ccc9423ea34e79ca8b856c7d289fe04bb5a`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-cheatsheet-marker" "" >}}


## Primitives 2D

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [ArcBy](../api/primitives2d/#primitives2d-arc-by) | Constructor | `ArcBy(*, through, end, name=None)` | Define an exact three-point arc with through and end points relative to the arc start. |
| [ArcTo](../api/primitives2d/#primitives2d-arc-to) | Constructor | `ArcTo(*, through, end, name=None)` | Define an exact three-point arc with through and end points absolute in sketch coordinates. |
| [Circle2D](../api/primitives2d/#primitives2d-circle) | Constructor | `Circle2D(*, d=None, r=None)` | Create a centered circle independently or in the active sketch. |
| [Close](../api/primitives2d/#primitives2d-close) | Constructor | `Close(*, radius=None, name=None)` | Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius. |
| [Down](../api/primitives2d/#primitives2d-down) | Constructor | `Down(distance, *, radius=None, name=None)` | Draw a positive-length line down along a local sketch axis. |
| [Ellipse2D](../api/primitives2d/#primitives2d-ellipse) | Constructor | `Ellipse2D(length, width)` | Create a centered exact ellipse with independent local X and Y diameters. |
| [Left](../api/primitives2d/#primitives2d-left) | Constructor | `Left(distance, *, radius=None, name=None)` | Draw a positive-length line left along a local sketch axis. |
| [LineBy](../api/primitives2d/#primitives2d-line-by) | Constructor | `LineBy(dx, dy, *, radius=None, name=None)` | Draw a straight line by relative displacement. |
| [LineTo](../api/primitives2d/#primitives2d-line-to) | Constructor | `LineTo(x, y, *, radius=None, name=None)` | Draw a straight line to an absolute sketch-local endpoint. |
| [Path2D](../api/primitives2d/#primitives2d-path) | Constructor | `Path2D(elements)` | Create a closed contour from an ordered list of connected Start, line/arc and Close elements. |
| [Polygon2D](../api/primitives2d/#primitives2d-polygon) | Constructor | `Polygon2D(points)` | Create a closed ordered straight-sided profile. |
| [Rectangle2D](../api/primitives2d/#primitives2d-rectangle) | Constructor | `Rectangle2D(length, width)` | Create a centered rectangle independently or in the active sketch. |
| [RegularPolygon2D](../api/primitives2d/#primitives2d-regular-polygon) | Constructor | `RegularPolygon2D(*, sides, across_flats=None, across_corners=None)` | Create a centered regular polygon from exactly one opposing flats or corners dimension. |
| [Right](../api/primitives2d/#primitives2d-right) | Constructor | `Right(distance, *, radius=None, name=None)` | Draw a positive-length line right along a local sketch axis. |
| [RoundedRectangle2D](../api/primitives2d/#primitives2d-rounded-rectangle) | Constructor | `RoundedRectangle2D(length, width, *, radius)` | Create a centered rectangle with four equal exact circular corner radii. |
| [SlotArcCenter2D](../api/primitives2d/#primitives2d-slot-arc-center) | Constructor | `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)` | Create a native curved slot profile. |
| [SlotArcThreePoint2D](../api/primitives2d/#primitives2d-slot-arc-three-point) | Constructor | `SlotArcThreePoint2D(start, through, end, width)` | Create a native curved slot profile. |
| [SlotCenterPoint2D](../api/primitives2d/#primitives2d-slot-center-point) | Constructor | `SlotCenterPoint2D(center, end, width)` | Create a native straight slot profile. |
| [SlotCenterToCenter2D](../api/primitives2d/#primitives2d-slot-center-to-center) | Constructor | `SlotCenterToCenter2D(p0, p1, width)` | Create a native straight slot profile. |
| [SlotOverall2D](../api/primitives2d/#primitives2d-slot-overall) | Constructor | `SlotOverall2D(p0, p1, width)` | Create a native straight slot profile. |
| [Start](../api/primitives2d/#primitives2d-start) | Constructor | `Start(x, y, *, radius=None, name=None)` | Set the initial point; its radius rounds the final-to-first transition. |
| [Text2D](../api/primitives2d/#primitives2d-text) | Constructor | `Text2D(text, *, height=6, font='DejaVu Sans Bold')` | Create editable native text in an attached sketch. |
| [Up](../api/primitives2d/#primitives2d-up) | Constructor | `Up(distance, *, radius=None, name=None)` | Draw a positive-length line up along a local sketch axis. |

## Shape 2D

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Contour2D.copy](../api/shape2d/#shape2d-copy) | Method | `contour.copy()` | Create an independent Polygon2D or Path2D contour. |
| [Contour2D.mirror](../api/shape2d/#shape2d-mirror) | Method | `contour.mirror(axis)` | Reflect one independent contour in local sketch coordinates. |

## Shape 2D / Named Geometry

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Contour2D.segments](../api/shape2d/named-geometry/#shape2d-named-geometry-segments) | Property | `profile.segments` | Read authored named segments without a backend. |
| [Contour2D.vertices](../api/shape2d/named-geometry/#shape2d-named-geometry-vertices) | Property | `profile.vertices` | Read authored named vertices without a backend. |

## Primitives 3D — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Box](../api/primitives3d/#primitives3d-box) | Constructor | `Box(length, width, height, *, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a selectable local origin. |
| [Cone](../api/primitives3d/#primitives3d-cone) | Constructor | `Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a native cone with a selectable origin. |
| [CounterboreHole](../api/primitives3d/#primitives3d-counterbore-hole) | Constructor | `CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)` | Create a cylindrical head recess above the drill. |
| [CountersinkHole](../api/primitives3d/#primitives3d-countersink-hole) | Constructor | `CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)` | Create a conical head recess above the drill. |
| [Cylinder](../api/primitives3d/#primitives3d-cylinder) | Constructor | `Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create an oriented cylindrical solid with a selectable origin. |
| [Hole](../api/primitives3d/#primitives3d-hole) | Constructor | `Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)` | Create a simple blind or through-all hole. |
| [OvalTube](../api/primitives3d/#primitives3d-oval-tube) | Function | `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a native elliptical hollow section. |
| [RectTube](../api/primitives3d/#primitives3d-rect-tube) | Function | `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a native rectangular hollow section. |
| [Sphere](../api/primitives3d/#primitives3d-sphere) | Constructor | `Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)` | Create a spherical solid with a selectable origin. |
| [TaperedBox](../api/primitives3d/#primitives3d-tapered-box) | Function | `TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)` | Create a straight rectangular base and inward drafted top. |
| [ThreadedHole](../api/primitives3d/#primitives3d-threaded-hole) | Constructor | `ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)` | Create a native tapped hole; cosmetic unless modeled. |
| [Torus](../api/primitives3d/#primitives3d-torus) | Constructor | `Torus(*, major, minor, anchor=Anchor.CENTER, name=None)` | Create a native torus with a selectable origin. |
| [Tube](../api/primitives3d/#primitives3d-tube) | Function | `Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create a native round hollow section. |

## Primitives 3D — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Hole.at](../api/primitives3d/#primitives3d-hole-at) | Method | `hole.at(x, y, z)` | Place a hole at an absolute surface entry. |
| [Composition](../api/primitives3d/#primitives3d-hole-compose) | Operator | `a + b` | Compose two placed holes into an ordered, reusable drilling intent. |
| [PlacedHole.copy](../api/primitives3d/#primitives3d-hole-copy) | Method | `placed_hole.copy()` | Copy the complete ordered drilling intent with independent operation identities. |
| [PlacedHole.move](../api/primitives3d/#primitives3d-hole-move) | Method | `placed_hole.move(x=0, y=0, z=0)` | Translate all entry points relatively without changing drill directions. |
| [Hole.on](../api/primitives3d/#primitives3d-hole-on) | Method | `hole.on(target, *, x=0, y=0)` | Place a native hole on an actual planar face. |
| [PlacedHole.at](../api/primitives3d/#primitives3d-hole-placed-at) | Method | `placed_hole.at(x, y, z)` | Place the first entry at an absolute owner-coordinate point. |
| [PlacedHole.rotate](../api/primitives3d/#primitives3d-hole-rotate) | Method | `placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)` | Rotate all entries and drill directions about the first entry in XYZ order. |

## Sketch — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Sketch](../api/sketch/#sketch-sketch) | Constructor | `Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)` | Collect ordered 2D geometry on a plane, datum or native face. |

## Sketch — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Sketch.chain](../api/sketch/#sketch-chain) | Method | `sketch.chain(*, start)` | Start an open connected sketch chain. |
| [SketchChain.finish](../api/sketch/#sketch-chain-finish) | Method | `chain.finish()` | Complete the open connected chain. |
| [SketchChain.line_to](../api/sketch/#sketch-chain-line-to) | Method | `chain.line_to(end)` | Append a connected straight segment. |
| [SketchChain.tangent_arc_to](../api/sketch/#sketch-chain-tangent-arc-to) | Method | `chain.tangent_arc_to(end)` | Append a tangent arc after a line. |
| [Sketch.circular_pattern](../api/sketch/#sketch-circular-pattern) | Method | `sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)` | Create an associative circular sketch pattern. |
| [SketchPattern.exclude](../api/sketch/#sketch-exclude) | Method | `grid.exclude(indices)` | Select the complement of initial grid positions. |
| [Sketch.line](../api/sketch/#sketch-line) | Method | `sketch.line(*, start, end)` | Create a finished straight open sketch line. |
| [Sketch.linear_pattern](../api/sketch/#sketch-linear-pattern) | Method | `sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)` | Create an associative row of sketch geometry. |
| [Sketch.mirror](../api/sketch/#sketch-mirror) | Method | `sketch.mirror(source, axis)` | Mirror sketch curves with native symmetry constraints. |
| [Sketch.rectangular_pattern](../api/sketch/#sketch-rectangular-pattern) | Method | `sketch.rectangular_pattern(source, *, count, spacing, alignment='start', reversed=False, suppress=None)` | Create an associative rectangular sketch pattern. |
| [SketchPattern.select](../api/sketch/#sketch-select) | Method | `grid.select(indices)` | Select initial grid positions. |

## Components — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Assembly](../api/components/#components-assembly) | Constructor | `Assembly(name, *, occurrence_name=None)` | Author a named assembly of independent component occurrences. |
| [assembly](../api/components/#components-assembly-decorator) | Decorator | `assembly(cls=None, *, name=None)` | Declare a reusable named assembly factory. |
| [Component](../api/components/#components-component) | Constructor | `Component(name, *, occurrence_name=None, material=None, appearance=None)` | Author independent solids in a named component. |
| [ComponentProperties](../api/components/#components-component-properties) | Constructor | `ComponentProperties(*, material=None, appearance=None, compensation=None)` | Group reusable component authoring properties. |
| [component](../api/components/#components-decorator) | Decorator | `component(cls=None, *, name=None)` | Declare a class as a component factory. |
| [DrawingDimension](../api/components/#components-drawing-dimension) | Constructor | `DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Describe a dimension on a drawing without changing the model. |
| [DrawingNote](../api/components/#components-drawing-note) | Constructor | `DrawingNote(content, at, cap_mm=3.5, align='left')` | Place text on a drawing sheet. |
| [DrawingRevision](../api/components/#components-drawing-revision) | Constructor | `DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)` | Describe a revision row for a drawing. |
| [DrawingView](../api/components/#components-drawing-view) | Constructor | `DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)` | Set the position, scale and appearance of a drawing view. |
| [Material](../api/components/#components-material) | Function | `Material(name, *, density_g_cm3, color=None)` | Create an immutable physical material definition. |

## Components — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Component.align](../api/components/#components-align-component) | Method | `component.align(target, child)` | Align parallel occurrence datums without a joint. |
| [Occurrence.align](../api/components/#components-align-occurrence) | Method | `occurrence.align(target, child)` | Align parallel occurrence datums without a joint. |
| [Component.at](../api/components/#components-at-component) | Method | `component.at(x=0, y=0, z=0, *, rotation=None)` | Set the absolute origin; preserve orientation unless explicitly supplied. |
| [Occurrence.at](../api/components/#components-at-occurrence) | Method | `occurrence.at(x=0, y=0, z=0, *, rotation=None)` | Set the absolute origin; preserve orientation unless explicitly supplied. |
| [Component.attach](../api/components/#components-attach-component) | Method | `component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [Occurrence.attach](../api/components/#components-attach-occurrence) | Method | `occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [Component.child](../api/components/#components-child-component) | Method | `component.child(name)` | Select one direct child occurrence by semantic name. |
| [Occurrence.child](../api/components/#components-child-occurrence) | Method | `occurrence.child(name)` | Select one direct child occurrence by semantic name. |
| [ChildReference.child](../api/components/#components-child-reference) | Method | `child_reference.child(name)` | Select one direct child occurrence by semantic name. |
| [Composition](../api/components/#components-compose) | Operator | `a + b` | Compose independent sibling occurrences without a Boolean or joint. |
| [Component.configure](../api/components/#components-configure) | Method | `component.configure(*, active, columns, rows, drives=None)` | Attach native configurations to the completed final component. |
| [Component.copy](../api/components/#components-copy) | Method | `component.copy(*, name=None)` | Create a linked occurrence of the same definition. |
| [Occurrence.copy](../api/components/#components-copy-occurrence) | Method | `occurrence.copy(*, name=None)` | Create a linked occurrence of the same definition. |
| [ChildReference.datum](../api/components/#components-datum-child) | Method | `child.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [Component.datum](../api/components/#components-datum-component) | Method | `component.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [Occurrence.datum](../api/components/#components-datum-occurrence) | Method | `occurrence.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [DrawingDimension.faces](../api/components/#components-drawing-faces) | Method | `DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the separation between two parallel planar faces. |
| [DrawingDimension.linear](../api/components/#components-drawing-linear) | Method | `DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Dimension the distance between two model points. |
| [DrawingDimension.radial](../api/components/#components-drawing-radial) | Method | `DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Add a radius or diameter dimension to a circular edge. |
| [Component.feature](../api/components/#components-feature-component) | Method | `component.feature(name)` | Resolve one exact named cut in the component definition. |
| [Occurrence.feature](../api/components/#components-feature-occurrence) | Method | `occurrence.feature(name)` | Resolve one exact named cut in the component definition. |
| [ChildReference.feature](../api/components/#components-feature-reference) | Method | `child_reference.feature(name)` | Resolve one exact named cut in the component definition. |
| [Component.move](../api/components/#components-move-component) | Method | `component.move(x=0, y=0, z=0)` | Translate the same occurrence in parent axes, in mm. |
| [Occurrence.move](../api/components/#components-move-occurrence) | Method | `occurrence.move(x=0, y=0, z=0)` | Translate the same occurrence in parent axes, in mm. |
| [Component.on](../api/components/#components-on-component) | Method | `component.on(target, *, x=0, y=0, child=None)` | Mate a local bottom datum geometrically without a joint. |
| [Occurrence.on](../api/components/#components-on-occurrence) | Method | `occurrence.on(target, *, x=0, y=0, child=None)` | Mate a local bottom datum geometrically without a joint. |
| [Component.rotate](../api/components/#components-rotate-component) | Method | `component.rotate(axis, angle) / component.rotate(*, x=0, y=0, z=0)` | Rotate about its own origin in parent X, Y, Z order, in degrees. |
| [Occurrence.rotate](../api/components/#components-rotate-occurrence) | Method | `occurrence.rotate(axis, angle) / occurrence.rotate(*, x=0, y=0, z=0)` | Rotate about its own origin in parent X, Y, Z order, in degrees. |
| [Component.set](../api/components/#components-set) | Method | `component.set(**changes)` | Change existing parameters after native construction. |
| [Assembly.show_assembled](../api/components/#components-show-assembled) | Method | `assembly.show_assembled()` | Display the physical assembled positions again. |
| [Assembly.show_exploded](../api/components/#components-show-exploded) | Method | `assembly.show_exploded(name)` | Display a previously defined exploded view. |
| [Component.with_appearance](../api/components/#components-with-appearance) | Method | `component.with_appearance(color)` | Assign an explicit display color default independently of material. |
| [Component.with_drawing](../api/components/#components-with-drawing) | Method | `component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)` | Declare a technical drawing of a completed component or selected occurrence. |
| [Assembly.with_exploded_view](../api/components/#components-with-exploded-view) | Method | `assembly.with_exploded_view(name, *, scale=None, moves=None)` | Define a named exploded presentation of a completed assembly. |
| [Component.with_material](../api/components/#components-with-material) | Method | `component.with_material(material)` | Assign the physical material default for directly owned final bodies. |

## Features — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [feature](../api/features/#features-feature) | Function | `feature(name, *, suppressed=False)` | Explicitly name one supported authored history operation. |
| [Loft](../api/features/#features-loft) | Function | `Loft(sections, *, name=None)` | Connect two completed closed sketch sections with one native solid loft. |

## Features — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Shape.chamfer](../api/features/#features-chamfer) | Method | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with native equal or unequal setbacks. |
| [Shape2D.extrude](../api/features/#features-extrude) | Method | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [Sketch.extrude](../api/features/#features-extrude-sketch) | Method | `sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [Shape.fillet](../api/features/#features-fillet) | Method | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a native exact constant radius. |
| [Sketch.revolve](../api/features/#features-revolve) | Method | `sketch.revolve(*, axis, angle=360, sym=False, name=None)` | Revolve one closed sketch profile around a coplanar axis. |
| [Shape.circular_pattern](../api/features/#features-shape-circular-pattern) | Method | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)` | Create a native circular body or feature pattern. |
| [Shape.linear_pattern](../api/features/#features-shape-linear-pattern) | Method | `shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)` | Create a native linear body or feature pattern. |
| [Shape.path_pattern](../api/features/#features-shape-path-pattern) | Method | `shape.path_pattern(source=None, *, path, count, spacing, feature=None)` | Create native copies along an authored contour sketch. |
| [Shape.rectangular_pattern](../api/features/#features-shape-rectangular-pattern) | Method | `shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)` | Create a native rectangular body or feature pattern. |
| [Shape.shell](../api/features/#features-shell) | Method | `shape.shell(thickness, *, open=Faces.TOP)` | Create an inward shell with exact selected open faces. |

## Sheet Metal

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [OpenSketchChain.contour_flange](../api/sheet-metal/#features-contour-flange) | Method | `contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)` | Create a native sheet contour flange. |
| [Shape.flange](../api/sheet-metal/#features-flange) | Method | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add native edge flanges to existing sheet material. |
| [Shape.fold](../api/sheet-metal/#features-fold) | Method | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Fold existing sheet material along a straight line. |
| [Shape.hem](../api/sheet-metal/#features-hem) | Method | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold native sheet edges back through 180 degrees. |
| [Shape.path_flange](../api/sheet-metal/#features-path-flange) | Method | `shape.path_flange(*, edge, path, radius=None)` | Add a native flange along a completed straight-segment path. |
| [Shape.perforate](../api/sheet-metal/#features-perforate) | Method | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Add native sheet manufacturing perforation metadata. |
| [Sketch.sheet_metal](../api/sheet-metal/#features-sheet-metal) | Method | `sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')` | Create native sheet material from one closed blank. |

## Plastic — Standalone calls

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Boss](../api/plastic/#features-boss) | Function | `Boss(*, d, h, hole_d=None, direction=None)` | Create a native screw boss. |
| [Lip](../api/plastic/#features-lip) | Function | `Lip(*, width, height)` | Create a native shell rim lip. |
| [Rest](../api/plastic/#features-rest) | Function | `Rest(*, width, height, length=None, along=None, direction=None)` | Create a native support pad. |
| [SnapFit](../api/plastic/#features-snap-fit) | Function | `SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)` | Create a native cantilever snap fit. |

## Plastic — Methods and operators

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [PlasticFeature.at](../api/plastic/#features-plastic-at) | Method | `plasticfeature.at(x, y, z)` | Place a plastic feature on its receiver. |
| [PlasticFeature.on](../api/plastic/#features-plastic-on) | Method | `plasticfeature.on(target, *, x=0, y=0)` | Place a native Boss on the exact shell inner bottom. |

## Transformations

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Shape.align](../api/transformations/#transformations-align) | Method | `shape.align(target, child)` | Make two parallel datum planes coincide. |
| [Shape.at](../api/transformations/#transformations-at) | Method | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [Shape.attach](../api/transformations/#transformations-attach) | Method | `shape.attach(target, child)` | Mate two object-owned reference frames. |
| [ConstructionPlane.move](../api/transformations/#transformations-construction-plane-move) | Method | `construction_plane.move(x=0, y=0, z=0)` | Translate along the owner-local XYZ axes without rotating the plane. |
| [ConstructionPlane.rotate](../api/transformations/#transformations-construction-plane-rotate) | Method | `construction_plane.rotate(x=0, y=0, z=0)` | Rotate about the plane's own origin using owner X, Y, Z axes in that order. |
| [Shape.mirror](../api/transformations/#transformations-mirror) | Method | `shape.mirror(plane)` | Reflect a shape across a standard or transformed plane. |
| [Shape.move](../api/transformations/#transformations-move) | Method | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [Shape2D.move](../api/transformations/#transformations-move2d) | Method | `entity.move(x=0, y=0)` | Move a planar value or an entity inside its owning sketch. |
| [Shape.on](../api/transformations/#transformations-on) | Method | `shape.on(target, *, x=0, y=0)` | Place the local bottom on a target datum. |
| [Plane.move](../api/transformations/#transformations-plane-move) | Method | `plane.move(x=0, y=0, z=0)` | Translate along the owner-local XYZ axes without rotating the plane. |
| [Plane.rotate](../api/transformations/#transformations-plane-rotate) | Method | `plane.rotate(x=0, y=0, z=0)` | Rotate about the plane's own origin using owner X, Y, Z axes in that order. |
| [Shape.rotate](../api/transformations/#transformations-rotate) | Method | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body around its authored origin in degrees. |

## Body operations

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Shape.configure](../api/body/#body-configure) | Method | `shape.configure(*, active, columns, rows, drives=None)` | Attach native editable configurations to a final body. |
| [Shape.copy](../api/body/#body-copy) | Method | `shape.copy(*, name=None)` | Create an independent native copy without rebuilding the source. |
| [Shape.face](../api/body/#body-face) | Method | `shape.face(selector)` | Select an actual planar cardinal or shell-relative surface. |
| [Shape.feature_suppress_when](../api/body/#body-feature-suppress-when) | Method | `shape.feature_suppress_when(source, parameter, *, below)` | Automatically suppress an applied cut below an input threshold. |
| [Shape.name](../api/body/#body-name) | Property | `shape.name` | Read the authored name without consulting a backend. |
| [Shape.rename](../api/body/#body-rename) | Method | `shape.rename(name)` | Change the authored and native body name. |
| [Shape.segments](../api/body/#body-segments) | Property | `shape.segments` | Read authored named segments without a backend. |
| [Shape.set](../api/body/#body-set) | Method | `shape.set(**changes)` | Change existing parameters after native construction. |
| [Shape.vertices](../api/body/#body-vertices) | Property | `shape.vertices` | Read authored named vertices without a backend. |
| [Shape.with_appearance](../api/body/#body-with-appearance) | Method | `shape.with_appearance(color)` | Set an independent final-body display color. |
| [Shape.with_material](../api/body/#body-with-material) | Method | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to the final body. |

## Booleans

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Addition](../api/booleans/#booleans-add) | Operator | `a + b` | Join solid shapes or apply a placed native feature. |
| [Cut](../api/booleans/#booleans-cut) | Operator | `a - b` | Subtract the right solid shape from the left shape. |
| [Cut 2D](../api/booleans/#booleans-cut2d) | Operator | `a - b` | Remove the right planar material from the left. |
| [Intersect](../api/booleans/#booleans-intersect) | Operator | `a & b` | Keep only the geometry shared by both shapes. |
| [Intersect 2D](../api/booleans/#booleans-intersect2d) | Operator | `a & b` | Retain the planar material shared by both operands. |
| [Union](../api/booleans/#booleans-union) | Operator | `a \| b` | Combine shapes into a single geometry. |
| [Union 2D](../api/booleans/#booleans-union2d) | Operator | `a + b / a \| b` | Combine both planar material areas. A contained circle does not create a hole. |

## Parameters

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [Compensation](../api/parameters/#parameters-compensation) | Constructor | `Compensation(fixed=0, relative=0, minimum=None, maximum=None)` | Define a reusable signed per-side correction. |
| [grow](../api/parameters/#parameters-grow) | Function | `grow(nominal, corr, *, faces=2)` | Add a per-side correction to a chosen dimension. |
| [half](../api/parameters/#parameters-half) | Function | `half(value)` | Return half without flattening a dependency. |
| [midpoint](../api/parameters/#parameters-midpoint) | Function | `midpoint(a, b)` | Return the arithmetic mean of two scalars. |
| [num](../api/parameters/#parameters-num) | Function | `num(value)` | Read the current numeric value explicitly. |
| [Parameter](../api/parameters/#parameters-parameter) | Constructor | `Parameter(name, value, *, unit=None)` | Declare an explicit named scalar. |
| [shrink](../api/parameters/#parameters-shrink) | Function | `shrink(nominal, corr, *, faces=2)` | Subtract a per-side correction from a chosen dimension. |

## CADMath

| Operation | Kind | Syntax | Description |
| --- | --- | --- | --- |
| [cadmath.abs](../api/cadmath/#cadmath-abs) | Function | `cadmath.abs(value)` | Return the magnitude, preserving the dimensional role. |
| [cadmath.atan](../api/cadmath/#cadmath-atan) | Function | `cadmath.atan(value)` | Return the inverse tangent of a unitless value in degrees. |
| [cadmath.floor](../api/cadmath/#cadmath-floor) | Function | `cadmath.floor(value)` | Round a unitless value down to an integer. |
| [cadmath.max](../api/cadmath/#cadmath-max) | Function | `cadmath.max(*values)` | Return the largest of at least two compatible values. |
| [cadmath.min](../api/cadmath/#cadmath-min) | Function | `cadmath.min(*values)` | Return the smallest of at least two compatible values. |
| [cadmath.round](../api/cadmath/#cadmath-round) | Function | `cadmath.round(value)` | Round a unitless value to the nearest integer, with ties away from zero. |
| [cadmath.sqrt](../api/cadmath/#cadmath-sqrt) | Function | `cadmath.sqrt(value)` | Return the square root of a unitless value. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](../api/geometry/anchor/#geometry-anchor) | `Anchor.CENTER` |
| [AnchorFrame](../api/geometry/anchorframe/#geometry-anchorframe) | `AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)` |
| [Axis](../api/geometry/axis/#geometry-axis) | `Axis.X` |
| [AxisLine](../api/geometry/axisline/#geometry-axisline) | `AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])` |
| [ConstructionPlane](../api/geometry/constructionplane/#geometry-constructionplane) | `ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])` |
| [Direction](../api/geometry/direction/#geometry-direction) | `Direction.POSITIVE` |
| [Edges](../api/geometry/edges/#geometry-edges) | `Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)` |
| [Faces](../api/geometry/faces/#geometry-faces) | `Faces.TOP` |
| [Plane](../api/geometry/plane/#geometry-plane) | `Plane.XY` |
| [Reference](../api/geometry/reference/#geometry-reference) | `Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)` |
| [Vector](../api/geometry/vector/#geometry-vector) | `Vector(x: float, y: float, z: float)` |

## Examples

Open an operation in the API Reference for its complete examples.
