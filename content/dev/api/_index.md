---
title: "API Reference"
---

## Categories

- [Shape](shape/)
- [Primitives 2D](primitives2d/)
- [Shape 2D](shape2d/)
- [Primitives 3D](primitives3d/)
- [Sketch](sketch/)
- [Components](components/)
- [Features](features/)
- [Sheet Metal](sheet-metal/)
- [Plastic](plastic/)
- [Transformations](transformations/)
- [Body operations](body/)
- [Booleans](booleans/)
- [Parameters](parameters/)
- [CADMath](cadmath/)
- [Geometry](geometry/)

## Operations {#modeling-api}

Snapshot: **step0124**

Qualified source: `be7e40e2573c721c8b01c52f374de479cc5ca1d0`

Qualification: **passed (stale)**



### Primitives 2D

- {{< forge-anchor "primitives2d-arc-by" "" >}} [ArcBy](primitives2d/#primitives2d-arc-by)
- {{< forge-anchor "primitives2d-arc-to" "" >}} [ArcTo](primitives2d/#primitives2d-arc-to)
- {{< forge-anchor "primitives2d-circle" "" >}} [Circle2D](primitives2d/#primitives2d-circle)
- {{< forge-anchor "primitives2d-close" "" >}} [Close](primitives2d/#primitives2d-close)
- {{< forge-anchor "primitives2d-down" "" >}} [Down](primitives2d/#primitives2d-down)
- {{< forge-anchor "primitives2d-ellipse" "" >}} [Ellipse2D](primitives2d/#primitives2d-ellipse)
- {{< forge-anchor "primitives2d-left" "" >}} [Left](primitives2d/#primitives2d-left)
- {{< forge-anchor "primitives2d-line-by" "" >}} [LineBy](primitives2d/#primitives2d-line-by)
- {{< forge-anchor "primitives2d-line-to" "" >}} [LineTo](primitives2d/#primitives2d-line-to)
- {{< forge-anchor "primitives2d-path" "" >}} [Path2D](primitives2d/#primitives2d-path)
- {{< forge-anchor "primitives2d-polygon" "" >}} [Polygon2D](primitives2d/#primitives2d-polygon)
- {{< forge-anchor "primitives2d-rectangle" "" >}} [Rectangle2D](primitives2d/#primitives2d-rectangle)
- {{< forge-anchor "primitives2d-regular-polygon" "" >}} [RegularPolygon2D](primitives2d/#primitives2d-regular-polygon)
- {{< forge-anchor "primitives2d-right" "" >}} [Right](primitives2d/#primitives2d-right)
- {{< forge-anchor "primitives2d-rounded-rectangle" "" >}} [RoundedRectangle2D](primitives2d/#primitives2d-rounded-rectangle)
- {{< forge-anchor "primitives2d-slot-arc-center" "" >}} [SlotArcCenter2D](primitives2d/#primitives2d-slot-arc-center)
- {{< forge-anchor "primitives2d-slot-arc-three-point" "" >}} [SlotArcThreePoint2D](primitives2d/#primitives2d-slot-arc-three-point)
- {{< forge-anchor "primitives2d-slot-center-point" "" >}} [SlotCenterPoint2D](primitives2d/#primitives2d-slot-center-point)
- {{< forge-anchor "primitives2d-slot-center-to-center" "" >}} [SlotCenterToCenter2D](primitives2d/#primitives2d-slot-center-to-center)
- {{< forge-anchor "primitives2d-slot-overall" "" >}} [SlotOverall2D](primitives2d/#primitives2d-slot-overall)
- {{< forge-anchor "primitives2d-start" "" >}} [Start](primitives2d/#primitives2d-start)
- {{< forge-anchor "primitives2d-text" "" >}} [Text2D](primitives2d/#primitives2d-text)
- {{< forge-anchor "primitives2d-up" "" >}} [Up](primitives2d/#primitives2d-up)

### Shape 2D

- {{< forge-anchor "shape2d-copy" "" >}} [copy](shape2d/#shape2d-copy)
- {{< forge-anchor "shape2d-mirror" "" >}} [mirror](shape2d/#shape2d-mirror)

### Shape 2D / Named Geometry

- {{< forge-anchor "shape2d-named-geometry-segments" "" >}} [segments](shape2d/named-geometry/#shape2d-named-geometry-segments)
- {{< forge-anchor "shape2d-named-geometry-vertices" "" >}} [vertices](shape2d/named-geometry/#shape2d-named-geometry-vertices)

### Primitives 3D

- {{< forge-anchor "primitives3d-box" "" >}} [Box](primitives3d/#primitives3d-box)
- {{< forge-anchor "primitives3d-cone" "" >}} [Cone](primitives3d/#primitives3d-cone)
- {{< forge-anchor "primitives3d-counterbore-hole" "" >}} [CounterboreHole](primitives3d/#primitives3d-counterbore-hole)
- {{< forge-anchor "primitives3d-countersink-hole" "" >}} [CountersinkHole](primitives3d/#primitives3d-countersink-hole)
- {{< forge-anchor "primitives3d-cylinder" "" >}} [Cylinder](primitives3d/#primitives3d-cylinder)
- {{< forge-anchor "primitives3d-hole" "" >}} [Hole](primitives3d/#primitives3d-hole)
- {{< forge-anchor "primitives3d-hole-at" "" >}} [at](primitives3d/#primitives3d-hole-at)
- {{< forge-anchor "primitives3d-hole-compose" "" >}} [Composition](primitives3d/#primitives3d-hole-compose)
- {{< forge-anchor "primitives3d-hole-copy" "" >}} [copy](primitives3d/#primitives3d-hole-copy)
- {{< forge-anchor "primitives3d-hole-move" "" >}} [move](primitives3d/#primitives3d-hole-move)
- {{< forge-anchor "primitives3d-hole-on" "" >}} [on](primitives3d/#primitives3d-hole-on)
- {{< forge-anchor "primitives3d-hole-placed-at" "" >}} [at](primitives3d/#primitives3d-hole-placed-at)
- {{< forge-anchor "primitives3d-hole-rotate" "" >}} [rotate](primitives3d/#primitives3d-hole-rotate)
- {{< forge-anchor "primitives3d-oval-tube" "" >}} [OvalTube](primitives3d/#primitives3d-oval-tube)
- {{< forge-anchor "primitives3d-rect-tube" "" >}} [RectTube](primitives3d/#primitives3d-rect-tube)
- {{< forge-anchor "primitives3d-sphere" "" >}} [Sphere](primitives3d/#primitives3d-sphere)
- {{< forge-anchor "primitives3d-tapered-box" "" >}} [TaperedBox](primitives3d/#primitives3d-tapered-box)
- {{< forge-anchor "primitives3d-threaded-hole" "" >}} [ThreadedHole](primitives3d/#primitives3d-threaded-hole)
- {{< forge-anchor "primitives3d-torus" "" >}} [Torus](primitives3d/#primitives3d-torus)
- {{< forge-anchor "primitives3d-tube" "" >}} [Tube](primitives3d/#primitives3d-tube)

### Sketch

- {{< forge-anchor "sketch-chain" "" >}} [chain](sketch/#sketch-chain)
- {{< forge-anchor "sketch-chain-finish" "" >}} [finish](sketch/#sketch-chain-finish)
- {{< forge-anchor "sketch-chain-line-to" "" >}} [line_to](sketch/#sketch-chain-line-to)
- {{< forge-anchor "sketch-chain-tangent-arc-to" "" >}} [tangent_arc_to](sketch/#sketch-chain-tangent-arc-to)
- {{< forge-anchor "sketch-circular-pattern" "" >}} [circular_pattern](sketch/#sketch-circular-pattern)
- {{< forge-anchor "sketch-exclude" "" >}} [exclude](sketch/#sketch-exclude)
- {{< forge-anchor "sketch-line" "" >}} [line](sketch/#sketch-line)
- {{< forge-anchor "sketch-linear-pattern" "" >}} [linear_pattern](sketch/#sketch-linear-pattern)
- {{< forge-anchor "sketch-mirror" "" >}} [mirror](sketch/#sketch-mirror)
- {{< forge-anchor "sketch-rectangular-pattern" "" >}} [rectangular_pattern](sketch/#sketch-rectangular-pattern)
- {{< forge-anchor "sketch-select" "" >}} [select](sketch/#sketch-select)
- {{< forge-anchor "sketch-sketch" "" >}} [Sketch](sketch/#sketch-sketch)

### Components

- {{< forge-anchor "components-align-component" "" >}} [align](components/#components-align-component)
- {{< forge-anchor "components-align-occurrence" "" >}} [align](components/#components-align-occurrence)
- {{< forge-anchor "components-assembly" "" >}} [Assembly](components/#components-assembly)
- {{< forge-anchor "components-assembly-decorator" "" >}} [assembly](components/#components-assembly-decorator)
- {{< forge-anchor "components-at-component" "" >}} [at](components/#components-at-component)
- {{< forge-anchor "components-at-occurrence" "" >}} [at](components/#components-at-occurrence)
- {{< forge-anchor "components-attach-component" "" >}} [attach](components/#components-attach-component)
- {{< forge-anchor "components-attach-occurrence" "" >}} [attach](components/#components-attach-occurrence)
- {{< forge-anchor "components-child-component" "" >}} [child](components/#components-child-component)
- {{< forge-anchor "components-child-occurrence" "" >}} [child](components/#components-child-occurrence)
- {{< forge-anchor "components-child-reference" "" >}} [child](components/#components-child-reference)
- {{< forge-anchor "components-component" "" >}} [Component](components/#components-component)
- {{< forge-anchor "components-compose" "" >}} [Composition](components/#components-compose)
- {{< forge-anchor "components-configure" "" >}} [configure](components/#components-configure)
- {{< forge-anchor "components-copy" "" >}} [copy](components/#components-copy)
- {{< forge-anchor "components-copy-occurrence" "" >}} [copy](components/#components-copy-occurrence)
- {{< forge-anchor "components-datum-child" "" >}} [datum](components/#components-datum-child)
- {{< forge-anchor "components-datum-component" "" >}} [datum](components/#components-datum-component)
- {{< forge-anchor "components-datum-occurrence" "" >}} [datum](components/#components-datum-occurrence)
- {{< forge-anchor "components-decorator" "" >}} [component](components/#components-decorator)
- {{< forge-anchor "components-drawing-dimension" "" >}} [DrawingDimension](components/#components-drawing-dimension)
- {{< forge-anchor "components-drawing-faces" "" >}} [faces](components/#components-drawing-faces)
- {{< forge-anchor "components-drawing-linear" "" >}} [linear](components/#components-drawing-linear)
- {{< forge-anchor "components-drawing-note" "" >}} [DrawingNote](components/#components-drawing-note)
- {{< forge-anchor "components-drawing-radial" "" >}} [radial](components/#components-drawing-radial)
- {{< forge-anchor "components-drawing-revision" "" >}} [DrawingRevision](components/#components-drawing-revision)
- {{< forge-anchor "components-drawing-view" "" >}} [DrawingView](components/#components-drawing-view)
- {{< forge-anchor "components-feature-component" "" >}} [feature](components/#components-feature-component)
- {{< forge-anchor "components-feature-occurrence" "" >}} [feature](components/#components-feature-occurrence)
- {{< forge-anchor "components-feature-reference" "" >}} [feature](components/#components-feature-reference)
- {{< forge-anchor "components-material" "" >}} [Material](components/#components-material)
- {{< forge-anchor "components-move-component" "" >}} [move](components/#components-move-component)
- {{< forge-anchor "components-move-occurrence" "" >}} [move](components/#components-move-occurrence)
- {{< forge-anchor "components-on-component" "" >}} [on](components/#components-on-component)
- {{< forge-anchor "components-on-occurrence" "" >}} [on](components/#components-on-occurrence)
- {{< forge-anchor "components-rotate-component" "" >}} [rotate](components/#components-rotate-component)
- {{< forge-anchor "components-rotate-occurrence" "" >}} [rotate](components/#components-rotate-occurrence)
- {{< forge-anchor "components-set" "" >}} [set](components/#components-set)
- {{< forge-anchor "components-show-assembled" "" >}} [show_assembled](components/#components-show-assembled)
- {{< forge-anchor "components-show-exploded" "" >}} [show_exploded](components/#components-show-exploded)
- {{< forge-anchor "components-with-appearance" "" >}} [with_appearance](components/#components-with-appearance)
- {{< forge-anchor "components-with-drawing" "" >}} [with_drawing](components/#components-with-drawing)
- {{< forge-anchor "components-with-exploded-view" "" >}} [with_exploded_view](components/#components-with-exploded-view)
- {{< forge-anchor "components-with-material" "" >}} [with_material](components/#components-with-material)

### Features

- {{< forge-anchor "features-chamfer" "" >}} [chamfer](features/#features-chamfer)
- {{< forge-anchor "features-extrude" "" >}} [extrude](features/#features-extrude)
- {{< forge-anchor "features-extrude-sketch" "" >}} [extrude](features/#features-extrude-sketch)
- {{< forge-anchor "features-feature" "" >}} [feature](features/#features-feature)
- {{< forge-anchor "features-fillet" "" >}} [fillet](features/#features-fillet)
- {{< forge-anchor "features-loft" "" >}} [Loft](features/#features-loft)
- {{< forge-anchor "features-revolve" "" >}} [revolve](features/#features-revolve)
- {{< forge-anchor "features-shape-circular-pattern" "" >}} [circular_pattern](features/#features-shape-circular-pattern)
- {{< forge-anchor "features-shape-linear-pattern" "" >}} [linear_pattern](features/#features-shape-linear-pattern)
- {{< forge-anchor "features-shape-path-pattern" "" >}} [path_pattern](features/#features-shape-path-pattern)
- {{< forge-anchor "features-shape-rectangular-pattern" "" >}} [rectangular_pattern](features/#features-shape-rectangular-pattern)
- {{< forge-anchor "features-shell" "" >}} [shell](features/#features-shell)

### Sheet Metal

- {{< forge-anchor "features-contour-flange" "" >}} [contour_flange](sheet-metal/#features-contour-flange)
- {{< forge-anchor "features-flange" "" >}} [flange](sheet-metal/#features-flange)
- {{< forge-anchor "features-fold" "" >}} [fold](sheet-metal/#features-fold)
- {{< forge-anchor "features-hem" "" >}} [hem](sheet-metal/#features-hem)
- {{< forge-anchor "features-path-flange" "" >}} [path_flange](sheet-metal/#features-path-flange)
- {{< forge-anchor "features-perforate" "" >}} [perforate](sheet-metal/#features-perforate)
- {{< forge-anchor "features-sheet-metal" "" >}} [sheet_metal](sheet-metal/#features-sheet-metal)

### Plastic

- {{< forge-anchor "features-boss" "" >}} [Boss](plastic/#features-boss)
- {{< forge-anchor "features-lip" "" >}} [Lip](plastic/#features-lip)
- {{< forge-anchor "features-plastic-at" "" >}} [at](plastic/#features-plastic-at)
- {{< forge-anchor "features-plastic-on" "" >}} [on](plastic/#features-plastic-on)
- {{< forge-anchor "features-rest" "" >}} [Rest](plastic/#features-rest)
- {{< forge-anchor "features-snap-fit" "" >}} [SnapFit](plastic/#features-snap-fit)

### Transformations

- {{< forge-anchor "transformations-align" "" >}} [align](transformations/#transformations-align)
- {{< forge-anchor "transformations-at" "" >}} [at](transformations/#transformations-at)
- {{< forge-anchor "transformations-attach" "" >}} [attach](transformations/#transformations-attach)
- {{< forge-anchor "transformations-mirror" "" >}} [mirror](transformations/#transformations-mirror)
- {{< forge-anchor "transformations-move" "" >}} [move](transformations/#transformations-move)
- {{< forge-anchor "transformations-move2d" "" >}} [move](transformations/#transformations-move2d)
- {{< forge-anchor "transformations-on" "" >}} [on](transformations/#transformations-on)
- {{< forge-anchor "transformations-rotate" "" >}} [rotate](transformations/#transformations-rotate)

### Body operations

- {{< forge-anchor "body-configure" "" >}} [configure](body/#body-configure)
- {{< forge-anchor "body-copy" "" >}} [copy](body/#body-copy)
- {{< forge-anchor "body-face" "" >}} [face](body/#body-face)
- {{< forge-anchor "body-feature-suppress-when" "" >}} [feature_suppress_when](body/#body-feature-suppress-when)
- {{< forge-anchor "body-name" "" >}} [name](body/#body-name)
- {{< forge-anchor "body-rename" "" >}} [rename](body/#body-rename)
- {{< forge-anchor "body-segments" "" >}} [segments](body/#body-segments)
- {{< forge-anchor "body-set" "" >}} [set](body/#body-set)
- {{< forge-anchor "body-vertices" "" >}} [vertices](body/#body-vertices)
- {{< forge-anchor "body-with-appearance" "" >}} [with_appearance](body/#body-with-appearance)
- {{< forge-anchor "body-with-material" "" >}} [with_material](body/#body-with-material)

### Booleans

- {{< forge-anchor "booleans-add" "" >}} [Addition](booleans/#booleans-add)
- {{< forge-anchor "booleans-cut" "" >}} [Cut](booleans/#booleans-cut)
- {{< forge-anchor "booleans-cut2d" "" >}} [Cut 2D](booleans/#booleans-cut2d)
- {{< forge-anchor "booleans-intersect" "" >}} [Intersect](booleans/#booleans-intersect)
- {{< forge-anchor "booleans-intersect2d" "" >}} [Intersect 2D](booleans/#booleans-intersect2d)
- {{< forge-anchor "booleans-union" "" >}} [Union](booleans/#booleans-union)
- {{< forge-anchor "booleans-union2d" "" >}} [Union 2D](booleans/#booleans-union2d)

### Parameters

- {{< forge-anchor "parameters-half" "" >}} [half](parameters/#parameters-half)
- {{< forge-anchor "parameters-midpoint" "" >}} [midpoint](parameters/#parameters-midpoint)
- {{< forge-anchor "parameters-num" "" >}} [num](parameters/#parameters-num)
- {{< forge-anchor "parameters-parameter" "" >}} [Parameter](parameters/#parameters-parameter)

### CADMath

- {{< forge-anchor "cadmath-abs" "" >}} [cadmath.abs](cadmath/#cadmath-abs)
- {{< forge-anchor "cadmath-atan" "" >}} [cadmath.atan](cadmath/#cadmath-atan)
- {{< forge-anchor "cadmath-floor" "" >}} [cadmath.floor](cadmath/#cadmath-floor)
- {{< forge-anchor "cadmath-max" "" >}} [cadmath.max](cadmath/#cadmath-max)
- {{< forge-anchor "cadmath-min" "" >}} [cadmath.min](cadmath/#cadmath-min)
- {{< forge-anchor "cadmath-round" "" >}} [cadmath.round](cadmath/#cadmath-round)
- {{< forge-anchor "cadmath-sqrt" "" >}} [cadmath.sqrt](cadmath/#cadmath-sqrt)

### Geometry

- {{< forge-anchor "geometry-anchor" "" >}} [Anchor](geometry/anchor/#geometry-anchor)
- {{< forge-anchor "geometry-anchorframe" "" >}} [AnchorFrame](geometry/anchorframe/#geometry-anchorframe)
- {{< forge-anchor "geometry-axis" "" >}} [Axis](geometry/axis/#geometry-axis)
- {{< forge-anchor "geometry-axisline" "" >}} [AxisLine](geometry/axisline/#geometry-axisline)
- {{< forge-anchor "geometry-direction" "" >}} [Direction](geometry/direction/#geometry-direction)
- {{< forge-anchor "geometry-edges" "" >}} [Edges](geometry/edges/#geometry-edges)
- {{< forge-anchor "geometry-faces" "" >}} [Faces](geometry/faces/#geometry-faces)
- {{< forge-anchor "geometry-plane" "" >}} [Plane](geometry/plane/#geometry-plane)
- {{< forge-anchor "geometry-reference" "" >}} [Reference](geometry/reference/#geometry-reference)
- {{< forge-anchor "geometry-vector" "" >}} [Vector](geometry/vector/#geometry-vector)
