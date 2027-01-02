# API concepts

## Geometric values: `cbpf.Anchor`

Choose a point on a body's bounding box as its local origin. Along each axis, select the minimum, midpoint or maximum coordinate. These combinations identify the center, face centers, edge midpoints and corners of the bounding box.

For example, Anchor.BOTTOM places the origin at the center of the bottom face. Anchor.FRONT_BOTTOM_LEFT places it at the minimum X, Y and Z coordinates. The bounding-box point need not lie on a curved surface.

When a primitive is resized using parameters, its selected point remains fixed if the placement is unchanged. For relationships between two bodies, use their named references instead.


Backend execution: not present.

## Geometric values: `cbpf.AnchorFrame`

Define a fixed attachment coordinate system in a component. Origin specifies its position in millimeters. The Z vector defines the axis of rotation; the X vector fixes the angular orientation around that axis.

Supply finite numeric XYZ tuples. X and Z must be perpendicular unit vectors. Y is determined from Z cross X to form a right-handed coordinate system. For example, z=(1, 0, 0) defines a hinge axis along the component's X direction.


Backend execution: not present.

## Primitives 2D: `cbpf.ArcBy`

Draw an exact circular arc through relative coordinates.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Primitives 2D: `cbpf.ArcTo`

Draw an exact circular arc through absolute coordinates.

Backend execution: observed.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_absolute/ir.json)

Stub execution: not verified.

[Execution trace](../examples/path_absolute/execution.json)
[Geometry verification](../examples/path_absolute/verification.json)

## Components: `cbpf.Assembly`

Own named subassembly members, or select siblings with addition.

An unnamed sum is a document selection, not another native occurrence.
Use an explicit named Assembly scope or @assembly for group placement.

Backend execution: observed.

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    other = board.copy(name="Second")
    other.at(x=80)
```

[IR evidence](../examples/assembly_context/ir.json)

[Execution trace](../examples/assembly_context/execution.json)
[Geometry verification](../examples/assembly_context/verification.json)

## Geometric values: `cbpf.Axis`

Select one of the positive Cartesian directions in the coordinate system of the operation. Axis.X, Axis.Y and Axis.Z are unit directions.

Use a leading minus sign, such as -Axis.Z, to obtain a Vector pointing in the opposite direction. This is valid for operations accepting Vector. Operations accepting only Axis require one of the three positive directions.


Backend execution: not present.

## Geometric values: `cbpf.AxisLine`

Define an infinite straight line by a point and a direction in the owning coordinate system. Use Axis or a fixed nonzero Vector for the direction. The origin is a tuple of three coordinates in millimeters and may contain parameter expressions.

For example, AxisLine(Axis.X, origin=(0, 0, 5)) runs parallel to X through the point (0, 0, 5). It is not limited to the length of a body or sketch.


Backend execution: not present.

## Geometric values: `cbpf.BACK`

Alias for Anchor.BACK.

Backend execution: not present.

## Geometric values: `cbpf.BOTTOM`

Alias for Anchor.BOTTOM.

Backend execution: not present.

## Features: `cbpf.Boss`

Create a screw boss to be placed on a receiving surface.

Backend execution: not present.

## Primitives 3D: `cbpf.Box`

A rectangular solid intent, centered by default.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: observed.

```python
from cbpf import Box

model = Box(60, 40, 10)
```

[IR evidence](../examples/single_box/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_single_box/execution.json)

[Execution trace](../examples/single_box/execution.json)
[Geometry verification](../examples/single_box/verification.json)

## Components: `cbpf.ChildReference`

Read-only semantic occurrence path; no native handles or mutation.

Backend execution: not present.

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

[IR evidence](../examples/nested_components/ir.json)

## Primitives 2D: `cbpf.Circle2D`

Create one centered circle, optionally in an active sketch.

Backend execution: not present.

## Primitives 2D: `cbpf.Close`

Close the path with a straight segment if necessary.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Features: `cbpf.Coil`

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

Backend execution: observed.

```python
from cbpf import Coil

model = Coil(d=40, section_d=2, pitch=8, turns=3)
```

[IR evidence](../examples/profile_coil/ir.json)

[Execution trace](../examples/profile_coil/execution.json)
[Geometry verification](../examples/profile_coil/verification.json)

## Parameters: `cbpf.Compensation`

Immutable signed correction per affected side, in canonical mm.

Backend execution: observed.

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

[IR evidence](../examples/dimensional_compensation/ir.json)

[Execution trace](../examples/dimensional_compensation/execution.json)
[Geometry verification](../examples/dimensional_compensation/verification.json)

## Components: `cbpf.Component`

Own independently authored solid shapes, not a Boolean shape.

Backend execution: observed.

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

[IR evidence](../examples/component_context/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_component_context/execution.json)

[Execution trace](../examples/component_context/execution.json)
[Geometry verification](../examples/component_context/verification.json)

## Components: `cbpf.ComponentProperties`

Group physical material, explicit look and opt-in scalar compensation.

Backend execution: observed.

```python
from cbpf import Box, Compensation, ComponentProperties, Material, component, shrink


@component
class Pin:
    diameter_mm = 10
    properties = ComponentProperties()

    def build(self):
        return Box(shrink(self.diameter_mm, self.properties.compensation), 6, 4)


PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
PrintedPin = Pin.with_properties(PRINT)
model = PrintedPin()
```

[IR evidence](../examples/component_properties/ir.json)

[Execution trace](../examples/component_properties/execution.json)
[Geometry verification](../examples/component_properties/verification.json)

## Primitives 3D: `cbpf.Cone`

A cone or frustum centered on its oriented bounds by default.

Backend execution: observed.

```python
from cbpf import Cone

