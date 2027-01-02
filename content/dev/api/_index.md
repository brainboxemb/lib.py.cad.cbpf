---
title: "API Reference"
---

Find constructors, functions and methods by modeling task.

[Complete operation index](#modeling-api) [Cheatsheet](../cheatsheet/)

## Categories

{{< forge-api-categories >}}

{{< forge-api-category >}}

### Create geometry

Create solid and planar geometry or draw a sketch.

- [Primitives 2D](primitives2d/)
- [Primitives 3D](primitives3d/)
- [Sketch](sketch/)

{{< /forge-api-category >}}

{{< forge-api-category >}}

### Work with existing geometry

Position, modify, combine and repeat geometry.

- [Shape3D](shape3d/)
- [Shape2D](shape2d/)
- [Transformations](transformations/)
- [Features](features/)
- [Booleans](booleans/)

{{< /forge-api-category >}}

{{< forge-api-category >}}

### Model specialized parts

Sheet metal and plastic features.

- [Sheet Metal](sheet-metal/)
- [Plastic](plastic/)

{{< /forge-api-category >}}

{{< forge-api-category >}}

### Assemble and present

Components, joints, drawings and material properties.

- [Component](components/)
- [Drawing](drawings/)
- [Material](materials/)

{{< /forge-api-category >}}

{{< forge-api-category >}}

### Supporting values and elements

Dimensions, math, reference geometry and path elements.

- [Parameters](parameters/)
- [CADMath](cadmath/)
- [Geometry](geometry/)
- [Path elements](path-elements/)

{{< /forge-api-category >}}

{{< /forge-api-categories >}}

## Complete operation index {#modeling-api}

Step: **step0198** · Qualification: **passed**

Source revision: `8655ec500f89c4fd953978e3e43c6bcc6365856c`

{{< forge-anchor "forge-api-reference-marker" "" >}}


Use this index for exact operations. Constructors and functions are standalone calls; methods and properties belong to their receiver.


### Primitives 2D

- {{< forge-anchor "primitives2d-circle" "" >}} [Circle2D](primitives2d/#primitives2d-circle) — Constructor
- {{< forge-anchor "primitives2d-ellipse" "" >}} [Ellipse2D](primitives2d/#primitives2d-ellipse) — Constructor
- {{< forge-anchor "primitives2d-path" "" >}} [Path2D](primitives2d/#primitives2d-path) — Constructor
- {{< forge-anchor "primitives2d-polygon" "" >}} [Polygon2D](primitives2d/#primitives2d-polygon) — Constructor
- {{< forge-anchor "primitives2d-rectangle" "" >}} [Rectangle2D](primitives2d/#primitives2d-rectangle) — Constructor
- {{< forge-anchor "primitives2d-regular-polygon" "" >}} [RegularPolygon2D](primitives2d/#primitives2d-regular-polygon) — Constructor
- {{< forge-anchor "primitives2d-rounded-rectangle" "" >}} [RoundedRectangle2D](primitives2d/#primitives2d-rounded-rectangle) — Constructor
- {{< forge-anchor "primitives2d-slot-arc-center" "" >}} [SlotArcCenter2D](primitives2d/#primitives2d-slot-arc-center) — Constructor
- {{< forge-anchor "primitives2d-slot-arc-three-point" "" >}} [SlotArcThreePoint2D](primitives2d/#primitives2d-slot-arc-three-point) — Constructor
- {{< forge-anchor "primitives2d-slot-center-point" "" >}} [SlotCenterPoint2D](primitives2d/#primitives2d-slot-center-point) — Constructor
- {{< forge-anchor "primitives2d-slot-center-to-center" "" >}} [SlotCenterToCenter2D](primitives2d/#primitives2d-slot-center-to-center) — Constructor
- {{< forge-anchor "primitives2d-slot-overall" "" >}} [SlotOverall2D](primitives2d/#primitives2d-slot-overall) — Constructor
- {{< forge-anchor "primitives2d-text" "" >}} [Text2D](primitives2d/#primitives2d-text) — Constructor

### Path elements

- {{< forge-anchor "primitives2d-arc-by" "" >}} [ArcBy](path-elements/#primitives2d-arc-by) — Path element
- {{< forge-anchor "primitives2d-arc-to" "" >}} [ArcTo](path-elements/#primitives2d-arc-to) — Path element
- {{< forge-anchor "primitives2d-close" "" >}} [Close](path-elements/#primitives2d-close) — Path element
- {{< forge-anchor "primitives2d-down" "" >}} [Down](path-elements/#primitives2d-down) — Path element
- {{< forge-anchor "primitives2d-left" "" >}} [Left](path-elements/#primitives2d-left) — Path element
- {{< forge-anchor "primitives2d-line-by" "" >}} [LineBy](path-elements/#primitives2d-line-by) — Path element
- {{< forge-anchor "primitives2d-line-to" "" >}} [LineTo](path-elements/#primitives2d-line-to) — Path element
- {{< forge-anchor "primitives2d-right" "" >}} [Right](path-elements/#primitives2d-right) — Path element
- {{< forge-anchor "primitives2d-start" "" >}} [Start](path-elements/#primitives2d-start) — Path element
- {{< forge-anchor "primitives2d-up" "" >}} [Up](path-elements/#primitives2d-up) — Path element

### Shape2D

- {{< forge-anchor "shape2d-copy" "" >}} [Path2D.copy](shape2d/#shape2d-copy) — Method
- {{< forge-anchor "shape2d-mirror" "" >}} [Path2D.mirror](shape2d/#shape2d-mirror) — Method

### Shape2D / Named Geometry

- {{< forge-anchor "shape2d-named-geometry-segments" "" >}} [Path2D.segments](shape2d/named-geometry/#shape2d-named-geometry-segments) — Property
- {{< forge-anchor "shape2d-named-geometry-vertices" "" >}} [Path2D.vertices](shape2d/named-geometry/#shape2d-named-geometry-vertices) — Property

### Primitives 3D — Standalone calls

- {{< forge-anchor "primitives3d-box" "" >}} [Box](primitives3d/#primitives3d-box) — Constructor
- {{< forge-anchor "primitives3d-cone" "" >}} [Cone](primitives3d/#primitives3d-cone) — Constructor
- {{< forge-anchor "primitives3d-counterbore-hole" "" >}} [CounterboreHole](primitives3d/#primitives3d-counterbore-hole) — Constructor
- {{< forge-anchor "primitives3d-countersink-hole" "" >}} [CountersinkHole](primitives3d/#primitives3d-countersink-hole) — Constructor
- {{< forge-anchor "primitives3d-cylinder" "" >}} [Cylinder](primitives3d/#primitives3d-cylinder) — Constructor
- {{< forge-anchor "primitives3d-hole" "" >}} [Hole](primitives3d/#primitives3d-hole) — Constructor
- {{< forge-anchor "primitives3d-oval-tube" "" >}} [OvalTube](primitives3d/#primitives3d-oval-tube) — Function
- {{< forge-anchor "primitives3d-rect-tube" "" >}} [RectTube](primitives3d/#primitives3d-rect-tube) — Function
- {{< forge-anchor "primitives3d-sphere" "" >}} [Sphere](primitives3d/#primitives3d-sphere) — Constructor
- {{< forge-anchor "primitives3d-tapered-box" "" >}} [TaperedBox](primitives3d/#primitives3d-tapered-box) — Function
- {{< forge-anchor "primitives3d-threaded-hole" "" >}} [ThreadedHole](primitives3d/#primitives3d-threaded-hole) — Constructor
- {{< forge-anchor "primitives3d-torus" "" >}} [Torus](primitives3d/#primitives3d-torus) — Constructor
- {{< forge-anchor "primitives3d-tube" "" >}} [Tube](primitives3d/#primitives3d-tube) — Function

### Primitives 3D — Methods and operators

- {{< forge-anchor "primitives3d-hole-at" "" >}} [Hole.at](primitives3d/#primitives3d-hole-at) — Method
- {{< forge-anchor "primitives3d-hole-compose" "" >}} [Composition](primitives3d/#primitives3d-hole-compose) — Operator
- {{< forge-anchor "primitives3d-hole-copy" "" >}} [PlacedHole.copy](primitives3d/#primitives3d-hole-copy) — Method
- {{< forge-anchor "primitives3d-hole-move" "" >}} [PlacedHole.move](primitives3d/#primitives3d-hole-move) — Method
- {{< forge-anchor "primitives3d-hole-on" "" >}} [Hole.on](primitives3d/#primitives3d-hole-on) — Method
- {{< forge-anchor "primitives3d-hole-placed-at" "" >}} [PlacedHole.at](primitives3d/#primitives3d-hole-placed-at) — Method
- {{< forge-anchor "primitives3d-hole-rotate" "" >}} [PlacedHole.rotate](primitives3d/#primitives3d-hole-rotate) — Method

### Sketch — Standalone calls

- {{< forge-anchor "sketch-sketch" "" >}} [Sketch](sketch/#sketch-sketch) — Constructor

### Sketch — Methods and operators

- {{< forge-anchor "sketch-chain" "" >}} [Sketch.chain](sketch/#sketch-chain) — Method
- {{< forge-anchor "sketch-chain-finish" "" >}} [PathBuilder.finish](sketch/#sketch-chain-finish) — Method
- {{< forge-anchor "sketch-chain-line-to" "" >}} [PathBuilder.line_to](sketch/#sketch-chain-line-to) — Method
- {{< forge-anchor "sketch-chain-tangent-arc-to" "" >}} [PathBuilder.tangent_arc_to](sketch/#sketch-chain-tangent-arc-to) — Method
- {{< forge-anchor "sketch-circular-pattern" "" >}} [Sketch.circular_pattern](sketch/#sketch-circular-pattern) — Method
- {{< forge-anchor "sketch-exclude" "" >}} [OperationReference.exclude](sketch/#sketch-exclude) — Method
- {{< forge-anchor "sketch-line" "" >}} [Sketch.line](sketch/#sketch-line) — Method
- {{< forge-anchor "sketch-linear-pattern" "" >}} [Sketch.linear_pattern](sketch/#sketch-linear-pattern) — Method
- {{< forge-anchor "sketch-mirror" "" >}} [Sketch.mirror](sketch/#sketch-mirror) — Method
- {{< forge-anchor "sketch-rectangular-pattern" "" >}} [Sketch.rectangular_pattern](sketch/#sketch-rectangular-pattern) — Method
- {{< forge-anchor "sketch-select" "" >}} [OperationReference.select](sketch/#sketch-select) — Method

### Component — Standalone calls

- {{< forge-anchor "components-assembly" "" >}} [Assembly](components/#components-assembly) — Constructor
- {{< forge-anchor "components-assembly-decorator" "" >}} [assembly](components/#components-assembly-decorator) — Decorator
- {{< forge-anchor "components-component" "" >}} [Component](components/#components-component) — Constructor
- {{< forge-anchor "components-component-properties" "" >}} [ComponentProperties](components/#components-component-properties) — Constructor
- {{< forge-anchor "components-decorator" "" >}} [component](components/#components-decorator) — Decorator

### Component — Methods and operators

- {{< forge-anchor "components-align-component" "" >}} [Component.align](components/#components-align-component) — Method
- {{< forge-anchor "components-align-occurrence" "" >}} [Occurrence.align](components/#components-align-occurrence) — Method
- {{< forge-anchor "components-at-component" "" >}} [Component.at](components/#components-at-component) — Method
- {{< forge-anchor "components-at-occurrence" "" >}} [Occurrence.at](components/#components-at-occurrence) — Method
- {{< forge-anchor "components-attach-component" "" >}} [Component.attach](components/#components-attach-component) — Method
- {{< forge-anchor "components-attach-occurrence" "" >}} [Occurrence.attach](components/#components-attach-occurrence) — Method
- {{< forge-anchor "components-child-component" "" >}} [Component.child](components/#components-child-component) — Method
- {{< forge-anchor "components-child-occurrence" "" >}} [Occurrence.child](components/#components-child-occurrence) — Method
- {{< forge-anchor "components-child-reference" "" >}} [ChildReference.child](components/#components-child-reference) — Method
- {{< forge-anchor "components-compose" "" >}} [Composition](components/#components-compose) — Operator
- {{< forge-anchor "components-configure" "" >}} [Component.configure](components/#components-configure) — Method
- {{< forge-anchor "components-copy" "" >}} [Component.copy](components/#components-copy) — Method
- {{< forge-anchor "components-copy-occurrence" "" >}} [Occurrence.copy](components/#components-copy-occurrence) — Method
- {{< forge-anchor "components-datum-child" "" >}} [ChildReference.datum](components/#components-datum-child) — Method
- {{< forge-anchor "components-datum-component" "" >}} [Component.datum](components/#components-datum-component) — Method
- {{< forge-anchor "components-datum-occurrence" "" >}} [Occurrence.datum](components/#components-datum-occurrence) — Method
- {{< forge-anchor "components-feature-component" "" >}} [Component.feature](components/#components-feature-component) — Method
- {{< forge-anchor "components-feature-occurrence" "" >}} [Occurrence.feature](components/#components-feature-occurrence) — Method
- {{< forge-anchor "components-feature-reference" "" >}} [ChildReference.feature](components/#components-feature-reference) — Method
- {{< forge-anchor "components-linear-pattern-component" "" >}} [Component.linear_pattern](components/#components-linear-pattern-component) — Method
- {{< forge-anchor "components-move-component" "" >}} [Component.move](components/#components-move-component) — Method
- {{< forge-anchor "components-move-occurrence" "" >}} [Occurrence.move](components/#components-move-occurrence) — Method
- {{< forge-anchor "components-on-component" "" >}} [Component.on](components/#components-on-component) — Method
- {{< forge-anchor "components-on-occurrence" "" >}} [Occurrence.on](components/#components-on-occurrence) — Method
- {{< forge-anchor "components-rotate-component" "" >}} [Component.rotate](components/#components-rotate-component) — Method
- {{< forge-anchor "components-rotate-occurrence" "" >}} [Occurrence.rotate](components/#components-rotate-occurrence) — Method
- {{< forge-anchor "components-set" "" >}} [Component.set](components/#components-set) — Method
- {{< forge-anchor "components-show-assembled" "" >}} [Assembly.show_assembled](components/#components-show-assembled) — Method
- {{< forge-anchor "components-show-exploded" "" >}} [Assembly.show_exploded](components/#components-show-exploded) — Method
- {{< forge-anchor "components-with-appearance" "" >}} [Component.with_appearance](components/#components-with-appearance) — Method
- {{< forge-anchor "components-with-exploded-view" "" >}} [Assembly.with_exploded_view](components/#components-with-exploded-view) — Method

### Drawing — Standalone calls

- {{< forge-anchor "components-drawing-dimension" "" >}} [DrawingDimension](drawings/#components-drawing-dimension) — Constructor
- {{< forge-anchor "components-drawing-note" "" >}} [DrawingNote](drawings/#components-drawing-note) — Constructor
- {{< forge-anchor "components-drawing-revision" "" >}} [DrawingRevision](drawings/#components-drawing-revision) — Constructor
- {{< forge-anchor "components-drawing-view" "" >}} [DrawingView](drawings/#components-drawing-view) — Constructor

### Drawing — Methods and operators

- {{< forge-anchor "components-drawing-faces" "" >}} [DrawingDimension.faces](drawings/#components-drawing-faces) — Method
- {{< forge-anchor "components-drawing-linear" "" >}} [DrawingDimension.linear](drawings/#components-drawing-linear) — Method
- {{< forge-anchor "components-drawing-radial" "" >}} [DrawingDimension.radial](drawings/#components-drawing-radial) — Method
- {{< forge-anchor "components-with-drawing" "" >}} [Component.with_drawing](drawings/#components-with-drawing) — Method

### Material — Standalone calls

- {{< forge-anchor "components-material" "" >}} [Material](materials/#components-material) — Function

### Material — Methods and operators

- {{< forge-anchor "components-with-material" "" >}} [Component.with_material](materials/#components-with-material) — Method
- {{< forge-anchor "shape3d-with-material" "" >}} [Shape3D.with_material](materials/#shape3d-with-material) — Method

### Features — Standalone calls

- {{< forge-anchor "features-coil" "" >}} [Coil](features/#features-coil) — Function
- {{< forge-anchor "features-feature" "" >}} [feature](features/#features-feature) — Function
- {{< forge-anchor "features-loft" "" >}} [Loft](features/#features-loft) — Function

### Features — Methods and operators

- {{< forge-anchor "features-chamfer" "" >}} [Shape3D.chamfer](features/#features-chamfer) — Method
- {{< forge-anchor "features-draft" "" >}} [Shape3D.draft](features/#features-draft) — Method
- {{< forge-anchor "features-extrude" "" >}} [Shape2D.extrude](features/#features-extrude) — Method
- {{< forge-anchor "features-extrude-sketch" "" >}} [Sketch.extrude](features/#features-extrude-sketch) — Method
- {{< forge-anchor "features-fillet" "" >}} [Shape3D.fillet](features/#features-fillet) — Method
- {{< forge-anchor "features-pipe" "" >}} [Sketch.pipe](features/#features-pipe) — Method
- {{< forge-anchor "features-revolve" "" >}} [Sketch.revolve](features/#features-revolve) — Method
- {{< forge-anchor "features-section_coil" "" >}} [Sketch.coil](features/#features-section_coil) — Method
- {{< forge-anchor "features-shape-circular-pattern" "" >}} [Shape3D.circular_pattern](features/#features-shape-circular-pattern) — Method
- {{< forge-anchor "features-shape-linear-pattern" "" >}} [Shape3D.linear_pattern](features/#features-shape-linear-pattern) — Method
- {{< forge-anchor "features-shape-path-pattern" "" >}} [Shape3D.path_pattern](features/#features-shape-path-pattern) — Method
- {{< forge-anchor "features-shape-rectangular-pattern" "" >}} [Shape3D.rectangular_pattern](features/#features-shape-rectangular-pattern) — Method
- {{< forge-anchor "features-shell" "" >}} [Shape3D.shell](features/#features-shell) — Method
- {{< forge-anchor "features-sweep" "" >}} [Sketch.sweep](features/#features-sweep) — Method

### Sheet Metal

- {{< forge-anchor "features-contour-flange" "" >}} [Path2D.contour_flange](sheet-metal/#features-contour-flange) — Method
- {{< forge-anchor "features-flange" "" >}} [Shape3D.flange](sheet-metal/#features-flange) — Method
- {{< forge-anchor "features-fold" "" >}} [Shape3D.fold](sheet-metal/#features-fold) — Method
- {{< forge-anchor "features-hem" "" >}} [Shape3D.hem](sheet-metal/#features-hem) — Method
- {{< forge-anchor "features-path-flange" "" >}} [Shape3D.path_flange](sheet-metal/#features-path-flange) — Method
- {{< forge-anchor "features-perforate" "" >}} [Shape3D.perforate](sheet-metal/#features-perforate) — Method
- {{< forge-anchor "features-sheet-metal" "" >}} [Sketch.sheet_metal](sheet-metal/#features-sheet-metal) — Method

### Plastic — Standalone calls

- {{< forge-anchor "features-boss" "" >}} [Boss](plastic/#features-boss) — Function
- {{< forge-anchor "features-lip" "" >}} [Lip](plastic/#features-lip) — Function
- {{< forge-anchor "features-rest" "" >}} [Rest](plastic/#features-rest) — Function
- {{< forge-anchor "features-snap-fit" "" >}} [SnapFit](plastic/#features-snap-fit) — Function

### Plastic — Methods and operators

- {{< forge-anchor "features-plastic-at" "" >}} [PlasticFeature.at](plastic/#features-plastic-at) — Method
- {{< forge-anchor "features-plastic-on" "" >}} [PlasticFeature.on](plastic/#features-plastic-on) — Method

### Transformations

- {{< forge-anchor "transformations-align" "" >}} [Shape3D.align](transformations/#transformations-align) — Method
- {{< forge-anchor "transformations-at" "" >}} [Shape3D.at](transformations/#transformations-at) — Method
- {{< forge-anchor "transformations-attach" "" >}} [Shape3D.attach](transformations/#transformations-attach) — Method
- {{< forge-anchor "transformations-construction-plane-move" "" >}} [ConstructionPlane.move](transformations/#transformations-construction-plane-move) — Method
- {{< forge-anchor "transformations-construction-plane-rotate" "" >}} [ConstructionPlane.rotate](transformations/#transformations-construction-plane-rotate) — Method
- {{< forge-anchor "transformations-mirror" "" >}} [Shape3D.mirror](transformations/#transformations-mirror) — Method
- {{< forge-anchor "transformations-move" "" >}} [Shape3D.move](transformations/#transformations-move) — Method
- {{< forge-anchor "transformations-move2d" "" >}} [Shape2D.move](transformations/#transformations-move2d) — Method
- {{< forge-anchor "transformations-on" "" >}} [Shape3D.on](transformations/#transformations-on) — Method
- {{< forge-anchor "transformations-plane-move" "" >}} [Plane.move](transformations/#transformations-plane-move) — Method
- {{< forge-anchor "transformations-plane-rotate" "" >}} [Plane.rotate](transformations/#transformations-plane-rotate) — Method
- {{< forge-anchor "transformations-rotate" "" >}} [Shape3D.rotate](transformations/#transformations-rotate) — Method
- {{< forge-anchor "transformations-scale" "" >}} [Shape3D.scale](transformations/#transformations-scale) — Method
- {{< forge-anchor "transformations-split" "" >}} [Shape3D.split](transformations/#transformations-split) — Method

### Shape3D

- {{< forge-anchor "shape3d-configure" "" >}} [Shape3D.configure](shape3d/#shape3d-configure) — Method
- {{< forge-anchor "shape3d-copy" "" >}} [Shape3D.copy](shape3d/#shape3d-copy) — Method
- {{< forge-anchor "shape3d-face" "" >}} [Shape3D.face](shape3d/#shape3d-face) — Method
- {{< forge-anchor "shape3d-feature-suppress-when" "" >}} [Shape3D.feature_suppress_when](shape3d/#shape3d-feature-suppress-when) — Method
- {{< forge-anchor "shape3d-name" "" >}} [Shape3D.name](shape3d/#shape3d-name) — Property
- {{< forge-anchor "shape3d-rename" "" >}} [Shape3D.rename](shape3d/#shape3d-rename) — Method
- {{< forge-anchor "shape3d-segments" "" >}} [Shape3D.segments](shape3d/#shape3d-segments) — Property
- {{< forge-anchor "shape3d-set" "" >}} [Shape3D.set](shape3d/#shape3d-set) — Method
- {{< forge-anchor "shape3d-vertices" "" >}} [Shape3D.vertices](shape3d/#shape3d-vertices) — Property
- {{< forge-anchor "shape3d-with-appearance" "" >}} [Shape3D.with_appearance](shape3d/#shape3d-with-appearance) — Method

### Booleans — Standalone calls

- {{< forge-anchor "booleans-joint_cut" "" >}} [cut](booleans/#booleans-joint_cut) — Function

### Booleans — Methods and operators

- {{< forge-anchor "booleans-add" "" >}} [Addition](booleans/#booleans-add) — Operator
- {{< forge-anchor "booleans-cut" "" >}} [Cut](booleans/#booleans-cut) — Operator
- {{< forge-anchor "booleans-cut2d" "" >}} [Cut 2D](booleans/#booleans-cut2d) — Operator
- {{< forge-anchor "booleans-intersect" "" >}} [Intersect](booleans/#booleans-intersect) — Operator
- {{< forge-anchor "booleans-intersect2d" "" >}} [Intersect 2D](booleans/#booleans-intersect2d) — Operator
- {{< forge-anchor "booleans-union" "" >}} [Union](booleans/#booleans-union) — Operator
- {{< forge-anchor "booleans-union2d" "" >}} [Union 2D](booleans/#booleans-union2d) — Operator

### Parameters

- {{< forge-anchor "parameters-compensation" "" >}} [Compensation](parameters/#parameters-compensation) — Constructor
- {{< forge-anchor "parameters-grow" "" >}} [grow](parameters/#parameters-grow) — Function
- {{< forge-anchor "parameters-half" "" >}} [half](parameters/#parameters-half) — Function
- {{< forge-anchor "parameters-midpoint" "" >}} [midpoint](parameters/#parameters-midpoint) — Function
- {{< forge-anchor "parameters-num" "" >}} [num](parameters/#parameters-num) — Function
- {{< forge-anchor "parameters-parameter" "" >}} [Parameter](parameters/#parameters-parameter) — Constructor
- {{< forge-anchor "parameters-shrink" "" >}} [shrink](parameters/#parameters-shrink) — Function

### CADMath

- {{< forge-anchor "cadmath-abs" "" >}} [cadmath.abs](cadmath/#cadmath-abs) — Function
- {{< forge-anchor "cadmath-atan" "" >}} [cadmath.atan](cadmath/#cadmath-atan) — Function
- {{< forge-anchor "cadmath-floor" "" >}} [cadmath.floor](cadmath/#cadmath-floor) — Function
- {{< forge-anchor "cadmath-max" "" >}} [cadmath.max](cadmath/#cadmath-max) — Function
- {{< forge-anchor "cadmath-min" "" >}} [cadmath.min](cadmath/#cadmath-min) — Function
- {{< forge-anchor "cadmath-round" "" >}} [cadmath.round](cadmath/#cadmath-round) — Function
- {{< forge-anchor "cadmath-sqrt" "" >}} [cadmath.sqrt](cadmath/#cadmath-sqrt) — Function

### Geometry

- {{< forge-anchor "geometry-anchor" "" >}} [Anchor](geometry/anchor/#geometry-anchor)
- {{< forge-anchor "geometry-anchorframe" "" >}} [AnchorFrame](geometry/anchorframe/#geometry-anchorframe)
- {{< forge-anchor "geometry-axis" "" >}} [Axis](geometry/axis/#geometry-axis)
- {{< forge-anchor "geometry-axisline" "" >}} [AxisLine](geometry/axisline/#geometry-axisline)
- {{< forge-anchor "geometry-constructionplane" "" >}} [ConstructionPlane](geometry/constructionplane/#geometry-constructionplane)
- {{< forge-anchor "geometry-direction" "" >}} [Direction](geometry/direction/#geometry-direction)
- {{< forge-anchor "geometry-edges" "" >}} [Edges](geometry/edges/#geometry-edges)
- {{< forge-anchor "geometry-faces" "" >}} [Faces](geometry/faces/#geometry-faces)
- {{< forge-anchor "geometry-keep" "" >}} [Keep](geometry/keep/#geometry-keep)
- {{< forge-anchor "geometry-plane" "" >}} [Plane](geometry/plane/#geometry-plane)
- {{< forge-anchor "geometry-reference" "" >}} [Reference](geometry/reference/#geometry-reference)
- {{< forge-anchor "geometry-scalepivot" "" >}} [ScalePivot](geometry/scalepivot/#geometry-scalepivot)
- {{< forge-anchor "geometry-toobject" "" >}} [ToObject](geometry/toobject/#geometry-toobject)
- {{< forge-anchor "geometry-vector" "" >}} [Vector](geometry/vector/#geometry-vector)
