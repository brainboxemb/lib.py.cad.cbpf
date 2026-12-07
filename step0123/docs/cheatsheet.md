# Modeling cheatsheet

Snapshot: **step0123**


## Primitives 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [ArcBy](modeling.md#primitives2d-arc-by) | `ArcBy(*, through, end, name=None)` | Define an exact three-point arc with through and end points relative to the arc start. |
| [ArcTo](modeling.md#primitives2d-arc-to) | `ArcTo(*, through, end, name=None)` | Define an exact three-point arc with through and end points absolute in sketch coordinates. |
| [Circle2D](modeling.md#primitives2d-circle) | `Circle2D(*, d=None, r=None)` | Create a centered circle independently or in the active sketch. |
| [Close](modeling.md#primitives2d-close) | `Close(*, radius=None, name=None)` | Close the path with one straight line if needed. An already closed path adds no line and rejects a closing name or radius. |
| [Down](modeling.md#primitives2d-down) | `Down(distance, *, radius=None, name=None)` | Draw a positive-length line down along a local sketch axis. |
| [Ellipse2D](modeling.md#primitives2d-ellipse) | `Ellipse2D(length, width)` | Create a centered exact ellipse with independent local X and Y diameters. |
| [Left](modeling.md#primitives2d-left) | `Left(distance, *, radius=None, name=None)` | Draw a positive-length line left along a local sketch axis. |
| [LineBy](modeling.md#primitives2d-line-by) | `LineBy(dx, dy, *, radius=None, name=None)` | Draw a straight line by relative displacement. |
| [LineTo](modeling.md#primitives2d-line-to) | `LineTo(x, y, *, radius=None, name=None)` | Draw a straight line to an absolute sketch-local endpoint. |
| [Path2D](modeling.md#primitives2d-path) | `Path2D(elements)` | Create a closed contour from an ordered list of connected Start, line/arc and Close elements. |
| [Polygon2D](modeling.md#primitives2d-polygon) | `Polygon2D(points)` | Create a closed ordered straight-sided profile. |
| [Rectangle2D](modeling.md#primitives2d-rectangle) | `Rectangle2D(length, width)` | Create a centered rectangle independently or in the active sketch. |
| [RegularPolygon2D](modeling.md#primitives2d-regular-polygon) | `RegularPolygon2D(*, sides, across_flats=None, across_corners=None)` | Create a centered regular polygon from exactly one opposing flats or corners dimension. |
| [Right](modeling.md#primitives2d-right) | `Right(distance, *, radius=None, name=None)` | Draw a positive-length line right along a local sketch axis. |
| [RoundedRectangle2D](modeling.md#primitives2d-rounded-rectangle) | `RoundedRectangle2D(length, width, *, radius)` | Create a centered rectangle with four equal exact circular corner radii. |
| [SlotArcCenter2D](modeling.md#primitives2d-slot-arc-center) | `SlotArcCenter2D(center, start, width, *, end=None, sweep=None)` | Create a native curved slot profile. |
| [SlotArcThreePoint2D](modeling.md#primitives2d-slot-arc-three-point) | `SlotArcThreePoint2D(start, through, end, width)` | Create a native curved slot profile. |
| [SlotCenterPoint2D](modeling.md#primitives2d-slot-center-point) | `SlotCenterPoint2D(center, end, width)` | Create a native straight slot profile. |
| [SlotCenterToCenter2D](modeling.md#primitives2d-slot-center-to-center) | `SlotCenterToCenter2D(p0, p1, width)` | Create a native straight slot profile. |
| [SlotOverall2D](modeling.md#primitives2d-slot-overall) | `SlotOverall2D(p0, p1, width)` | Create a native straight slot profile. |
| [Start](modeling.md#primitives2d-start) | `Start(x, y, *, radius=None, name=None)` | Set the initial point; its radius rounds the final-to-first transition. |
| [Text2D](modeling.md#primitives2d-text) | `Text2D(text, *, height=6, font='DejaVu Sans Bold')` | Create editable native text in an attached sketch. |
| [Up](modeling.md#primitives2d-up) | `Up(distance, *, radius=None, name=None)` | Draw a positive-length line up along a local sketch axis. |

## Shape 2D

| Operation | Syntax | Description |
| --- | --- | --- |
| [copy](modeling.md#shape2d-copy) | `contour.copy()` | Create an independent Polygon2D or Path2D contour. |
| [mirror](modeling.md#shape2d-mirror) | `contour.mirror(axis)` | Reflect one independent contour in local sketch coordinates. |

## Shape 2D / Named Geometry

| Operation | Syntax | Description |
| --- | --- | --- |
| [segments](modeling.md#shape2d-named-geometry-segments) | `profile.segments` | Read authored named segments without a backend. |
| [vertices](modeling.md#shape2d-named-geometry-vertices) | `profile.vertices` | Read authored named vertices without a backend. |

## Primitives 3D

| Operation | Syntax | Description |
| --- | --- | --- |
| [Box](modeling.md#primitives3d-box) | `Box(length, width, height, *, anchor=Anchor.CENTER, name=None)` | Create a rectangular solid with a selectable local origin. |
| [Cone](modeling.md#primitives3d-cone) | `Cone(*, d=None, r=None, h, top_d=None, top_r=None, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create a native cone with a selectable origin. |
| [CounterboreHole](modeling.md#primitives3d-counterbore-hole) | `CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)` | Create a cylindrical head recess above the drill. |
| [CountersinkHole](modeling.md#primitives3d-countersink-hole) | `CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)` | Create a conical head recess above the drill. |
| [Cylinder](modeling.md#primitives3d-cylinder) | `Cylinder(*, d=None, r=None, h, axis=Axis.Z, anchor=Anchor.CENTER, name=None)` | Create an oriented cylindrical solid with a selectable origin. |
| [Hole](modeling.md#primitives3d-hole) | `Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)` | Create a simple blind or through-all hole. |
| [at](modeling.md#primitives3d-hole-at) | `hole.at(x, y, z)` | Place a hole at an absolute surface entry. |
| [Composition](modeling.md#primitives3d-hole-compose) | `a + b` | Compose two placed holes into an ordered, reusable drilling intent. |
| [copy](modeling.md#primitives3d-hole-copy) | `placed_hole.copy()` | Copy the complete ordered drilling intent with independent operation identities. |
| [move](modeling.md#primitives3d-hole-move) | `placed_hole.move(x=0, y=0, z=0)` | Translate all entry points relatively without changing drill directions. |
| [on](modeling.md#primitives3d-hole-on) | `hole.on(target, *, x=0, y=0)` | Place a native hole on an actual planar face. |
| [at](modeling.md#primitives3d-hole-placed-at) | `placed_hole.at(x, y, z)` | Place the first entry at an absolute owner-coordinate point. |
| [rotate](modeling.md#primitives3d-hole-rotate) | `placed_hole.rotate(axis=None, angle=None, *, x=None, y=None, z=None)` | Rotate all entries and drill directions about the first entry in XYZ order. |
| [OvalTube](modeling.md#primitives3d-oval-tube) | `OvalTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a native elliptical hollow section. |
| [RectTube](modeling.md#primitives3d-rect-tube) | `RectTube(width, depth, wall, h, *, anchor=Anchor.CENTER)` | Create a native rectangular hollow section. |
| [Sphere](modeling.md#primitives3d-sphere) | `Sphere(radius=None, *, r=None, d=None, anchor=Anchor.CENTER, name=None)` | Create a spherical solid with a selectable origin. |
| [TaperedBox](modeling.md#primitives3d-tapered-box) | `TaperedBox(length, width, height, *, from_z, inset, anchor=Anchor.CENTER, name=None)` | Create a straight rectangular base and inward drafted top. |
| [ThreadedHole](modeling.md#primitives3d-threaded-hole) | `ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)` | Create a native tapped hole; cosmetic unless modeled. |
| [Torus](modeling.md#primitives3d-torus) | `Torus(*, major, minor, anchor=Anchor.CENTER, name=None)` | Create a native torus with a selectable origin. |
| [Tube](modeling.md#primitives3d-tube) | `Tube(*, d, wall, h, axis=Axis.Z, anchor=Anchor.CENTER)` | Create a native round hollow section. |

## Sketch

| Operation | Syntax | Description |
| --- | --- | --- |
| [chain](modeling.md#sketch-chain) | `sketch.chain(*, start)` | Start an open connected sketch chain. |
| [finish](modeling.md#sketch-chain-finish) | `chain.finish()` | Complete the open connected chain. |
| [line_to](modeling.md#sketch-chain-line-to) | `chain.line_to(end)` | Append a connected straight segment. |
| [tangent_arc_to](modeling.md#sketch-chain-tangent-arc-to) | `chain.tangent_arc_to(end)` | Append a tangent arc after a line. |
| [circular_pattern](modeling.md#sketch-circular-pattern) | `sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)` | Create an associative circular sketch pattern. |
| [exclude](modeling.md#sketch-exclude) | `grid.exclude(indices)` | Select the complement of initial grid positions. |
| [line](modeling.md#sketch-line) | `sketch.line(*, start, end)` | Create a finished straight open sketch line. |
| [linear_pattern](modeling.md#sketch-linear-pattern) | `sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False)` | Create an associative row of sketch geometry. |
| [mirror](modeling.md#sketch-mirror) | `sketch.mirror(source, axis)` | Mirror sketch curves with native symmetry constraints. |
| [rectangular_pattern](modeling.md#sketch-rectangular-pattern) | `sketch.rectangular_pattern(source, *, count, spacing, alignment='start', reversed=False, suppress=None)` | Create an associative rectangular sketch pattern. |
| [select](modeling.md#sketch-select) | `grid.select(indices)` | Select initial grid positions. |
| [Sketch](modeling.md#sketch-sketch) | `Sketch(name='Sketch', plane=Plane.XY, *, offset=0, origin=None, rotation=None)` | Collect ordered 2D geometry on a plane, datum or native face. |

## Components

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](modeling.md#components-align-component) | `component.align(target, child)` | Align parallel occurrence datums without a joint. |
| [align](modeling.md#components-align-occurrence) | `occurrence.align(target, child)` | Align parallel occurrence datums without a joint. |
| [Assembly](modeling.md#components-assembly) | `Assembly(name, *, occurrence_name=None)` | Author a named assembly of independent component occurrences. |
| [assembly](modeling.md#components-assembly-decorator) | `assembly(cls=None, *, name=None)` | Declare a reusable named assembly factory. |
| [at](modeling.md#components-at-component) | `component.at(x=0, y=0, z=0, *, rotation=None)` | Set the absolute origin; preserve orientation unless explicitly supplied. |
| [at](modeling.md#components-at-occurrence) | `occurrence.at(x=0, y=0, z=0, *, rotation=None)` | Set the absolute origin; preserve orientation unless explicitly supplied. |
| [attach](modeling.md#components-attach-component) | `component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [attach](modeling.md#components-attach-occurrence) | `occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')` | Attach to a stationary sibling with a persistent revolute joint. |
| [child](modeling.md#components-child-component) | `component.child(name)` | Select one direct child occurrence by semantic name. |
| [child](modeling.md#components-child-occurrence) | `occurrence.child(name)` | Select one direct child occurrence by semantic name. |
| [child](modeling.md#components-child-reference) | `child_reference.child(name)` | Select one direct child occurrence by semantic name. |
| [Component](modeling.md#components-component) | `Component(name, *, occurrence_name=None, material=None, appearance=None)` | Author independent solids in a named component. |
| [Composition](modeling.md#components-compose) | `a + b` | Compose independent sibling occurrences without a Boolean or joint. |
| [configure](modeling.md#components-configure) | `component.configure(*, active, columns, rows, drives=None)` | Attach native configurations to the completed final component. |
| [copy](modeling.md#components-copy) | `component.copy(*, name=None)` | Create a linked occurrence of the same definition. |
| [copy](modeling.md#components-copy-occurrence) | `occurrence.copy(*, name=None)` | Create a linked occurrence of the same definition. |
| [datum](modeling.md#components-datum-child) | `child.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [datum](modeling.md#components-datum-component) | `component.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [datum](modeling.md#components-datum-occurrence) | `occurrence.datum(anchor, *, body=None)` | Select a cardinal datum on one exact final body. |
| [component](modeling.md#components-decorator) | `component(cls=None, *, name=None)` | Declare a class as a component factory. |
| [DrawingDimension](modeling.md#components-drawing-dimension) | `DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Construct an immutable drawing dimension presentation value. |
| [faces](modeling.md#components-drawing-faces) | `DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Declare a native associative faces dimension from model-space picks. |
| [linear](modeling.md#components-drawing-linear) | `DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Declare a native associative linear dimension from model-space picks. |
| [DrawingNote](modeling.md#components-drawing-note) | `DrawingNote(content, at, cap_mm=3.5, align='left')` | Construct an immutable drawing note presentation value. |
| [radial](modeling.md#components-drawing-radial) | `DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)` | Declare a native associative radial dimension from model-space picks. |
| [DrawingRevision](modeling.md#components-drawing-revision) | `DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)` | Construct an immutable drawing revision presentation value. |
| [DrawingView](modeling.md#components-drawing-view) | `DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)` | Construct an immutable drawing view presentation value. |
| [feature](modeling.md#components-feature-component) | `component.feature(name)` | Resolve one exact named cut in the component definition. |
| [feature](modeling.md#components-feature-occurrence) | `occurrence.feature(name)` | Resolve one exact named cut in the component definition. |
| [feature](modeling.md#components-feature-reference) | `child_reference.feature(name)` | Resolve one exact named cut in the component definition. |
| [Material](modeling.md#components-material) | `Material(name, *, density_g_cm3, color=None)` | Create an immutable physical material definition. |
| [move](modeling.md#components-move-component) | `component.move(x=0, y=0, z=0)` | Translate the same occurrence in parent axes, in mm. |
| [move](modeling.md#components-move-occurrence) | `occurrence.move(x=0, y=0, z=0)` | Translate the same occurrence in parent axes, in mm. |
| [on](modeling.md#components-on-component) | `component.on(target, *, x=0, y=0, child=None)` | Mate a local bottom datum geometrically without a joint. |
| [on](modeling.md#components-on-occurrence) | `occurrence.on(target, *, x=0, y=0, child=None)` | Mate a local bottom datum geometrically without a joint. |
| [rotate](modeling.md#components-rotate-component) | `component.rotate(axis, angle) / component.rotate(*, x=0, y=0, z=0)` | Rotate about its own origin in parent X, Y, Z order, in degrees. |
| [rotate](modeling.md#components-rotate-occurrence) | `occurrence.rotate(axis, angle) / occurrence.rotate(*, x=0, y=0, z=0)` | Rotate about its own origin in parent X, Y, Z order, in degrees. |
| [set](modeling.md#components-set) | `component.set(**changes)` | Change existing parameters after native construction. |
| [show_assembled](modeling.md#components-show-assembled) | `assembly.show_assembled()` | Select assembled presentation without removing named view definitions. |
| [show_exploded](modeling.md#components-show-exploded) | `assembly.show_exploded(name)` | Select one declared view as the final displayed presentation. Physical assembly placements are unchanged. |
| [with_appearance](modeling.md#components-with-appearance) | `component.with_appearance(color)` | Assign an explicit display color default independently of material. |
| [with_drawing](modeling.md#components-with-drawing) | `component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)` | Declare a drawing on a completed final occurrence. Execute geometry first, then explicitly create the sheet using Forge.create_drawings(model). |
| [with_exploded_view](modeling.md#components-with-exploded-view) | `assembly.with_exploded_view(name, *, scale=None, moves=None)` | Declare a native presentation view on the final assembly. Compose and copy before declaring views. Explicit moves are absolute world-space displacements relative to physical positions, not replacement transforms. Select the view-bearing assembly as model. Shared nested occurrence targets are ambiguous and rejected. |
| [with_material](modeling.md#components-with-material) | `component.with_material(material)` | Assign the physical material default for directly owned final bodies. |

## Features

| Operation | Syntax | Description |
| --- | --- | --- |
| [Boss](modeling.md#features-boss) | `Boss(*, d, h, hole_d=None, direction=None)` | Create a native screw boss. |
| [chamfer](modeling.md#features-chamfer) | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with native equal or unequal setbacks. |
| [contour_flange](modeling.md#features-contour-flange) | `contour.contour_flange(*, distance, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet', flip=False, reverse=False)` | Create a native sheet contour flange. |
| [extrude](modeling.md#features-extrude) | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [extrude](modeling.md#features-extrude-sketch) | `sketch.extrude(distance=None, *, through_all=False, dir=None, name=None, profiles=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [feature](modeling.md#features-feature) | `feature(name, *, suppressed=False)` | Explicitly name one authored cut in the body history. |
| [fillet](modeling.md#features-fillet) | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a native exact constant radius. |
| [flange](modeling.md#features-flange) | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add native edge flanges to existing sheet material. |
| [fold](modeling.md#features-fold) | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Fold existing sheet material along a straight line. |
| [hem](modeling.md#features-hem) | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold native sheet edges back through 180 degrees. |
| [Lip](modeling.md#features-lip) | `Lip(*, width, height)` | Create a native shell rim lip. |
| [Loft](modeling.md#features-loft) | `Loft(sections, *, name=None)` | Connect two completed closed sketch sections with one native solid loft. |
| [path_flange](modeling.md#features-path-flange) | `shape.path_flange(*, edge, path, radius=None)` | Add a native flange along a completed straight-segment path. |
| [perforate](modeling.md#features-perforate) | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Add native sheet manufacturing perforation metadata. |
| [at](modeling.md#features-plastic-at) | `plasticfeature.at(x, y, z)` | Place a plastic feature on its receiver. |
| [on](modeling.md#features-plastic-on) | `plasticfeature.on(target, *, x=0, y=0)` | Place a native Boss on the exact shell inner bottom. |
| [Rest](modeling.md#features-rest) | `Rest(*, width, height, length=None, along=None, direction=None)` | Create a native support pad. |
| [revolve](modeling.md#features-revolve) | `sketch.revolve(*, axis, angle=360, sym=False, name=None)` | Revolve one closed sketch profile around a coplanar axis. |
| [circular_pattern](modeling.md#features-shape-circular-pattern) | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)` | Create a native circular body or feature pattern. |
| [linear_pattern](modeling.md#features-shape-linear-pattern) | `shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)` | Create a native linear body or feature pattern. |
| [path_pattern](modeling.md#features-shape-path-pattern) | `shape.path_pattern(source=None, *, path, count, spacing, feature=None)` | Create native copies along an authored contour sketch. |
| [rectangular_pattern](modeling.md#features-shape-rectangular-pattern) | `shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)` | Create a native rectangular body or feature pattern. |
| [sheet_metal](modeling.md#features-sheet-metal) | `sketch.sheet_metal(*, thickness, bend_radius, k_factor=0.5, rule_name='Forge Sheet')` | Create native sheet material from one closed blank. |
| [shell](modeling.md#features-shell) | `shape.shell(thickness, *, open=Faces.TOP)` | Create an inward shell with exact selected open faces. |
| [SnapFit](modeling.md#features-snap-fit) | `SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)` | Create a native cantilever snap fit. |

## Transformations

| Operation | Syntax | Description |
| --- | --- | --- |
| [align](modeling.md#transformations-align) | `shape.align(target, child)` | Make two parallel datum planes coincide. |
| [at](modeling.md#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [attach](modeling.md#transformations-attach) | `shape.attach(target, child)` | Mate two object-owned reference frames. |
| [mirror](modeling.md#transformations-mirror) | `shape.mirror(plane)` | Reflect a shape across a named plane. |
| [move](modeling.md#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [move](modeling.md#transformations-move2d) | `entity.move(x=0, y=0)` | Move a planar value or an entity inside its owning sketch. |
| [on](modeling.md#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the local bottom on a target datum. |
| [rotate](modeling.md#transformations-rotate) | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body around its authored origin in degrees. |

## Body operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [configure](modeling.md#body-configure) | `shape.configure(*, active, columns, rows, drives=None)` | Attach native editable configurations to a final body. |
| [copy](modeling.md#body-copy) | `shape.copy(*, name=None)` | Create an independent native copy without rebuilding the source. |
| [face](modeling.md#body-face) | `shape.face(selector)` | Select an actual planar cardinal or shell-relative surface. |
| [feature_suppress_when](modeling.md#body-feature-suppress-when) | `shape.feature_suppress_when(source, parameter, *, below)` | Automatically suppress an applied cut below an input threshold. |
| [name](modeling.md#body-name) | `shape.name` | Read the authored name without consulting a backend. |
| [rename](modeling.md#body-rename) | `shape.rename(name)` | Change the authored and native body name. |
| [segments](modeling.md#body-segments) | `shape.segments` | Read authored named segments without a backend. |
| [set](modeling.md#body-set) | `shape.set(**changes)` | Change existing parameters after native construction. |
| [vertices](modeling.md#body-vertices) | `shape.vertices` | Read authored named vertices without a backend. |
| [with_appearance](modeling.md#body-with-appearance) | `shape.with_appearance(color)` | Set an independent final-body display color. |
| [with_material](modeling.md#body-with-material) | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to the final body. |

## Booleans

| Operation | Syntax | Description |
| --- | --- | --- |
| [Addition](modeling.md#booleans-add) | `a + b` | Join solid shapes or apply a placed native feature. |
| [Cut](modeling.md#booleans-cut) | `a - b` | Subtract the right solid shape from the left shape. |
| [Cut 2D](modeling.md#booleans-cut2d) | `a - b` | Remove the right planar material from the left. |
| [Intersect](modeling.md#booleans-intersect) | `a & b` | Keep only the geometry shared by both shapes. |
| [Intersect 2D](modeling.md#booleans-intersect2d) | `a & b` | Retain the planar material shared by both operands. |
| [Union](modeling.md#booleans-union) | `a \| b` | Combine shapes into a single geometry. |
| [Union 2D](modeling.md#booleans-union2d) | `a + b / a \| b` | Combine both planar material areas. A contained circle does not create a hole. |

## Parameters

| Operation | Syntax | Description |
| --- | --- | --- |
| [half](modeling.md#parameters-half) | `half(value)` | Return half without flattening a dependency. |
| [midpoint](modeling.md#parameters-midpoint) | `midpoint(a, b)` | Return the arithmetic mean of two scalars. |
| [num](modeling.md#parameters-num) | `num(value)` | Read the current numeric value explicitly. |
| [Parameter](modeling.md#parameters-parameter) | `Parameter(name, value, *, unit=None)` | Declare an explicit named scalar. |

## CADMath

| Operation | Syntax | Description |
| --- | --- | --- |
| [cadmath.abs](modeling.md#cadmath-abs) | `cadmath.abs(value)` | Return the magnitude, preserving the dimensional role. |
| [cadmath.atan](modeling.md#cadmath-atan) | `cadmath.atan(value)` | Return the inverse tangent of a unitless value in degrees. |
| [cadmath.floor](modeling.md#cadmath-floor) | `cadmath.floor(value)` | Round a unitless value down to an integer. |
| [cadmath.max](modeling.md#cadmath-max) | `cadmath.max(*values)` | Return the largest of at least two compatible values. |
| [cadmath.min](modeling.md#cadmath-min) | `cadmath.min(*values)` | Return the smallest of at least two compatible values. |
| [cadmath.round](modeling.md#cadmath-round) | `cadmath.round(value)` | Round a unitless value to the nearest integer, with ties away from zero. |
| [cadmath.sqrt](modeling.md#cadmath-sqrt) | `cadmath.sqrt(value)` | Return the square root of a unitless value. |

## Geometry

| Type | Usage |
| --- | --- |
| [Anchor](modeling.md#geometry-anchor) | `Anchor.CENTER` |
| [AnchorFrame](modeling.md#geometry-anchorframe) | `AnchorFrame(origin: XYZ, z: XYZ, x: XYZ)` |
| [Axis](modeling.md#geometry-axis) | `Axis.X` |
| [AxisLine](modeling.md#geometry-axisline) | `AxisLine(direction: Axis | Vector, origin: tuple[Scalar, Scalar, Scalar])` |
| [Direction](modeling.md#geometry-direction) | `Direction.POSITIVE` |
| [Edges](modeling.md#geometry-edges) | `Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)` |
| [Faces](modeling.md#geometry-faces) | `Faces.TOP` |
| [Plane](modeling.md#geometry-plane) | `Plane.XY` |
| [Reference](modeling.md#geometry-reference) | `Reference(owner: ShapeIR, name: Literal['origin', 'center', 'top', 'bottom', 'left', 'right', 'front', 'back'], is_extrusion_datum: bool)` |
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
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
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
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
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

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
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

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
```

**with_appearance**

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_appearance("#FF8000")
```

**Technical plate drawing**

```python
from cbpf import (
    Box,
    Component,
    DrawingDimension,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    Parameter,
    num,
)

width_mm = Parameter("width_mm", 80)

with Component("SamplePlate") as model:
    Box(width_mm, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate",
    scale="1:1",
    views={
        "front": DrawingView(at=(65, 110)),
        "top": DrawingView(at=(65, 165)),
        "right": DrawingView(at=(140, 110)),
        "iso": DrawingView(at=(220, 150), visual_style="shaded"),
    },
    notes=(DrawingNote("All dimensions in mm", (20, 25)),),
    revision=DrawingRevision(revision="A", hidden=True),
    dimensions=(
        DrawingDimension.faces(
            "front",
            (-num(width_mm) / 2, 0, 0),
            (num(width_mm) / 2, 0, 0),
            direction="horizontal",
        ),
    ),
)
```

**Three linked cubes with automatic and manual views**

```python
from cbpf import Box, Component

with Component("Cube") as first:
    Box(10, 10, 10)
second = first.copy(name="Second").at(x=30)
third = first.copy(name="Third").at(x=60)
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
assembly.show_assembled()
model = assembly.show_exploded("Manual")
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

**circular_pattern**

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

**linear_pattern**

```python
from cbpf import Box, Cylinder

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
plate = plate - cutter
plate = plate.linear_pattern(cutter, count=4, spacing=30)
```

**path_pattern**

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
seed = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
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
from cbpf import Box, Cylinder

plate = Box(60, 40, 10)
pin = Cylinder(d=8, h=20)
model = plate + pin.on(plate.top, x=10, y=5)
```

**rotate**

```python
from cbpf import Box

model = Box(60, 40, 10).move(x=100).rotate(z=90)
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