Cone(d=40, h=30, top_d=20)
```

[IR evidence](../examples/cone/ir.json)

[Execution trace](../examples/cone/execution.json)
[Geometry verification](../examples/cone/verification.json)

## Geometric values: `cbpf.ConstructionPlane`

Define a reusable plane by translating or rotating one of the standard planes. Create it using Plane.move or Plane.rotate.

**Translation.** Move offsets are measured in millimeters along the owning coordinate system's X, Y and Z axes, not along the rotated plane axes. Successive translations are added.

**Rotation.** Angles are in degrees. Each rotate call applies X, then Y, then Z rotation about the plane's own origin. Successive calls retain their order.

Coordinates and angles may contain parameter expressions. Each call returns a new plane without changing the original, so the same plane definition can be reused for sketches and supported body operations.


Backend execution: not present.

## Features: `cbpf.CounterboreHole`

Describe a drilled hole with a larger cylindrical head recess.

Backend execution: observed.

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

[IR evidence](../examples/hole_counterbore/ir.json)

[Execution trace](../examples/hole_counterbore/execution.json)
[Geometry verification](../examples/hole_counterbore/verification.json)

## Features: `cbpf.CountersinkHole`

Describe a drilled hole with a conical head recess.

Backend execution: observed.

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

[IR evidence](../examples/hole_countersink/ir.json)

[Execution trace](../examples/hole_countersink/execution.json)
[Geometry verification](../examples/hole_countersink/verification.json)

## Primitives 3D: `cbpf.Cylinder`

A cylinder centered by default, with an oriented bounds anchor.

Backend execution: observed.

```python
from cbpf import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

[IR evidence](../examples/cylinder_diagonal/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_cylinder_diagonal/execution.json)

[Execution trace](../examples/cylinder_diagonal/execution.json)
[Geometry verification](../examples/cylinder_diagonal/verification.json)

## Geometric values: `cbpf.Direction`

Choose the direction of an extrusion relative to the normal of its sketch plane. POSITIVE follows that normal; NEGATIVE extends in the opposite direction. BOTH divides the specified total thickness equally between the two sides.

For example, a 40 mm extrusion with Direction.BOTH extends 20 mm on each side of the sketch.


Backend execution: not present.

## Primitives 2D: `cbpf.Down`

Draw a relative line down along a sketch axis.

Backend execution: observed.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_absolute/ir.json)

Stub execution: not verified.

[Execution trace](../examples/path_absolute/execution.json)
[Geometry verification](../examples/path_absolute/verification.json)

## Components: `cbpf.DrawingDimension`

Associative native dimension selected by model-space picks.

Backend execution: observed.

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

[IR evidence](../examples/technical_drawing/ir.json)

[Execution trace](../examples/technical_drawing/execution.json)
[Geometry verification](../examples/technical_drawing/verification.json)

## Components: `cbpf.DrawingNote`

Native sheet note positioned in paper millimeters.

Backend execution: observed.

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

[IR evidence](../examples/technical_drawing/ir.json)

[Execution trace](../examples/technical_drawing/execution.json)
[Geometry verification](../examples/technical_drawing/verification.json)

## Components: `cbpf.DrawingRevision`

One native revision row, optionally hidden on the sheet.

Backend execution: observed.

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

[IR evidence](../examples/technical_drawing/ir.json)

[Execution trace](../examples/technical_drawing/execution.json)
[Geometry verification](../examples/technical_drawing/verification.json)

## Components: `cbpf.DrawingView`

Paper position, scale and display override for one standard view.

Backend execution: observed.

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

[IR evidence](../examples/technical_drawing/ir.json)

[Execution trace](../examples/technical_drawing/execution.json)
[Geometry verification](../examples/technical_drawing/verification.json)

## Geometric values: `cbpf.Edges`

Select edges for modeling operations such as fillet and chamfer. Use the constants and selection methods below rather than constructing the selection directly. The selection describes geometry rather than a SolidCraft edge index. Direction-based selections use the coordinate system of the owning component.

**Groups and directions.** Use VERTICAL, HORIZONTAL or ALL for groups of edges. Use parallel with an Axis or Vector to select straight edges parallel or antiparallel to that direction. Use from_faces to select the boundaries of specified planar faces.

**Named profile geometry.** Use from_vertices to select edges generated from the theoretical vertices of an extruded contour or complete revolution. For a full-turn named contour, from_vertices, between, at_start and at_end select surviving circular edges from off-axis vertices. Vertices on the axis, partial turns and extrusion-cap selectors on revolutions are unsupported. Use from_profile to select the edges generated by named segments at the extrusion ends. The sides argument selects both ends, top or bottom along the original sketch normal. Sheet flanges and hems require one explicit surface per named straight base segment.

**Original entities.** Store the sketch entity in a variable and use its profile property with from_profile to select surviving extrusion cap rims. Use between with two profile references, or with a profile reference and a named segment, to select their shared side boundary. These selectors use the original directly applied finite sketch extrusion, not a fixed edge index or coordinate. Existing named segment selection is unchanged. Generated sketch patterns and transformed or independent copied results are not supported.

**Adjacent geometry.** Use between, at_start and at_end for shared boundaries or directed segment endpoints. The examples below distinguish original profile segments, named operations, shell surfaces and joined bodies.

**Named cuts.** Name an applied through hole or direct face-attached sketch cut with feature and select its top rim using from_operation and Faces.TOP. A slot cut selects its two straight and two semicircular upper edges, not the lower rim or unrelated openings. The original rim can also be selected after a feature pattern if its exact geometry survives. Copies of the rim are not selected implicitly. For a directly applied sketch cut followed by its single-source feature mirror, pass include_repeated=True and explicit cardinal faces to select the original and mirrored entrance rims together. Only adjacent receiver faces qualify; blind floors and unrelated rims are excluded. Other repeat histories are rejected with this option.

**Combining selections.** Use + to combine supported selectors for one operation. An edge selected more than once is used only once. Fixed coordinate-point lists cannot be combined this way.

A selection must resolve to the intended surviving geometry. Missing names, removed geometry and ambiguous boundaries are rejected. The supported cases are shown below; the selectors do not identify arbitrary edges of all possible resulting shapes.


Backend execution: not present.

## Primitives 2D: `cbpf.Ellipse2D`

Create one centered exact ellipse.

Backend execution: observed.

```python
from cbpf import Ellipse2D

model = Ellipse2D(60, 30).extrude(10)
```

[IR evidence](../examples/ellipse2d/ir.json)

[Execution trace](../examples/ellipse2d/execution.json)
[Geometry verification](../examples/ellipse2d/verification.json)

## Geometric values: `cbpf.FRONT`

Alias for Anchor.FRONT.

Backend execution: not present.

## Geometric references: `cbpf.Face`

An unresolved native planar face on an exact authored Shape snapshot.

Backend execution: not verified.

```python
from cbpf import Box, Faces

plate = Box(60, 40, 10).move(x=20, y=5, z=3)
face = plate.face(Faces.TOP)
assert face.owner is plate.to_ir()
model = plate
```

[IR evidence](../examples/face_selection/ir.json)

## Geometric values: `cbpf.Faces`

