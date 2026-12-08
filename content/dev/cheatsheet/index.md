---
title: "Cheatsheet"
---

## Syntax {#modeling-cheatsheet}

Snapshot: **step0123**

Qualified source: `7811650f1ed99a6f3104c23939a305b5ca20e6dc`

Qualification: **passed (stale)**


## Primitives 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [ArcBy](../api/primitives2d/#primitives2d-arc-by) | `ArcBy(*, through, end, name=None)` | Define an exact three-point arc with through and end points relative to the arc start. |
| [ArcTo](../api/primitives2d/#primitives2d-arc-to) | `ArcTo(*, through, end, name=None)` | Define an exact three-point arc with through and end points absolute in sketch coordinates. |
| [Circle2D](../api/primitives2d/#primitives2d-circle) | `Circle2D(*, d=None, r=None)` | Create a centered circle independently or in the active sketch. |
| [Close](../api/primitives2d/#primitives2d-close) | `Close(*, radius=None, name=None)` | Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius. |
| [Down](../api/primitives2d/#primitives2d-down) | `Down(distance, *, radius=None, name=None)` | Draw a positive-length line down along a local sketch axis. |
| [Ellipse2D](../api/primitives2d/#primitives2d-ellipse) | `Ellipse2D(length, width)` | Create a centered exact ellipse with independent local X and Y diameters. |
| [Left](../api/primitives2d/#primitives2d-left) | `Left(distance, *, radius=None, name=None)` | Draw a positive-length line left along a local sketch axis. |
| [LineBy](../api/primitives2d/#primitives2d-line-by) | `LineBy(dx, dy, *, radius=None, name=None)` | Draw a straight line by relative displacement. |
| [LineTo](../api/primitives2d/#primitives2d-line-to) | `LineTo(x, y, *, radius=None, name=None)` | Draw a straight line to an absolute sketch-local endpoint. |
| [Path2D](../api/primitives2d/#primitives2d-path) | `Path2D(elements)` | Create a closed contour from an ordered list of connected Start, line/arc and Close elements. |
| [Polygon2D](../api/primitives2d/#primitives2d-polygon) | `Polygon2D(points)` | Create a closed ordered straight-sided profile. |
| [Rectangle2D](../api/primitives2d/#primitives2d-rectangle) | `Rectangle2D(length, width)` | Create a centered rectangle independently or in the active sketch. |
| [RegularPolygon2D](../api/primitives2d/#primitives2d-regular-polygon) | `RegularPolygon2D(*, sides, across_flats=None, across_corners=None)` | Create a centered regular polygon from exactly one opposing flats or corners dimension. |
| [Right](../api/primitives2d/#primitives2d-right) | `Right(distance, *, radius=None, name=None)` | Draw a positive-length line right along a local sketch axis. |
| [RoundedRectangle2D](../api/primitives2d/#primitives2d-rounded-rectangle) | `RoundedRectangle2D(length, width, *, radius)` | Create a centered rectangle with four equal exact circular corner radii. |
| [SlotArcCenter2D](../api/primitives2d/#primitives2d-slot-arc-center) | `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)` | Create a native curved slot profile. |
| [SlotArcThreePoint2D](../api/primitives2d/#primitives2d-slot-arc-three-point) | `SlotArcThreePoint2D(start, through, end, width)` | Create a native curved slot profile. |
| [SlotCenterPoint2D](../api/primitives2d/#primitives2d-slot-center-point) | `SlotCenterPoint2D(center, end, width)` | Create a native straight slot profile. |
| [SlotCenterToCenter2D](../api/primitives2d/#primitives2d-slot-center-to-center) | `SlotCenterToCenter2D(p0, p1, width)` | Create a native straight slot profile. |
| [SlotOverall2D](../api/primitives2d/#primitives2d-slot-overall) | `SlotOverall2D(p0, p1, width)` | Create a native straight slot profile. |
| [Start](../api/primitives2d/#primitives2d-start) | `Start(x, y, *, radius=None, name=None)` | Set the initial point; its radius rounds the final-to-first transition. |
| [Text2D](../api/primitives2d/#primitives2d-text) | `Text2D(text, *, height=6, font='DejaVu Sans Bold')` | Create editable native text in an attached sketch. |
| [Up](../api/primitives2d/#primitives2d-up) | `Up(distance, *, radius=None, name=None)` | Draw a positive-length line up along a local sketch axis. |

## Shape 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [copy](../api/shape2d/#shape2d-copy) | `contour.copy()` | Create an independent Polygon2D or Path2D contour. |
| [mirror](../api/shape2d/#shape2d-mirror) | `contour.mirror(axis)` | Reflect one independent contour in local sketch coordinates. |

## Shape 2D / Named Geometry

| Operation | Syntax | Description |
| --- | --- | --- |
| [segments](../api/shape2d/named-geometry/#shape2d-named-geometry-segments) | `profile.segments` | Read authored named segments without a backend. |
| [vertices](../api/shape2d/named-geometry/#shape2d-named-geometry-vertices) | `profile.vertices` | Read authored named vertices without a backend. |

## Primitives 3D

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](../api/primitives3d/#primitives3d-box) | `Box(length, width, height, *, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a selectable local origin. |
| [Cone](../api/primitives3d/#primitives3d-cone) | `Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a native cone with a selectable origin. |
| [CounterboreHole](../api/primitives3d/#primitives3d-counterbore-hole) | `CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)` | Create a cylindrical head recess above the drill. |
| [CountersinkHole](../api/primitives3d/#primitives3d-countersink-hole) | `CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)` | Create a conical head recess above the drill. |
| [Cylinder](../api/primitives3d/#primitives3d-cylinder) | `Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create an oriented cylindrical solid with a selectable origin. |
| [Hole](../api/primitives3d/#primitives3d-hole) | `Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)` | Create a simple blind or through-all hole. |
| [at](../api/primitives3d/#primitives3d-hole-at) | `hole.at(x, y, z)` | Place a hole at an absolute surface entry. |
| [Composition](../api/primitives3d/#primitives3d-hole-compose) | `a + b` | Compose two placed holes into an ordered, reusable drilling intent. |
| [copy](../api/primitives3d/#primitives3d-hole-copy) | `placed_hole.copy()` | Copy the complete ordered drilling intent with independent operation identities. |
| [move](../api/primitives3d/#primitives3d-hole-move) | `placed_hole.move(x=0, y=0, z=0)` | Translate all entry points relatively without changing drill directions. |
| [on](../api/primitives3d/#primitives3d-hole-on) | `hole.on(target, *, x=0, y=0)` | Place a native hole on an actual planar face. |
| [at](../api/primitives3d/#primitives3d-hole-placed-at) | `placed_hole.at(x, y, z)` | Place the first entry at an absolute owner-coordinate point. |
| [rotate](../api/primitives3d/#primitives3d-hole-rotate) | `placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)` | Rotate all entries and drill directions about the first entry in XYZ order. |
| [OvalTube](../api/primitives3d/#primitives3d-oval-tube) | `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a native elliptical hollow section. |
| [RectTube](../api/primitives3d/#primitives3d-rect-tube) | `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a native rectangular hollow section. |
| [Sphere](../api/primitives3d/#primitives3d-sphere) | `Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)` | Create a spherical solid with a selectable origin. |
| [TaperedBox](../api/primitives3d/#primitives3d-tapered-box) | `TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)` | Create a straight rectangular base and inward drafted top. |
| [ThreadedHole](../api/primitives3d/#primitives3d-threaded-hole) | `ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)` | Create a native tapped hole; cosmetic unless modeled. |
| [Torus](../api/primitives3d/#primitives3d-torus) | `Torus(*, major, minor, anchor=Anchor.CENTER, name=None)` | Create a native torus with a selectable origin. |
| [Tube](../api/primitives3d/#primitives3d-tube) | `Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create a native round hollow section. |

## Sketch

| Operation | Syntax | Description |
| --- | --- | --- |
| [chain](../api/sketch/#sketch-chain) | `sketch.chain(*, start)` | Start an open connected sketch chain. |
| [finish](../api/sketch/#sketch-chain-finish) | `chain.finish()` | Complete the open connected chain. |
| [line_to](../api/sketch/#sketch-chain-line-to) | `chain.line_to(end)` | Append a connected straight segment. |
| [tangent_arc_to](../api/sketch/#sketch-chain-tangent-arc-to) | `chain.tangent_arc_to(end)` | Append a tangent arc after a line. |
| [circular_pattern](../api/sketch/#sketch-circular-pattern) | `sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)` | Create an associative circular sketch pattern. |
| [exclude](../api/sketch/#sketch-exclude) | `grid.exclude(indices)` | Select the complement of initial grid positions. |
| [line](../api/sketch/#sketch-line) | `sketch.line(*, start, end)` | Create a finished straight open sketch line. |
| [linear_pattern](../api/sketch/#sketch-linear-pattern) | `sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False)` | Create an associative row of sketch geometry. |
| [mirror](../api/sketch/#sketch-mirror) | `sketch.mirror(source, axis)` | Mirror sketch curves with native symmetry constraints. |
| [rectangular_pattern](../api/sketch/#sketch-rectangular-pattern) | `sketch.rectangular_pattern(source, *, count, spacing, alignment='start', reversed=False, suppress=None)` | Create an associative rectangular sketch pattern. |
| [select](../api/sketch/#sketch-select) | `grid.select(indices)` | Select initial grid positions. |
| [Sketch](../api/sketch/#sketch-sketch) | `Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)` | Collect ordered 2D geometry on a plane, datum or native face. |

## Components

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](../api/components/#components-align-component) | `component.align(target, child)` | Align parallel occurrence datums without a joint. |
| [align](../api/components/#components-align-occurrence) | `occurrence.align(target, child)` | Align parallel occurrence datums without a joint. |
| [Assembly](../api/components/#components-assembly) | `Assembly(name, *, occurrence_name=None)` | Author a named assembly of independent component occurrences. |
| [assembly](../api/components/#components-assembly-decorator) | `assembly(cls=None, *, name=None)` | Declare a reusable named assembly factory. |
| [at](../api/components/#components-at-component) | `component.at(x=0, y=0, z=0, *, rotation=None)` | Set the absolute origin; preserve orientation unless explicitly supplied. |
| [at](../api/components/#components-at-occurrence) | `occurrence.at(x=0, y=0, z=0, *, rotation=None)` | Set the absolute origin; preserve orientation unless explicitly supplied. |
| [attach](../api/components/#components-attach-component) | `component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [attach](../api/components/#components-attach-occurrence) | `occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [child](../api/components/#components-child-component) | `component.child(name)` | Select one direct child occurrence by semantic name. |
| [child](../api/components/#components-child-occurrence) | `occurrence.child(name)` | Select one direct child occurrence by semantic name. |
| [child](../api/components/#components-child-reference) | `child_reference.child(name)` | Select one direct child occurrence by semantic name. |
| [Component](../api/components/#components-component) | `Component(name, *, occurrence_name=None, material=None, appearance=None)` | Author independent solids in a named component. |
| [Composition](../api/components/#components-compose) | `a + b` | Compose independent sibling occurrences without a Boolean or joint. |
| [configure](../api/components/#components-configure) | `component.configure(*, active, columns, rows, drives=None)` | Attach native configurations to the completed final component. |
| [copy](../api/components/#components-copy) | `component.copy(*, name=None)` | Create a linked occurrence of the same definition. |
| [copy](../api/components/#components-copy-occurrence) | `occurrence.copy(*, name=None)` | Create a linked occurrence of the same definition. |
| [datum](../api/components/#components-datum-child) | `child.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [datum](../api/components/#components-datum-component) | `component.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [datum](../api/components/#components-datum-occurrence) | `occurrence.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [component](../api/components/#components-decorator) | `component(cls=None, *, name=None)` | Declare a class as a component factory. |
| [DrawingDimension](../api/components/#components-drawing-dimension) | `DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Construct an immutable drawing dimension presentation value. |
| [faces](../api/components/#components-drawing-faces) | `DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Declare a native associative faces dimension from model-space picks. |
| [linear](../api/components/#components-drawing-linear) | `DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Declare a native associative linear dimension from model-space picks. |
| [DrawingNote](../api/components/#components-drawing-note) | `DrawingNote(content, at, cap_mm=3.5, align='left')` | Construct an immutable drawing note presentation value. |
| [radial](../api/components/#components-drawing-radial) | `DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Declare a native associative radial dimension from model-space picks. |
| [DrawingRevision](../api/components/#components-drawing-revision) | `DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)` | Construct an immutable drawing revision presentation value. |
| [DrawingView](../api/components/#components-drawing-view) | `DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)` | Construct an immutable drawing view presentation value. |
| [feature](../api/components/#components-feature-component) | `component.feature(name)` | Resolve one exact named cut in the component definition. |
| [feature](../api/components/#components-feature-occurrence) | `occurrence.feature(name)` | Resolve one exact named cut in the component definition. |
| [feature](../api/components/#components-feature-reference) | `child_reference.feature(name)` | Resolve one exact named cut in the component definition. |
| [Material](../api/components/#components-material) | `Material(name, *, density_g_cm3, color=None)` | Create an immutable physical material definition. |
| [move](../api/components/#components-move-component) | `component.move(x=0, y=0, z=0)` | Translate the same occurrence in parent axes, in mm. |
| [move](../api/components/#components-move-occurrence) | `occurrence.move(x=0, y=0, z=0)` | Translate the same occurrence in parent axes, in mm. |
| [on](../api/components/#components-on-component) | `component.on(target, *, x=0, y=0, child=None)` | Mate a local bottom datum geometrically without a joint. |
| [on](../api/components/#components-on-occurrence) | `occurrence.on(target, *, x=0, y=0, child=None)` | Mate a local bottom datum geometrically without a joint. |
| [rotate](../api/components/#components-rotate-component) | `component.rotate(axis, angle) / component.rotate(*, x=0, y=0, z=0)` | Rotate about its own origin in parent X, Y, Z order, in degrees. |
| [rotate](../api/components/#components-rotate-occurrence) | `occurrence.rotate(axis, angle) / occurrence.rotate(*, x=0, y=0, z=0)` | Rotate about its own origin in parent X, Y, Z order, in degrees. |
| [set](../api/components/#components-set) | `component.set(**changes)` | Change existing parameters after native construction. |
| [show_assembled](../api/components/#components-show-assembled) | `assembly.show_assembled()` | Select assembled presentation without removing named view definitions. |
| [show_exploded](../api/components/#components-show-exploded) | `assembly.show_exploded(name)` | Select one declared view as the final displayed presentation. Physical assembly placements are unchanged. |
| [with_appearance](../api/components/#components-with-appearance) | `component.with_appearance(color)` | Assign an explicit display color default independently of material. |
| [with_drawing](../api/components/#components-with-drawing) | `component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)` | Declare a drawing on a completed final occurrence. Execute geometry first, then explicitly create the sheet using Forge.create_drawings(model). |
| [with_exploded_view](../api/components/#components-with-exploded-view) | `assembly.with_exploded_view(name, *, scale=None, moves=None)` | Declare a native presentation view on the final assembly. Compose and copy before declaring views. Explicit moves are absolute world-space displacements relative to physical positions, not replacement transforms. Select the view-bearing assembly as model. Shared nested occurrence targets are ambiguous and rejected. |
| [with_material](../api/components/#components-with-material) | `component.with_material(material)` | Assign the physical material default for directly owned final bodies. |

## Features

| Operation | Syntax | Description |
| --- | --- | --- |
| [chamfer](../api/features/#features-chamfer) | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with native equal or unequal setbacks. |
| [extrude](../api/features/#features-extrude) | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [extrude](../api/features/#features-extrude-sketch) | `sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [feature](../api/features/#features-feature) | `feature(name, *, suppressed=False)` | Explicitly name one authored cut in the body history. |
| [fillet](../api/features/#features-fillet) | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a native exact constant radius. |
| [Loft](../api/features/#features-loft) | `Loft(sections, *, name=None)` | Connect two completed closed sketch sections with one native solid loft. |
| [revolve](../api/features/#features-revolve) | `sketch.revolve(*, axis, angle=360, sym=False, name=None)` | Revolve one closed sketch profile around a coplanar axis. |
| [circular_pattern](../api/features/#features-shape-circular-pattern) | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)` | Create a native circular body or feature pattern. |
| [linear_pattern](../api/features/#features-shape-linear-pattern) | `shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)` | Create a native linear body or feature pattern. |
| [path_pattern](../api/features/#features-shape-path-pattern) | `shape.path_pattern(source=None, *, path, count, spacing, feature=None)` | Create native copies along an authored contour sketch. |
| [rectangular_pattern](../api/features/#features-shape-rectangular-pattern) | `shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)` | Create a native rectangular body or feature pattern. |
| [shell](../api/features/#features-shell) | `shape.shell(thickness, *, open=Faces.TOP)` | Create an inward shell with exact selected open faces. |

## Sheet Metal

| Operation | Syntax | Description |
| --- | --- | --- |
| [contour_flange](../api/sheet-metal/#features-contour-flange) | `contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)` | Create a native sheet contour flange. |
| [flange](../api/sheet-metal/#features-flange) | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add native edge flanges to existing sheet material. |
| [fold](../api/sheet-metal/#features-fold) | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Fold existing sheet material along a straight line. |
| [hem](../api/sheet-metal/#features-hem) | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold native sheet edges back through 180 degrees. |
| [path_flange](../api/sheet-metal/#features-path-flange) | `shape.path_flange(*, edge, path, radius=None)` | Add a native flange along a completed straight-segment path. |
| [perforate](../api/sheet-metal/#features-perforate) | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Add native sheet manufacturing perforation metadata. |
| [sheet_metal](../api/sheet-metal/#features-sheet-metal) | `sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')` | Create native sheet material from one closed blank. |

## Plastic

| Operation | Syntax | Description |
| --- | --- | --- |
| [Boss](../api/plastic/#features-boss) | `Boss(*, d, h, hole_d=None, direction=None)` | Create a native screw boss. |
| [Lip](../api/plastic/#features-lip) | `Lip(*, width, height)` | Create a native shell rim lip. |
| [at](../api/plastic/#features-plastic-at) | `plasticfeature.at(x, y, z)` | Place a plastic feature on its receiver. |
| [on](../api/plastic/#features-plastic-on) | `plasticfeature.on(target, *, x=0, y=0)` | Place a native Boss on the exact shell inner bottom. |
| [Rest](../api/plastic/#features-rest) | `Rest(*, width, height, length=None, along=None, direction=None)` | Create a native support pad. |
| [SnapFit](../api/plastic/#features-snap-fit) | `SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)` | Create a native cantilever snap fit. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](../api/transformations/#transformations-align) | `shape.align(target, child)` | Make two parallel datum planes coincide. |
| [at](../api/transformations/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [attach](../api/transformations/#transformations-attach) | `shape.attach(target, child)` | Mate two object-owned reference frames. |
| [mirror](../api/transformations/#transformations-mirror) | `shape.mirror(plane)` | Reflect a shape across a named plane. |
| [move](../api/transformations/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [move](../api/transformations/#transformations-move2d) | `entity.move(x=0, y=0)` | Move a planar value or an entity inside its owning sketch. |
| [on](../api/transformations/#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the local bottom on a target datum. |
| [rotate](../api/transformations/#transformations-rotate) | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body around its authored origin in degrees. |

## Body operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [configure](../api/body/#body-configure) | `shape.configure(*, active, columns, rows, drives=None)` | Attach native editable configurations to a final body. |
| [copy](../api/body/#body-copy) | `shape.copy(*, name=None)` | Create an independent native copy without rebuilding the source. |
| [face](../api/body/#body-face) | `shape.face(selector)` | Select an actual planar cardinal or shell-relative surface. |
| [feature_suppress_when](../api/body/#body-feature-suppress-when) | `shape.feature_suppress_when(source, parameter, *, below)` | Automatically suppress an applied cut below an input threshold. |
| [name](../api/body/#body-name) | `shape.name` | Read the authored name without consulting a backend. |
| [rename](../api/body/#body-rename) | `shape.rename(name)` | Change the authored and native body name. |
| [segments](../api/body/#body-segments) | `shape.segments` | Read authored named segments without a backend. |
| [set](../api/body/#body-set) | `shape.set(**changes)` | Change existing parameters after native construction. |
| [vertices](../api/body/#body-vertices) | `shape.vertices` | Read authored named vertices without a backend. |
| [with_appearance](../api/body/#body-with-appearance) | `shape.with_appearance(color)` | Set an independent final-body display color. |
| [with_material](../api/body/#body-with-material) | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to the final body. |

## Booleans

| Operation | Syntax | Description |
| --- | --- | --- |
| [Addition](../api/booleans/#booleans-add) | `a + b` | Join solid shapes or apply a placed native feature. |
| [Cut](../api/booleans/#booleans-cut) | `a - b` | Subtract the right solid shape from the left shape. |
| [Cut 2D](../api/booleans/#booleans-cut2d) | `a - b` | Remove the right planar material from the left. |
| [Intersect](../api/booleans/#booleans-intersect) | `a & b` | Keep only the geometry shared by both shapes. |
| [Intersect 2D](../api/booleans/#booleans-intersect2d) | `a & b` | Retain the planar material shared by both operands. |
| [Union](../api/booleans/#booleans-union) | `a \| b` | Combine shapes into a single geometry. |
| [Union 2D](../api/booleans/#booleans-union2d) | `a + b / a \| b` | Combine both planar material areas. A contained circle does not create a hole. |

## Parameters

| Operation | Syntax | Description |
| --- | --- | --- |
| [half](../api/parameters/#parameters-half) | `half(value)` | Return half without flattening a dependency. |
| [midpoint](../api/parameters/#parameters-midpoint) | `midpoint(a, b)` | Return the arithmetic mean of two scalars. |
| [num](../api/parameters/#parameters-num) | `num(value)` | Read the current numeric value explicitly. |
| [Parameter](../api/parameters/#parameters-parameter) | `Parameter(name, value, *, unit=None)` | Declare an explicit named scalar. |

## CADMath

| Operation | Syntax | Description |
| --- | --- | --- |
| [cadmath.abs](../api/cadmath/#cadmath-abs) | `cadmath.abs(value)` | Return the magnitude, preserving the dimensional role. |
| [cadmath.atan](../api/cadmath/#cadmath-atan) | `cadmath.atan(value)` | Return the inverse tangent of a unitless value in degrees. |
| [cadmath.floor](../api/cadmath/#cadmath-floor) | `cadmath.floor(value)` | Round a unitless value down to an integer. |
| [cadmath.max](../api/cadmath/#cadmath-max) | `cadmath.max(*values)` | Return the largest of at least two compatible values. |
| [cadmath.min](../api/cadmath/#cadmath-min) | `cadmath.min(*values)` | Return the smallest of at least two compatible values. |
| [cadmath.round](../api/cadmath/#cadmath-round) | `cadmath.round(value)` | Round a unitless value to the nearest integer, with ties away from zero. |
| [cadmath.sqrt](../api/cadmath/#cadmath-sqrt) | `cadmath.sqrt(value)` | Return the square root of a unitless value. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](../api/geometry/anchor/#geometry-anchor) | `Anchor.CENTER` |
| [AnchorFrame](../api/geometry/anchorframe/#geometry-anchorframe) | `AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)` |
| [Axis](../api/geometry/axis/#geometry-axis) | `Axis.X` |
| [AxisLine](../api/geometry/axisline/#geometry-axisline) | `AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])` |
| [Direction](../api/geometry/direction/#geometry-direction) | `Direction.POSITIVE` |
| [Edges](../api/geometry/edges/#geometry-edges) | `Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)` |
| [Faces](../api/geometry/faces/#geometry-faces) | `Faces.TOP` |
| [Plane](../api/geometry/plane/#geometry-plane) | `Plane.XY` |
| [Reference](../api/geometry/reference/#geometry-reference) | `Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)` |
| [Vector](../api/geometry/vector/#geometry-vector) | `Vector(x: float, y: float, z: float)` |

## Examples

Open an operation in the API Reference for its complete examples.