Select a planar face by its outward direction, or identify a surface produced by a shell operation. The six standard directions refer to the coordinate system used by the operation.

After shelling, INNER identifies the inward-offset surface of an original face, OUTER identifies its surviving exterior surface, and RIM identifies the rim created where an original face was removed. These selectors refer to the original face, not just to the direction of the resulting surface.


Backend execution: not present.

## Features: `cbpf.Feature`

Context handle referring to one authored operation, not its body result.

Backend execution: observed.

```python
from cbpf import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

[IR evidence](../examples/shape_pattern_feature/ir.json)

[Execution trace](../examples/shape_pattern_feature/execution.json)
[Geometry verification](../examples/shape_pattern_feature/verification.json)

## Diagnostics: `cbpf.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present.

## Features: `cbpf.Hole`

Describe a drilled hole without creating an independent solid.

Backend execution: observed.

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

[IR evidence](../examples/hole_simple/ir.json)

[Execution trace](../examples/hole_simple/execution.json)
[Geometry verification](../examples/hole_simple/verification.json)

## Geometric values: `cbpf.Keep`

Select the material retained by an oriented plane partition. POSITIVE follows the plane normal; NEGATIVE retains the opposite half-space. BOTH retains the complete partition.


Backend execution: not present.

## Geometric values: `cbpf.LEFT`

Alias for Anchor.LEFT.

Backend execution: not present.

## Primitives 2D: `cbpf.Left`

Draw a relative line left along a sketch axis.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Primitives 2D: `cbpf.LineBy`

Draw a line by a relative XY displacement.

Backend execution: observed.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_absolute/ir.json)

Stub execution: not verified.

[Execution trace](../examples/path_absolute/execution.json)
[Geometry verification](../examples/path_absolute/verification.json)

## Primitives 2D: `cbpf.LineTo`

Draw a line to an absolute sketch-local point.

Backend execution: observed.

```python
from cbpf import ArcTo, Close, Down, LineBy, LineTo, Path2D, Start

profile = Path2D(
    [
        Start(0, 0),
        LineTo(40, 0),
        ArcTo(through=(50, 10), end=(40, 20)),
        LineBy(-40, 0),
        Down(20),
        Close(),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_absolute/ir.json)

Stub execution: not verified.

[Execution trace](../examples/path_absolute/execution.json)
[Geometry verification](../examples/path_absolute/verification.json)

## Features: `cbpf.Lip`

Create a lip to be placed on an actual shell rim.

Backend execution: not present.

## Features: `cbpf.Loft`

Connect two completed closed profiles with one solid loft.

Args:
    sections: Two standalone sketches on distinct parallel principal planes.
    name: Optional name of a standalone new body.

Returns:
    One Shape3D with ordered section dependencies, usable in a join or cut.

Backend execution: observed.

```python
from cbpf import Circle2D, Loft, Sketch

with Sketch("Foot") as foot:
    Circle2D(r=8)
with Sketch("Tip", offset=12) as tip:
    Circle2D(r=4)
model = Loft([foot, tip], name="Frustum")
```

[IR evidence](../examples/loft_frustum/ir.json)

[Execution trace](../examples/loft_frustum/execution.json)
[Geometry verification](../examples/loft_frustum/verification.json)

## Components: `cbpf.Material`

Create a reusable physical material definition.

Args:
    name: Design-owned material name.
    density_g_cm3: Positive density in grams per cubic centimeter.
    color: Optional opaque RGB default look.

Returns:
    An immutable neutral material value, not a CAD parameter.

Backend execution: observed.

```python
from cbpf import Box, Component, Material, Parameter

PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
WOOD = Material("Wood prototype", density_g_cm3=0.7, color="#B08040")
ALUMINUM = Material("Aluminum prototype", density_g_cm3=2.7, color="#AABBCC")
height_mm = Parameter("height_mm", 5)

with Component("Assembly") as model:
    with Component("Bracket") as bracket:
        Box(10, 10, height_mm, name="Default")
        Box(10, 10, 6, name="Metal").move(x=20).with_material(
            "Aluminum prototype", density_g_cm3=2.7, color="#AABBCC"
        )
        with Component("Child", material=WOOD):
            Box(10, 10, 8, name="Wood").move(x=30)
        Box(10, 10, 7, name="Colored").move(x=40).with_appearance("#FF8000")

    bracket.with_material(PETG).with_appearance("#202020")
    bracket.copy(name="Linked").at(x=100)

    with Component("Independent", material=ALUMINUM):
        Box(10, 10, 9, name="IndependentBody").move(x=200)

model.with_material(Material("Unused", density_g_cm3=1.0))
```

[IR evidence](../examples/component_presentation/ir.json)

[Execution trace](../examples/component_presentation/execution.json)
[Geometry verification](../examples/component_presentation/verification.json)

## Components: `cbpf.Occurrence`

A distinct placement of an existing component definition.

Backend execution: observed.

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

[IR evidence](../examples/linked_copy/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_linked_copy/execution.json)

[Execution trace](../examples/linked_copy/execution.json)
[Geometry verification](../examples/linked_copy/verification.json)

## Components: `cbpf.OccurrenceDatum`

A cardinal datum on one exact body in a semantic occurrence path.

Backend execution: observed.

```python
from cbpf import Anchor, Assembly, Box, Component

with Assembly("Fixture") as model:
    with Assembly("BaseGroup") as group:
        with Component("Base"):
            Box(60, 40, 10)
    with Component("Top") as top:
        Box(20, 10, 6)
    base = group.child("Base")
    top.on(base.datum(Anchor.TOP), x=8, y=4)
    linked = top.copy(name="Lower")
    linked.align(base.datum(Anchor.BOTTOM), linked.datum(Anchor.TOP))
```

[IR evidence](../examples/assembly_alignment/ir.json)

[Execution trace](../examples/assembly_alignment/execution.json)
[Geometry verification](../examples/assembly_alignment/verification.json)

## Components: `cbpf.OccurrencePattern`

Terminal producer of linked occurrences, not an individual component.

Backend execution: not verified.

```python
from cbpf import Axis, Box, Component

with Component("Part") as part:
    Box(6, 4, 4)

row = part.linear_pattern(count=3, spacing=15, direction=Axis.X)
model = row
```

[IR evidence](../examples/occurrence_pattern/ir.json)

## Sketch: `cbpf.OperationReference`

Owner-local reference to an authored sketch-level operation.

Backend execution: observed.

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

[IR evidence](../examples/sketch_pattern_rectangular/ir.json)

[Execution trace](../examples/sketch_pattern_rectangular/execution.json)
[Geometry verification](../examples/sketch_pattern_rectangular/verification.json)

## Primitives 3D: `cbpf.OvalTube`

Create a true elliptical tube with constant inward wall thickness.

Args:
    width: Full major X diameter, greater than depth.
    depth: Full minor Y diameter.
    wall: Positive wall below the minimum radius of curvature.
    h: Positive Z length in mm.
    anchor: Outer bounds datum at the authored origin.

Returns:
    Exact ellipse, signed or symmetric extrusion and native shell.

Backend execution: not verified.

```python
from cbpf import OvalTube

model = OvalTube(60, 40, 2, 30)
```

[IR evidence](../examples/tube_oval/ir.json)

## Parameters: `cbpf.Parameter`

An explicitly named editable or dependent model parameter.

Backend execution: observed.

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

[IR evidence](../examples/parameter_box/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_parameter_box/execution.json)

[Execution trace](../examples/parameter_box/execution.json)
[Geometry verification](../examples/parameter_box/verification.json)

## Primitives 2D: `cbpf.Path2D`

A closed authored contour or a completed owner-local open path.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Sketch: `cbpf.PathBuilder`

Owner-local builder for one connected open sketch chain.

Backend execution: observed.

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

[IR evidence](../examples/sheet_contour/ir.json)

[Execution trace](../examples/sheet_contour/execution.json)
[Geometry verification](../examples/sheet_contour/verification.json)

## Features: `cbpf.PlacedHole`

A placed drilling intent or ordered composition, not a material body.

Backend execution: not present.

## Features: `cbpf.PlacedPlasticFeature`

Apply a placed feature to its receiver with +.

Backend execution: not present.

## Geometric values: `cbpf.Plane`

Choose a standard right-handed coordinate system for a sketch. Sketch X and Y coordinates are measured within this plane. The normal is perpendicular to the plane and determines the positive extrusion direction.

For Plane.XZ, local X follows the owning X axis and local Y follows the owning Z axis. Its positive normal therefore points along negative Y of the owning coordinate system. Right and Up follow the local X and Y directions, independently of the camera.

Use move and rotate to derive a reusable construction plane from a standard plane.


Backend execution: not present.

## Features: `cbpf.PlasticFeature`

An unapplied plastic feature, not an independent solid.

Backend execution: not present.

## Primitives 2D: `cbpf.Polygon2D`

Create a closed contour from ordered local XY vertices.

Backend execution: observed.

```python
from cbpf import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

[IR evidence](../examples/polygon/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_polygon/execution.json)

[Execution trace](../examples/polygon/execution.json)
[Geometry verification](../examples/polygon/verification.json)

## Sketch: `cbpf.ProfileSelection`

Owner-local selection for a subsequent sketch extrusion.

Backend execution: observed.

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

[IR evidence](../examples/profile_grid_select/ir.json)

[Execution trace](../examples/profile_grid_select/execution.json)
[Geometry verification](../examples/profile_grid_select/verification.json)

## Geometric values: `cbpf.RIGHT`

Alias for Anchor.RIGHT.

Backend execution: not present.

## Primitives 3D: `cbpf.RectTube`

Create a sharp-corner rectangular tube with native inward wall thickness.

Args:
    width: Outer X dimension in mm.
    depth: Outer Y dimension in mm.
    wall: Positive wall thickness below half either outer dimension.
    h: Positive Z length in mm.
    anchor: Outer bounds datum at the authored origin.

Returns:
    One native box followed by an inward shell.

Backend execution: not verified.

```python
from cbpf import RectTube

model = RectTube(80, 50, 2, 30)
```

[IR evidence](../examples/tube_rect/ir.json)

## Primitives 2D: `cbpf.Rectangle2D`

Create one centered rectangle, optionally in an active sketch.

Backend execution: not present.

## Geometric values: `cbpf.Reference`

Use a named point and orientation belonging to a particular body definition. Obtain references from the body, such as box.right or cylinder.bottom, rather than constructing them manually.

**Placement.** References can position or orient another shape relative to the source body. Supported references retain the relationship to the source geometry.

**Sketch support.** A reference can also define the coordinate system of a sketch. The selected reference belongs to the particular body version from which it was obtained. A supported historical reference can therefore remain useful after a later Boolean operation; the examples below distinguish an earlier extrusion reference from a reference on the current combined body.

Not all shapes and resulting surfaces support all reference operations. Use the supported cases described by the receiving operation.


Backend execution: not present.

## Primitives 2D: `cbpf.RegularPolygon2D`

Create a regular polygon with fixed even side count.

Backend execution: observed.

```python
from cbpf import RegularPolygon2D

model = RegularPolygon2D(sides=6, across_flats=13).extrude(10)
```

[IR evidence](../examples/regular_polygon2d/ir.json)

[Execution trace](../examples/regular_polygon2d/execution.json)
[Geometry verification](../examples/regular_polygon2d/verification.json)

## Features: `cbpf.Rest`

Create a round or elongated support pad.

Backend execution: not present.

## Primitives 2D: `cbpf.Right`

Draw a relative line right along a sketch axis.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Primitives 2D: `cbpf.RoundedRectangle2D`

Create one centered rectangle with four equal corner radii.

Backend execution: observed.

```python
from cbpf import RoundedRectangle2D

model = RoundedRectangle2D(60, 40, radius=5).extrude(10)
```

[IR evidence](../examples/rounded_rectangle2d/ir.json)

[Execution trace](../examples/rounded_rectangle2d/execution.json)
[Geometry verification](../examples/rounded_rectangle2d/verification.json)

## Geometric values: `cbpf.ScalePivot`

Select the point that remains fixed during a scale operation on the current body.
Use ScalePivot.center() for the midpoint of the current bounding box. This is not a mass centroid.
Use ScalePivot.vertex(anchor) for an original Box material corner. Choose a full three-axis Anchor, such as Anchor.BACK_TOP_RIGHT. After rotation, this point follows the original corner rather than a corner of the current bounding box.
Center selection supports Box, Sphere, Cylinder and ring Torus with ordered move, rotate and scale operations. Vertex selection supports Box only.
A ScalePivot belongs to the receiving scale operation and cannot select another body.


Backend execution: not present.

## Sketch: `cbpf.Sketch`

Collect ordered 2D entities in a single authoring context.

Backend execution: observed.

```python
from cbpf import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

[IR evidence](../examples/sketch_plate/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_sketch_plate/execution.json)

[Execution trace](../examples/sketch_plate/execution.json)
[Geometry verification](../examples/sketch_plate/verification.json)

## Primitives 2D: `cbpf.SlotArcCenter2D`

A curved slot defined by its centre, start and end or sweep.

Backend execution: observed.

```python
from cbpf import Box, Faces, Sketch, SlotArcCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcCenter2D((0, 0), (20, 0), 6, sweep=120)

model = plate - sketch.extrude(through_all=True)
```

[IR evidence](../examples/arc_center_slot/ir.json)

[Execution trace](../examples/arc_center_slot/execution.json)
[Geometry verification](../examples/arc_center_slot/verification.json)

## Primitives 2D: `cbpf.SlotArcThreePoint2D`

A curved slot whose centreline passes through three points.

Backend execution: observed.

```python
from cbpf import Box, Faces, Sketch, SlotArcThreePoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotArcThreePoint2D((20, 0), (0, 20), (-20, 0), 6)

model = plate - sketch.extrude(through_all=True)
```

[IR evidence](../examples/arc_three_point_slot/ir.json)

[Execution trace](../examples/arc_three_point_slot/execution.json)
[Geometry verification](../examples/arc_three_point_slot/verification.json)

## Primitives 2D: `cbpf.SlotCenterPoint2D`

A straight slot defined by its midpoint and one cap center.

Backend execution: observed.

```python
from cbpf import Box, Faces, Sketch, SlotCenterPoint2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterPoint2D((0, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

[IR evidence](../examples/center_point_slot/ir.json)

[Execution trace](../examples/center_point_slot/execution.json)
[Geometry verification](../examples/center_point_slot/verification.json)

## Primitives 2D: `cbpf.SlotCenterToCenter2D`

A straight slot between two semicircle centers.

Backend execution: observed.

```python
from cbpf import Box, Faces, Sketch, SlotCenterToCenter2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotCenterToCenter2D((-10, 0), (10, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

[IR evidence](../examples/center_to_center_slot/ir.json)

[Execution trace](../examples/center_to_center_slot/execution.json)
[Geometry verification](../examples/center_to_center_slot/verification.json)

## Primitives 2D: `cbpf.SlotOverall2D`

A straight slot defined by its two overall endpoints.

Backend execution: observed.

```python
from cbpf import Box, Faces, Sketch, SlotOverall2D

plate = Box(80, 80, 5)
with Sketch("Slots", plane=plate.face(Faces.TOP)) as sketch:
    SlotOverall2D((-15, 0), (15, 0), 8)

model = plate - sketch.extrude(through_all=True)
```

[IR evidence](../examples/overall_slot/ir.json)

[Execution trace](../examples/overall_slot/execution.json)
[Geometry verification](../examples/overall_slot/verification.json)

## Features: `cbpf.SnapFit`

Create a cantilever snap fit with a directed hook.

Backend execution: not present.

## Primitives 3D: `cbpf.Sphere`

A sphere centered by default, with a bounds anchor.

Backend execution: observed.

```python
from cbpf import Sphere

model = Sphere(10)
```

[IR evidence](../examples/sphere/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_sphere/execution.json)

[Execution trace](../examples/sphere/execution.json)
[Geometry verification](../examples/sphere/verification.json)

## Primitives 2D: `cbpf.Start`

Set the initial sketch-local point.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Geometric values: `cbpf.TOP`

Alias for Anchor.TOP.

Backend execution: not present.

## Primitives 3D: `cbpf.TaperedBox`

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

Backend execution: observed.

```python
from cbpf import Anchor, TaperedBox

model = TaperedBox(60, 40, 10, from_z=5, inset=5, anchor=Anchor.BOTTOM, name="DraftBox")
```

[IR evidence](../examples/tapered_box/ir.json)

[Execution trace](../examples/tapered_box/execution.json)
[Geometry verification](../examples/tapered_box/verification.json)

## Primitives 2D: `cbpf.Text2D`

Author editable text in an explicit sketch for extruded lettering.

Backend execution: observed.

```python
from cbpf import Box, Faces, Sketch, Text2D

plate = Box(60, 40, 10, name="Plate")
with Sketch("Label", plane=plate.face(Faces.TOP)) as sketch:
    Text2D("IO").move(x=-10, y=-3)
model = plate + sketch.extrude(1)
```

[IR evidence](../examples/text2d/ir.json)

[Execution trace](../examples/text2d/execution.json)
[Geometry verification](../examples/text2d/verification.json)

## Features: `cbpf.ThreadedHole`

Describe a tapped hole using a native thread designation.

Backend execution: observed.

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

[IR evidence](../examples/hole_threaded/ir.json)

[Execution trace](../examples/hole_threaded/execution.json)
[Geometry verification](../examples/hole_threaded/verification.json)

## Geometric values: `cbpf.ToObject`

Select the end of one side of a Sketch extrusion. The reference is
a standard or reusable construction plane parallel to the sketch.
The optional signed offset is measured in that side's travel
direction: positive extends past the plane, negative stops short.
Use the value in the lower or upper position of the signed extent tuple.
The reference follows its authored parameters; it is not a frozen
initial distance. Body-face termination is not included.


Backend execution: not present.

## Primitives 3D: `cbpf.Torus`

A native ring torus around Z with an oriented bounds anchor.

Backend execution: observed.

```python
from cbpf import Torus

Torus(major=30, minor=5)
```

[IR evidence](../examples/torus/ir.json)

[Execution trace](../examples/torus/execution.json)
[Geometry verification](../examples/torus/verification.json)

## Primitives 3D: `cbpf.Tube`

Create a round tube using an inward shell with both axial ends open.

Args:
    d: Positive outer diameter in mm.
    wall: Positive radial wall thickness below half the diameter.
    h: Positive axial length in mm.
    axis: Principal cylinder axis.
    anchor: Outer bounds datum at the authored origin.

Returns:
    One native cylinder followed by an inward shell.

Backend execution: not verified.

```python
from cbpf import Tube

model = Tube(d=40, wall=2, h=30)
```

[IR evidence](../examples/tube_round/ir.json)

## Primitives 2D: `cbpf.Up`

Draw a relative line up along a sketch axis.

Backend execution: observed.

```python
from cbpf import ArcBy, Close, Left, Path2D, Right, Start, Up

profile = Path2D(
    [
        Start(0, 0),
        Right(60, name="bottom"),
        ArcBy(through=(5, 10), end=(0, 20), name="curve"),
        Left(40, name="shoulder"),
        Up(20, radius=2, name="inner"),
        Left(20, radius=5, name="top"),
        Close(name="left"),
    ]
)
model = profile.extrude(10)
```

[IR evidence](../examples/path_mixed/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_path_mixed/execution.json)

[Execution trace](../examples/path_mixed/execution.json)
[Geometry verification](../examples/path_mixed/verification.json)

## Geometric values: `cbpf.Vector`

Represent a Cartesian vector using three finite numeric components X, Y and Z. The components are not angles.

For example, Vector(1, 1, 0) points diagonally in the XY plane. The vector retains its magnitude, but operations that require only a direction normalize it to unit length. Vector(2, 2, 0) therefore specifies the same direction. A zero vector is valid as a value but cannot specify a direction.


Backend execution: not present.

## Components: `cbpf.assembly`

Turn a class with build() into a reusable named assembly factory.

Args:
    cls: Model class that authors local component occurrences.
    name: Optional assembly definition name instead of the class name.

Returns:
    An assembly factory, or a decorator constructing such factories.

Backend execution: observed.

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
        second = first.copy(name="Right").at(x=80)
        return first + second


model = Frame()
```

[IR evidence](../examples/assembly_decorator/ir.json)

[Execution trace](../examples/assembly_decorator/execution.json)
[Geometry verification](../examples/assembly_decorator/verification.json)

## Transport: `cbpf.backend.solidcraft.Connector`

Transport only; no model, command or protocol interpretation.

Backend execution: not present.

## Transport: `cbpf.backend.solidcraft.EmbeddedConnector`

Use a host command callback without MCP negotiation or a subprocess.

The callback receives the actual native command name and JSON arguments.
It returns the actual JSON object from the host, or raises an exception.
Opening and closing only delimit a guest execution; the host owns the
document, permission boundary and transaction/rollback lifecycle.

Backend execution: not present.

## Backends: `cbpf.backend.solidcraft.SolidCraftBackend`

Own a persistent native session and its supported operations.

Backend execution: not present.

## Transport: `cbpf.backend.solidcraft.SolidCraftConnector`

Own SolidCraft-specific startup arguments.

Backend execution: not present.

## Transport: `cbpf.backend.solidcraft.StubConnector`

Replay independently authored request/response exchanges exactly.

Backend execution: not present.

Stub execution: simulated.

[Simulated trace](../examples/stub_single_box/execution.json)

## CADMath: `cbpf.cadmath`

Symbolic CAD mathematics over ordinary numbers or editable parameters.

Backend execution: not present.

## CADMath: `cbpf.cadmath.abs`

Return the magnitude, preserving the dimensional role.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## CADMath: `cbpf.cadmath.atan`

Return the inverse tangent of a unitless value, in degrees.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## CADMath: `cbpf.cadmath.floor`

Round a unitless value down to an integer.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## CADMath: `cbpf.cadmath.max`

Return the largest of at least two scalar values.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## CADMath: `cbpf.cadmath.min`

Return the smallest of at least two scalar values.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## CADMath: `cbpf.cadmath.round`

Round to the nearest integer, with ties away from zero.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## CADMath: `cbpf.cadmath.sqrt`

Return the nonnegative square root of a unitless value.

Backend execution: observed.

```python
from cbpf import Box, Parameter, cadmath

width_mm = 60
signed_mm = -8
scale_ratio = 4
rise_ratio = 1
thickness_mm = 10

limited_mm = Parameter("limited_mm", cadmath.min(width_mm, 50, 70))
large_mm = Parameter("large_mm", cadmath.max(cadmath.abs(signed_mm), 6))
root_ratio = Parameter("root_ratio", cadmath.sqrt(scale_ratio))
rounded_ratio = Parameter("rounded_ratio", cadmath.round(scale_ratio))
floored_ratio = Parameter("floored_ratio", cadmath.floor(scale_ratio))
angle_deg = Parameter("angle_deg", cadmath.atan(rise_ratio))

Box(
    limited_mm, large_mm, thickness_mm * root_ratio / rounded_ratio * floored_ratio
).rotate(z=angle_deg)
```

[IR evidence](../examples/parameter_math/ir.json)

[Execution trace](../examples/parameter_math/execution.json)
[Geometry verification](../examples/parameter_math/verification.json)

## Components: `cbpf.component`

Turn a class with build() into a component authoring factory.

Args:
    cls: Model class with build(), a constructor or declared fields.
    name: Optional definition name instead of the class name.

Returns:
    A component factory, or a decorator constructing such factories.

Backend execution: observed.

```python
from cbpf import Box, Cylinder, component


@component
class Bracket:
    def build(self):
        Box(60, 40, 10)
        Cylinder(d=10, h=20).move(x=45)


Bracket()
Box(10, 10, 10).move(x=-50)
```

[IR evidence](../examples/component_decorator/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_component_decorator/execution.json)

[Execution trace](../examples/component_decorator/execution.json)
[Geometry verification](../examples/component_decorator/verification.json)

## Boolean operations: `cbpf.cut`

Remove material from several distinct shapes with one cutting tool.

Args:
    targets: Two or more distinct current shapes in the same owner.
    tool: Separate finite cutting extrusion.

Returns:
    The terminal remaining material, which may contain zero or more bodies.

Raises:
    ForgeError: Invalid ownership, operand identity or final metadata.

Backend execution: observed.

```python
from cbpf import Anchor, Box, Rectangle2D, Sketch, cut

a = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=-10)
b = Box(5, 5, 10, anchor=Anchor.BOTTOM).move(x=10)

with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)

model = cut(targets=(a, b), tool=sketch.extrude(2))
```

[IR evidence](../examples/joint_cut/ir.json)

[Execution trace](../examples/joint_cut/execution.json)
[Geometry verification](../examples/joint_cut/verification.json)

## Features: `cbpf.feature`

Name one supported operation; initial suppression is available for cuts.

Args:
    name: Owner-local semantic feature label.
    suppressed: Initial native suppression state (for cuts).

Backend execution: observed.

```python
from cbpf import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

[IR evidence](../examples/shape_pattern_feature/ir.json)

[Execution trace](../examples/shape_pattern_feature/execution.json)
[Geometry verification](../examples/shape_pattern_feature/verification.json)

## Engine: `cbpf.forge.Forge`

Load model intent and control an optional configured CAD backend.

Backend execution: not present.

## Boolean operations: `cbpf.frontend.shapes.shape3d.Shape3D`

A geometry object with shared placement and composition operations.

Backend execution: observed.

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

[IR evidence](../examples/join/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_join/execution.json)

[Execution trace](../examples/join/execution.json)
[Geometry verification](../examples/join/verification.json)

## Parameters: `cbpf.grow`

Add a signed per-side correction to an explicitly chosen dimension.

Args:
    nominal: Original numeric or symbolic dimension.
    corr: Policy or explicit signed per-side correction.
    faces: One or two affected sides; two for an overall diameter or width.

Backend execution: observed.

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

[IR evidence](../examples/dimensional_compensation/ir.json)

[Execution trace](../examples/dimensional_compensation/execution.json)
[Geometry verification](../examples/dimensional_compensation/verification.json)

## Parameters: `cbpf.half`

Return one half, preserving symbolic dependencies.

Backend execution: observed.

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

[IR evidence](../examples/parameter_box/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_parameter_box/execution.json)

[Execution trace](../examples/parameter_box/execution.json)
[Geometry verification](../examples/parameter_box/verification.json)

## IR inspection: `cbpf.ir.AlignmentIR`

Align two parallel datum planes without rotating the child.

Backend execution: not present.

## IR inspection: `cbpf.ir.ArcThroughSegmentIR`

An exact three-point arc, from its vertex to the next vertex.

Backend execution: not present.

## IR inspection: `cbpf.ir.AttachmentIR`

Position and orient a child primitive using two owned references.

Backend execution: observed.

```python
from cbpf import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

[IR evidence](../examples/attach_side/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_attach_side/execution.json)

[Execution trace](../examples/attach_side/execution.json)
[Geometry verification](../examples/attach_side/verification.json)

## IR inspection: `cbpf.ir.AxisLineIR`

An infinite line through a symbolic point in the owner frame.

Backend execution: not present.

## IR inspection: `cbpf.ir.BodyCopyIR`

An independent native copy of an authored source body.

Backend execution: not present.

## IR inspection: `cbpf.ir.BodyMirrorIR`

An ordered reflection of one previously constructed body.

Backend execution: observed.

```python
from cbpf import Box, Cylinder, Plane

model = (Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)).mirror(Plane.YZ)
```

[IR evidence](../examples/mirror_shape/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_mirror_shape/execution.json)

[Execution trace](../examples/mirror_shape/execution.json)
[Geometry verification](../examples/mirror_shape/verification.json)

## IR inspection: `cbpf.ir.BodyPatternIR`

Repeat one body or exact applied operations in its history.

Backend execution: observed.

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

[IR evidence](../examples/shape_pattern_linear/ir.json)

[Execution trace](../examples/shape_pattern_linear/execution.json)
[Geometry verification](../examples/shape_pattern_linear/verification.json)

## IR inspection: `cbpf.ir.BodyRenameIR`

A native body rename retaining its source geometry.

Backend execution: not present.

## IR inspection: `cbpf.ir.BodyRotateIR`

Ordered rigid body rotation about the source's authored origin.

Backend execution: observed.

```python
from cbpf import Box, Cylinder

plate = Box(60, 40, 10) - Cylinder(d=8, h=20).move(x=15, y=8)
model = plate.rotate(z=90)
```

[IR evidence](../examples/rotate_shape/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_rotate_shape/execution.json)

[Execution trace](../examples/rotate_shape/execution.json)
[Geometry verification](../examples/rotate_shape/verification.json)

## IR inspection: `cbpf.ir.BooleanIR`

Composite geometry with an ordered target and tool Shape.

Backend execution: not present.

## IR inspection: `cbpf.ir.BoxIR`

Immutable box centered on the XYZ origin, in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

Backend execution: not present.

## IR inspection: `cbpf.ir.Circle2DIR`

Circle in sketch-local coordinates.

Backend execution: not present.

## IR inspection: `cbpf.ir.ComponentIR`

A local solid definition with one implicit identity occurrence.

Backend execution: not present.

## IR inspection: `cbpf.ir.ConeIR`

An axial cone or frustum with a positive base and nonnegative top.

Backend execution: not present.

## IR inspection: `cbpf.ir.CylinderIR`

A centered cylinder with an authored Cartesian axis direction.

Backend execution: not present.

## IR inspection: `cbpf.ir.DraftIR`

Tilt selected planar faces about an authored neutral plane.

Backend execution: observed.

```python
from cbpf import Axis, Box, Faces, Plane

model = Box(20, 12, 6, name="Slide").draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

[IR evidence](../examples/draft_box/ir.json)

[Execution trace](../examples/draft_box/execution.json)
[Geometry verification](../examples/draft_box/verification.json)

## IR inspection: `cbpf.ir.EdgeModifierIR`

One native edge modification and its authored selection.

Backend execution: observed.

```python
from cbpf import Box, Edges

radius_mm = 2
plate = Box(80, 50, 15, name="Plate")
model = plate.fillet(radius_mm, edges=Edges.VERTICAL)
```

[IR evidence](../examples/fillet_vertical/ir.json)

[Execution trace](../examples/fillet_vertical/execution.json)
[Geometry verification](../examples/fillet_vertical/verification.json)

## IR inspection: `cbpf.ir.ExtrudeIR`

One solid extrusion from an immutable sketch or planar expression.

Backend execution: observed.

```python
from cbpf import Rectangle2D

model = Rectangle2D(60, 40).extrude(40)
```

[IR evidence](../examples/extrude_positive/ir.json)

[Execution trace](../examples/extrude_positive/execution.json)
[Geometry verification](../examples/extrude_positive/verification.json)

## IR inspection: `cbpf.ir.FeatureMirrorIR`

Reflect exact applied operations while preserving their receiver.

Backend execution: observed.

```python
from cbpf import Box, Cylinder, Plane

plate = Box(60, 40, 10)
cutter = Cylinder(d=8, h=20).move(x=15, y=8)
cut = plate - cutter
model = cut.mirror(Plane.YZ, source=cutter)
```

[IR evidence](../examples/feature_mirror/ir.json)

[Execution trace](../examples/feature_mirror/execution.json)
[Geometry verification](../examples/feature_mirror/verification.json)

## IR inspection: `cbpf.ir.HoleIR`

Ordered drilling operation on exactly one source body.

Backend execution: not present.

## IR inspection: `cbpf.ir.LineSegmentIR`

One straight segment from its vertex to the next vertex.

Backend execution: not present.

## IR inspection: `cbpf.ir.LoftIR`

Two distinct standalone closed sections in their authored order.

Backend execution: not present.

## IR inspection: `cbpf.ir.ModelIR`

Ordered immutable collection of model geometry and placement actions.

Backend execution: not present.

## IR inspection: `cbpf.ir.Move3DIR`

An ordered relative translation of a previously constructed body.

Backend execution: observed.

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

[IR evidence](../examples/moved_join/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_moved_join/execution.json)

[Execution trace](../examples/moved_join/execution.json)
[Geometry verification](../examples/moved_join/verification.json)

## IR inspection: `cbpf.ir.OccurrenceIR`

Linked occurrence with copy-time inheritance or fresh identity pose.

Backend execution: not present.

## IR inspection: `cbpf.ir.OccurrencePatternIR`

Repeat an exact earlier occurrence along an owner-frame direction.

Backend execution: not present.

## IR inspection: `cbpf.ir.PathIR`

One connected planar path, with an explicit material boundary role.

Backend execution: not present.

## IR inspection: `cbpf.ir.PathVertexIR`

One vertex of an authored path.

Backend execution: not present.

## IR inspection: `cbpf.ir.PlacementIR`

An ordered rigid placement action, not a component definition.

Backend execution: observed.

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

[IR evidence](../examples/occurrence_placement/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_occurrence_placement/execution.json)

[Execution trace](../examples/occurrence_placement/execution.json)
[Geometry verification](../examples/occurrence_placement/verification.json)

## IR inspection: `cbpf.ir.Position3DIR`

An absolute target for a selected datum on the original shape.

Backend execution: observed.

```python
from cbpf import Anchor, Box

a = Box(30, 30, 5, anchor=Anchor.BOTTOM).at(z=-2.5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).at(x=12, z=20)
```

[IR evidence](../examples/absolute_composite/ir.json)

[Execution trace](../examples/absolute_composite/execution.json)
[Geometry verification](../examples/absolute_composite/verification.json)

## IR inspection: `cbpf.ir.Rectangle2DIR`

Centered rectangle in sketch-local coordinates.

Backend execution: not present.

## IR inspection: `cbpf.ir.RevolveIR`

One closed sketch revolved about a coplanar owner-local line.

Backend execution: not present.

## IR inspection: `cbpf.ir.ScaleIR`

Scale one material receiver about a fixed or associated point.

Backend execution: observed.

```python
from cbpf import Box

model = Box(20, 10, 4).scale((2, 0.5, 1))
```

[IR evidence](../examples/material_scale/ir.json)

[Execution trace](../examples/material_scale/execution.json)
[Geometry verification](../examples/material_scale/verification.json)

## IR inspection: `cbpf.ir.Shape2DIR`

A planar geometry definition, not necessarily a material profile.

Backend execution: not present.

## IR inspection: `cbpf.ir.Shape3DIR`

One primitive or composite geometry with local XYZ position.

Backend execution: observed.

```python
from cbpf import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

[IR evidence](../examples/move/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_move/execution.json)

[Execution trace](../examples/move/execution.json)
[Geometry verification](../examples/move/verification.json)

## IR inspection: `cbpf.ir.ShapeIR`

Common contract for authored geometry in any dimension.

Backend execution: not present.

## IR inspection: `cbpf.ir.ShellIR`

One native inward shell with exact authored cardinal openings.

Backend execution: observed.

```python
from cbpf import Box, Faces

model = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
```

[IR evidence](../examples/shell_box/ir.json)

[Execution trace](../examples/shell_box/execution.json)
[Geometry verification](../examples/shell_box/verification.json)

## IR inspection: `cbpf.ir.SketchIR`

One named sketch containing ordered authored entities.

Entity identity is its index within this immutable owner, including open paths.

Backend execution: not present.

## IR inspection: `cbpf.ir.SphereIR`

A centered sphere defined by its positive radius in millimeters.

Backend execution: not present.

## IR inspection: `cbpf.ir.SplitIR`

Partition one exact authored material source by an oriented owner-local plane.

Backend execution: observed.

```python
from cbpf import Anchor, Box, Plane

model = Box(20, 8, 6, anchor=Anchor.BOTTOM).split(Plane.YZ)
```

[IR evidence](../examples/material_split/ir.json)

[Execution trace](../examples/material_split/execution.json)
[Geometry verification](../examples/material_split/verification.json)

## IR inspection: `cbpf.ir.TorusIR`

A ring torus centered around its local Z axis.

Backend execution: not present.

## Parameters: `cbpf.midpoint`

Return the mean of two values without flattening expressions.

Backend execution: observed.

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

[IR evidence](../examples/parameter_box/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_parameter_box/execution.json)

[Execution trace](../examples/parameter_box/execution.json)
[Geometry verification](../examples/parameter_box/verification.json)

## Parameters: `cbpf.num`

Return a concrete number without changing the original expression.

Backend execution: observed.

```python
from cbpf import Box, Parameter, half, midpoint, num

width_mm = 60
wall_mm = 3
inner_mm = Parameter("inner_mm", width_mm - 2 * wall_mm)
height_mm = Parameter("height_mm", 10)
scale_ratio = 2
unused_mm = 99
_count = num(scale_ratio)

Box(inner_mm, midpoint(width_mm, inner_mm), half(height_mm) * scale_ratio)
```

[IR evidence](../examples/parameter_box/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_parameter_box/execution.json)

[Execution trace](../examples/parameter_box/execution.json)
[Geometry verification](../examples/parameter_box/verification.json)

## Parameters: `cbpf.shrink`

Subtract a signed per-side correction from a chosen dimension.

Args:
    nominal: Original numeric or symbolic dimension.
    corr: Policy or explicit signed per-side correction.
    faces: One or two affected sides; two for an overall diameter or width.

Backend execution: observed.

```python
from cbpf import Box, Compensation, grow, shrink

nominal_mm = 10
SLIDE = Compensation(relative=0.005, minimum=0.15, maximum=0.2)
PRINT = Compensation(fixed=0.1)

Box(grow(nominal_mm, SLIDE), shrink(nominal_mm, PRINT), 4)
```

[IR evidence](../examples/dimensional_compensation/ir.json)

[Execution trace](../examples/dimensional_compensation/execution.json)
[Geometry verification](../examples/dimensional_compensation/verification.json)
