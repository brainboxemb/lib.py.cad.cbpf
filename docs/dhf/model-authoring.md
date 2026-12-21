# Model authoring — for people and agents

Use this guide together with the API reference and examples for the selected source revision. Install the active package from the repository root and import `cbpf`.

## Start here: create, position and combine

A constructor such as `Box()` creates a shape. A method such as
`shape.on()` positions an existing shape. An operator such as `+`
combines two solid shapes. These are different steps in a modeling task.

Create `plate = Box(60, 40, 10)` and `pin = Cylinder(d=8, h=20)`, then
position the pin with `pin.on(plate.top)` and combine them with
`model = plate + pin.on(plate.top)`. The complete **Shape.on** usage example
in the API Reference includes the imports and optional offsets.

The plate is 60 mm along X, 40 mm along Y and 10 mm thick. The cylinder
is placed with its bottom on the center of the plate's top datum.
The placement returns a new Shape; the original pin is unchanged.
The final addition creates a solid union, not a mechanical assembly.
For separate components and linked occurrences, use the assembly API.

Read the creation contracts for dimensions and anchors, then the
shared Shape operations for positioning, modification and repetition.
Use the API Reference for exact arguments and limitations and the
Examples catalog for complete models.

## Structure of a Forge model file

1. Import the public Forge API for the selected snapshot.
2. Declare independent dimensions and fixed constants.
3. Calculate derived geometry using symbolic arithmetic or supported cadmath.
4. Construct shapes, sketches and features, then compose them.
5. Keep composing the same body variable. Forge automatically collects the final unconsumed geometry roots; a variable called `model` is not required. Use an explicit selected `model` only when intentionally choosing a root or a function/component entry point.

```python
from cbpf import Axis, Box, Cylinder, Sphere

size_mm = 50
sphere_radius_mm = size_mm / 1.5
bore_radius_mm = size_mm / 3

body = Sphere(r=sphere_radius_mm, name="CsgCube") & Box(
    size_mm, size_mm, size_mm
)
hole_x = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.X)
hole_y = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Y)
hole_z = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Z)
body = body - (hole_x + hole_y + hole_z)
```

Only size_mm is published. The radius expressions are associative, not separately named inputs.

## Parameter and Python rules

| Form | Meaning |
| --- | --- |
| size_mm = 50 | Automatic input if reachable from geometry |
| radius_mm = size_mm / 2 | Symbolic derived expression, no new name |
| radius_mm = Parameter("radius_mm", size_mm / 2) | Explicit named dependent parameter |
| PITCH_MM = 100 | Fixed unit-bearing literal, not an editable CAD parameter |
| CLEARANCE = 2 | Ordinary fixed Python constant |
| _count = 3 | Ordinary internal Python variable |
| _radius = size_mm / 2 | Internal symbolic expression, still associative |
| _count = num(size_mm / 2) | Concrete Python snapshot; not associative at that use |

Use suffixes mm/cm/m/in/ft and deg/rad for explicit unit intent, count/ratio for unitless intent; unsuffixed parameters infer units from use. Geometry uses canonical mm and degrees. Do not call float/int or use symbolic values directly in Python control flow; num() is explicit and may make geometry non-associative. A public assignment of a plain numeric result (including num()) creates an independent input, so keep build-only results local/private. Editing CAD parameters does not rerun Python loops or branches; use qualified feature and sketch patterns for variable instance counts.

## Function and component roots

```python
from cbpf import Box

def plate(width_mm=60, thickness_mm=10):
    depth_mm = width_mm / 2
    return Box(width_mm, depth_mm, thickness_mm)

model = plate()
```

A plain Python function explicitly selected by `model = plate(...)` has automatic argument binding, including defaults and overrides. Local functions, direct imports, aliases and qualified module calls share this contract. Forge primitives retain their own argument semantics. Helpers and local assignments are ordinary Python; passed expressions retain dependencies. Imported module assignments and programmatic construction outside the selected root require explicit Parameter for independent editable inputs. No special import syntax is needed. Plain fixed numbers in imported modules need no wrapper: a known length divided by a fixed number in a unitless count context treats the divisor as a canonical length, while division in a length context is scaling. Imported numbers have ordinary Python semantics (canonical mm/degrees in geometry); suffix-based conversion of noncanonical units only applies to declarations in the selected source. Explicit units and dimension conflicts remain checked.

```python
from cbpf import Box, component

@component
class Plate:
    def __init__(self, width_mm=60, thickness_mm=10):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        return Box(self.width_mm, self.width_mm / 2, self.thickness_mm)

model = Plate()
```

Selected standalone component public numeric constructor inputs or class fields may publish, whether the factory is local or imported by name, alias or module qualification. Supported material/appearance chains preserve this binding. Nested defaults stay fixed unless explicitly published, while passed parent expressions remain linked. Do not invent automatic child publication.

## Configured reusable files

A reusable model library can be a single Python file. Keep the existing
catalog directories, for example
`models/components/hub75_panel/cbpf/HubPanel.py` and
`models/assemblies/hub75_wood_frame/cbpf/HubMaterials.py`.
No package layout, installation step or `__init__.py` is required.

Configure the host before loading a model:

~~~python
from cbpf.forge import Forge

forge = Forge()
forge.set_import_paths(["models/**/cbpf"])
model = forge.load_file_model("model.py")
~~~

The model uses ordinary module imports:

~~~python
import HubPanel

model = HubPanel.Hub75Panel()
~~~

Both source and file loading honor configured paths. Patterns such as
`models/components/*/cbpf` and recursive `models/**/cbpf` expand to
directories relative to the working directory at configuration time;
absolute paths also work. A pattern must match a directory. Lookup
follows supplied pattern order, sorted matches within each pattern, and
deduplicated resolved paths. `get_import_paths()` returns the effective
directories; an empty sequence clears them. Give reusable flat files
distinct module names: if names collide, the first directory wins.
Python core names and cbpf are reserved. Search paths and configured
module-cache names are scoped to one load, including failure cleanup.
This is trusted host-side Python, not sandboxing or concurrent project
isolation. Embedded source-only compilation does not gain filesystem
access. CLI equivalent:

~~~sh
python -m cbpf model.py --import-path "models/**/cbpf"
~~~

## Before selecting API commands

Forge loads trusted Python source, parses and preprocesses eligible declarations, executes once to build frontend objects and a backend-neutral IR, resolves reachable parameters and units, then the Forge engine translates to backend commands and executes them. The CAD backend owns topology and command vocabulary. Author Forge calls, not raw SolidCraft JSON or guessed backend IDs. Inspect the selected snapshot's API reference/cheatsheet for signatures, placement, supported operations and qualification evidence; do not infer support from a newer snapshot. Keep booleans explicit with parentheses; distinguish relative move from absolute at; use the qualified sketch/extrusion and reference contracts. Validate the generated model by compiling/loading, examining IR and parameter names, then measuring CAD geometry and checking save, reopen and parameter edits where available. Do not claim qualification from schema or stub alone.

## Positioning and mechanical relationships

Choose the method by the kind of object and the intended result.
A Shape is solid geometry. A Component defines reusable geometry and
has a placement; an Occurrence is a linked placement of a definition.

| Operation | Shape | Component / Occurrence |
| --- | --- | --- |
| at / move / rotate | Position geometry; return a new Shape | Position the instance; return the same handle |
| align | Translate along a parallel datum normal, keep orientation | Align occurrence datums; keep orientation and tangential coordinates |
| on | Place the local bottom on a target datum | Place the local bottom on another occurrence datum |
| attach | Mate two reference frames geometrically | Create an explicit CAD revolute joint |
| copy | Independent geometry copy | New linked occurrence, sharing its definition |

For separate components, use a named Assembly scope. The following
example positions a second component without joining its material
or creating a CAD joint:

In `with Assembly("Fixture") as model:`, create the two named Component
scopes and their Box geometry. Then use
`top.on(base.datum(Anchor.TOP), x=8, y=4)` to position Top on Base.
See the complete nested assembly placement example in the API Reference.

The offsets use the target datum's local tangent plane. A Component or
Occurrence placement method changes that occurrence; it does not
create a second definition. Linked copies have independent placements.
See the nested assembly placement example for explicit child datums.
Editable placement is limited to the qualified first-placement cases.

Use Component.attach or Occurrence.attach only for a CAD mechanical
relationship. The qualified joint kind is explicitly `kind="revolute"`,
using fixed local AnchorFrame values or named frames. The Hinge
example shows the supported initial angle and limits. Joint chains,
symbolic frames, topology references and copying attached assemblies
are not established. Shape.attach remains purely geometric.

## Sheet metal and assembly presentation

Create a sheet-metal blank from a completed, unrotated and unshifted
XY Sketch containing one closed profile. For example:

In the **Sketch.sheet_metal** example, draw `Rectangle2D(80, 40)` inside
`with Sketch("Blank") as blank:`. After closing the sketch, call
`model = blank.sheet_metal(thickness=2, bend_radius=2)`.

This defines sheet material and its bend rule rather than an ordinary
extrusion. Use the sheet-metal reference for qualified folds, flanges,
hems, cuts and edge selection. Do not assume arbitrary geometry
or every solid feature is supported on the sheet.

An exploded view is presentation, not an alternative physical assembly.
Compose and copy components first, then declare a named view on the
final Assembly using `with_exploded_view("Exploded", scale=1.5)`.
Select it with `show_exploded("Exploded")` or return to the physical
display with `show_assembled()`. Explicit occurrence moves are also
supported subject to the receiver and nesting limitations in the API.
See the complete exploded views example.

## Profiles versus material operations

A slot is a closed planar profile, not an automatic subtractive feature. To make a physical slot, use a sketch on an existing body and subtract the extrusion. A standalone positive extrusion is valid for a matching key or an independent Boolean tool, so it is not an error or warning. Through-all requires a target. Public slot examples use real cutouts; standalone extrusions are retained as analytic verification fixtures.

## Parametric mounting rail

The mounting rail uses a fixed start anchor, a single length_mm input and three associative sketch patterns. Count expressions derive from the last complete opening, not from the number of complete repeat units. See the mounting_rail_m8 example. No Python loop creates hole copies.

## Hole features

Apply a placed Hole using +, not -. For example `body = body + Hole(r=4).on(body.top)`. The Hole family is target-dependent, not a standalone solid. Use d or r, not both; recesses also accept diameter or radius. Keep the placed Hole in a variable when you want to repeat it. Pass it directly to the body pattern after application; no named feature context is required. Cardinal face intent is resolved on the actual receiver by the backend; ambiguous or unsupported local frames fail explicitly. Use solid subtraction for cutting with a Cylinder or extruded tool.

## Repeat an applied operation, not a body

```python
from cbpf import Anchor, Box, Hole, half

length_mm = 100
width_mm = 60
thickness_mm = 10
hole_diameter_mm = 8
hole_spacing_x_mm = 70
hole_spacing_y_mm = 30

plate = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM)
hole = Hole(d=hole_diameter_mm, through_all=True).on(
    plate.top,
    x=-half(hole_spacing_x_mm),
    y=-half(hole_spacing_y_mm),
)
plate = plate + hole
plate = plate.rectangular_pattern(
    hole,
    count=(2, 2),
    spacing=(hole_spacing_x_mm, hole_spacing_y_mm),
)
```

The original is included in the counts. Keep the exact placed Hole or
applied tool in a variable; do not create an equivalent new object.
For a sketch cut, subtract the extrusion and pass that same extrusion
to the pattern. Without a source argument the pattern copies the entire
body, as distinct bodies.

Rectangular patterns also support qualified immediate additive cylinder
joins and face-attached sketch extrusion joins: add the source to the
body, then pass it to the pattern. Other source types and pattern
families have their own backend support limits; a successful body
pattern does not prove that the same feature can be patterned.
A bounded composed Cylinder/Cone cutter can be patterned together.
Arbitrary intervening modifiers, copied-body histories and independent
multiple-source groups are not qualified. The optional feature() context
names history but is not required for these patterns.


For a vent, author one rectangle in the exact receiver's face sketch, not a
grid of duplicate rectangles when an associative feature pattern is desired:

```python
from cbpf import Anchor, Box, Faces, Rectangle2D, Sketch

plate = Box(120, 80, 4, anchor=Anchor.BOTTOM + Anchor.LEFT + Anchor.FRONT)
with Sketch("Vent", plane=plate.face(Faces.TOP)) as sketch:
    Rectangle2D(6, 14).move(x=21, y=19)

vent_cut = sketch.extrude(through_all=True)
plate = plate - vent_cut
plate = plate.rectangular_pattern(vent_cut, count=(6, 3), spacing=(16, 22))
```

This is one source cut followed by one feature pattern. The face sketch uses
the CAD face attachment frame, not an automatically centered face origin.
For this corner-anchored, unrotated plate on SolidCraft, the top sketch uses
the XY origin at the plate corner. Use positive offsets from that origin;
do not subtract half the plate dimensions. Other face orientations and
backend frames must be verified independently. A sketch pattern is a
separate useful operation when repeating planar geometry is actually intended.


## Composite TOP references

Use the actual body after its preceding features, not a calculated stack of
heights. For example, the catalog Bolted Flange first applies the bolt pattern,
then attaches its hub and finally drills the central bore:

```python
from cbpf import Anchor, Axis, Cylinder, Hole, half

flange_diameter_mm = 100
flange_thickness_mm = 10

hub_diameter_mm = 44
hub_height_mm = 16

bore_diameter_mm = 24
bolt_diameter_mm = 9
bolt_circle_mm = 70
bolt_count = 6

flange = Cylinder(d=flange_diameter_mm, h=flange_thickness_mm, anchor=Anchor.BOTTOM)

bolt_hole = Hole(d=bolt_diameter_mm, through_all=True).on(
    flange.top, x=half(bolt_circle_mm)
)
flange = flange + bolt_hole
flange = flange.circular_pattern(bolt_hole, count=bolt_count, axis=Axis.Z)

flange = flange + Cylinder(d=hub_diameter_mm, h=hub_height_mm).on(flange.top)

flange = flange + Hole(d=bore_diameter_mm, through_all=True).on(flange.top)
```

The exact authored receiver snapshot is retained in neutral IR. The backend
selects the unique highest outward planar support along the inherited local
TOP direction from actual topology, and uses associative CAD feature history.
A literal height sum is not a substitute. `face(Faces.TOP)` remains the
explicit unique-normal selector and does not choose the highest match.
Distinct equally high faces are ambiguous. Qualified cases cover bounded
Cartesian Box/Cylinder placement and joined-body TOP holes; arbitrary rotated
history, other composite datums and broader backend parity remain deferred.
CAD parameter edits follow the selected persistent support; automatic
reselection when an edit reverses the order of competing surfaces is not
qualified.

## Create-time Enum choices

Standard Python Enum members can select a branch in component build(). They are ordinary Python values, not editable CAD parameters. Only numeric dimensions actually used by the selected feature are published. Changing the enum choice requires authoring a new model; CAD feature suppression and configuration tables are separate contracts.

```python
from enum import Enum

from cbpf import Box, Edges, component


class CornerType(Enum):
    SHARP = "sharp"
    FILLET = "fillet"
    CHAMFER = "chamfer"


@component
class CornerBracket:
    inner_corner_type = CornerType.FILLET
    inner_corner_size_mm = 4

    def build(self):
        body = Box(60, 40, 12)
        match self.inner_corner_type:
            case CornerType.FILLET:
                body = body.fillet(self.inner_corner_size_mm, edges=Edges.VERTICAL)
            case CornerType.CHAMFER:
                body = body.chamfer(self.inner_corner_size_mm, edges=Edges.VERTICAL)
            case CornerType.SHARP:
                pass
            case _:
                raise ValueError("Invalid inner corner type")
        return body


model = CornerBracket(inner_corner_type=CornerType.CHAMFER)
```

## Composed edge selections and directed segment endpoints

Use `Edges.at_start("segment")` or `Edges.at_end("segment")` for the edge generated by the corresponding authored vertex of an extruded contour. In a closed contour, one segment's end is the next segment's start; `Edges.between(a, b)` selects their shared vertex. The same selectors and `Edges.from_vertices` can select surviving circular edges from off-axis vertices of a full-turn revolve.

For example, chamfer the outer rim of a turned ring without selecting the bore rim:

```python
from cbpf import Axis, Edges, Polygon2D, Sketch

with Sketch() as section:
    Polygon2D([("a", (0, 2)), ("b", (10, 2)),
               ("c", (10, 5)), ("d", (0, 5))])
body = section.revolve(axis=Axis.X)
model = body.chamfer(1, edges=Edges.from_vertices("d"))
```

Axis vertices, interrupted circular edges, partial revolutions and extrusion-cap selectors on revolutions are outside the supported scope. Combine semantic selections with `+`, including named and current face/axis selectors. A single fillet or chamfer resolves all members against the same receiver and deduplicates CAD edge indices. Unknown, removed or ambiguous members fail. Fixed XYZ point lists retain their separate coordinate-based selection behavior, not composition. MitCAD support remains limited to its established cases.

## Standard sketch planes

| Plane | Right (+u) | Up (+v) | Positive extrusion |
| --- | --- | --- | --- |
| XY | +X | +Y | +Z |
| XZ | +X | +Z | -Y |
| YZ | +Y | +Z | +X |

Left and Down reverse the local directions. They never mean global 3D translations. A right-handed frame requires normal = u cross v. For example, on XZ this local path rises in world +Z:

```text
       +v / +Z
       ^
       |     +---+
       |     |   |
       +-----+---+--> +u / +X
```

**Migration of older XZ models (S65 or earlier):** for a geometry-preserving XZ conversion, negate local v (including arc through/end and profile-pick v coordinates), swap Up/Down, and negate signed extrusion or swap explicit positive/negative direction. For a signed interval (lo, hi), use (-hi, -lo). Direction.BOTH is unchanged. Do not negate world coordinates, or remap attached or reference sketch frames. XY/YZ remain unchanged. Review geometry and saved parameter-edit behavior; do not silently repin old models.

### Positioning a single sketch

Use `Sketch(plane=Plane.XZ, origin=(x, y, z))` when you only need to
position one sketch. Add `rotation=(rx, ry, rz)` for fixed angles in
degrees about the owner axes. The origin can retain parameter
expressions. These arguments define the sketch frame directly; the
SolidCraft backend does not need a separate construction-plane feature.

```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial section", plane=Plane.XZ, origin=(12, 8, 0)) as section:
    Rectangle2D(4, 10).move(x=2, y=5)
body = section.revolve(axis=Axis.Z)
```

The revolution axis passes through the positioned sketch origin.
Use a reusable `ConstructionPlane` when several features share that
reference, when a mirror or extrusion uses it separately, or when
the plane must follow a parameter-dependent rotation. Do not replace
those references merely to reduce the number of features.

## Tangent edge propagation

By default fillet and chamfer modify exactly the selected edges. Add `tangent_chain=True` to request CAD edge propagation along smooth continuations, e.g. around a pre-existing inside-corner fillet. This is separate from composing explicit selections with +. Sharp joins stop the tangent chain. Feasibility depends on geometry; MitCAD does not yet support the opt-in. Production Forge relied on the CAD default of true, so opt in when migrating that behavior.

## Named operations

Fillet and chamfer accept an optional `name=` for the operation, not the body. `Edges.from_operation("outer_corner", faces=(Faces.FRONT, Faces.BACK))` selects current boundaries of exact generated faces adjoining either specified cardinal face. Omit faces to select all generated-face boundaries. Compose with +. Labels are exact and unique in the receiver history; no new meaning for Feature or feature patterns. The SolidCraft adapter captures exact generated face names only when referenced, and resolves current edge indices on demand. Missing/renamed/split lineage is rejected conservatively. General vertex identity, cut-generated topology, copy/join and Mitcad named operations are not qualified.

### Through-all cuts on body datums

Same-owner through-all subtraction may use a Box-derived top/bottom datum. Preserve the datum's local origin and axes; do not silently substitute a Face with a different frame. Other owner histories and unsupported moved literal support require an explicit Face or a separately qualified contract.

### Moving slots and repeating features

Fixed-direction straight slot features may move by symbolic X/Y offsets. Mirror handles contain only the reflected copies, while repeating pattern handles include the seed and generated instances. This avoids duplicate regions in mirror-of-mirror chains.

### Edges between named operations

`Edges.between` also accepts an earlier named modifier and an original profile segment, or two named modifiers. The backend intersects their exact observed current face lineages. Existing two-profile shared-vertex semantics remain unchanged; stale, colliding or nonadjacent provenance fails explicitly.

## Tube family

`Tube(d=40, wall=2, h=30)` uses an exact cylinder and CAD shell with both axial ends open. `RectTube(80, 50, 2, 30)` uses an exact box and CAD shell. `OvalTube(60, 40, 2, 30)` uses a true ellipse, extrusion and constant inward shell; it is not an approximation with two scaled ellipses. Use `Tube` for equal axes. All three retain the approved outer-bounds anchor convention; use the qualified examples for parameter-edit evidence. Consult the selected revision's Verification entries for measured geometry and saved-edit evidence; an API declaration alone does not establish that a case ran in the primary gate.

## Reusable drilling compositions

Compose placed Hole features using `+`, then copy, rotate and position the
complete intent before adding it to a receiver. The first entry is the pivot.
Each Hole feature retains its type, symbolic dimensions and authored order.

```python
from cbpf import Box, Hole, Vector

seat = Hole(d=6, direction=Vector(0, 0, -1)).at(0, 0, 0) + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(10, 0, 0)
model = Box(60, 40, 10, name="Plate") + seat.copy().at(0, -5, 5).rotate(z=90).move(x=5)
```

A group is not an independent body or a single named feature-pattern source.
Exact face-bound groups and symbolic rotation angles remain outside the established support.

## Historical and current cardinal datums

A cardinal Reference such as `base.front` is authored against that exact
immutable body intent. An explicit `face(Faces.FRONT)` requests a unique
CAD planar face and can fail when several parallel faces exist. Do not
substitute one for the other. The XZ base can retain its original front and
back even after later material changes:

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
body = body - sketch.extrude(2, dir=Direction.NEGATIVE)
```

On this XZ base the front is at Y=-depth_mm and the back at Y=0.
The marks cut the current material receiver, not a recreated base body.
XY and YZ normal-axis caps follow their authored signed extrusion extents.
Exact side supports are available for single unpatterned rectangle,
rounded rectangle and circle profiles. Literal rigid rotation carries the
authored frame. For bounded extrusion-derived unions with matching support
normals, a current-body datum uses the exact symbolic outer support of both
operands and can switch supports after a saved edit. This differs from
a historical owner datum and the highest-face selection described above.

General contour-side extrema, arbitrary cut/intersection extrema, symbolic
angular bases and unsupported attached/rotated combinations must fail
rather than invent a frozen numeric support. The HUB75 Center Coupler is
qualified using historical XZ cap datums and saved size edits;
CAD configuration tables remain a separate capability.

## Plastic part features

Apply `Boss`, `Lip`, `Rest` or `SnapFit` using `body + feature.at(x, y, z)`.
Absolute placement is literal owner XYZ, and feature dimensions may be
symbolic. The inner-bottom Boss placement uses the exact shell
face and literal owner XY coordinates, not arbitrary local sketch offsets:

```python
from cbpf import BOTTOM, Boss, Box, Faces

wall_mm = 2
boss_height_mm = 4
tray = Box(95, 66, 24, anchor=BOTTOM).shell(wall_mm, open=Faces.TOP)
tray = tray + Boss(d=6, h=boss_height_mm, hole_d=2.5).on(
    tray.face(Faces.INNER_BOTTOM), x=-39, y=-24.5
)
```

Each successive Boss binds the current receiver. Other face-relative plastic
operations and symbolic placement coordinates are not currently supported.

## Configurations and feature suppression

Configure the final authored root, after its geometry has been defined.
Use a manual configuration table for named variants:

```python
from cbpf import BOTTOM, Box, Cylinder, Parameter, feature

size_mm = Parameter("size_mm", 80)
installed = Parameter("installed", 0, unit="")
body = Box(size_mm, 20, 4 + installed * 2, anchor=BOTTOM, name="Plate")
cutter = Cylinder(d=5, h=20)
with feature("panel_pin") as pin:
    body = body - cutter
body.configure(
    active="Medium",
    columns=(size_mm, installed, pin),
    rows={
        "Small": (60, 0, True),
        "Medium": (80, 0, True),
        "Large": (100, 0, False),
    },
    drives={"Installed": (installed, 1)},
)
```

Columns refer to the exact editable parameter or named history feature.
Numeric cells use the parameter's declared display unit; CAD expression
strings are also accepted subject to backend validation. True in a feature
column means suppressed; False means enabled. A drive starts disabled and
overrides one parameter when enabled; activation applies the selected row
and the current drive state, without rerunning the Python model.
Use `with feature("panel_pin", suppressed=True):` for one initially
suppressed cut without a table.

For reusable components configure the completed document root, not the
component build() method. A completed component or occurrence supports
`feature("panel_pin")`; use `model.child("Right").feature("panel_pin")`
for a selected child. Linked occurrences share their definition's feature
history; independent suppression requires independent definitions.
CAD timeline joins, multi-operation feature groups, MitCAD configuration,
and GUI automation are outside this scope. Check the matching qualification before consuming this revision.

### Automatically suppress a cut below a length

When an opening cannot fit in a short part, keep the pattern count
positive and suppress its applied cut rather than requesting zero
pattern instances. Use the exact applied cutter, an editable length
input and the threshold. For example:

After creating a Box with an editable `size_mm` input, subtract a
Cylinder as `model = body - cutter`. Declare the threshold with
`model.feature_suppress_when(cutter, size_mm, below=60)` and change
the input with `model.set(size_mm=50)`. The complete cut-switch example
is available in the API Reference.

Below the threshold the cut is suppressed; at or above it the CAD
cut is restored. The supported sheet case permits independent
definitions and parameter-free fixed length expressions without
creating an editable input. Parameter-dependent derived drivers and
combining automatic switches with manual configurations remain
outside the established contract. See the API reference for the
exact solid and sheet history limits.


## Explicit manufacturing compensation and component profiles

Use `grow` and `shrink` on an individual nominal size. A correction is
per affected side; the default `faces=2` changes the total width or
diameter by twice the correction. Use `faces=1` for a single surface.
This is scalar arithmetic, not a shape offset or a printer tolerance.

```python
from cbpf import Box, Compensation, shrink

PRINT = Compensation(fixed=0.1)
width_mm = 100
Box(shrink(width_mm, PRINT), 50, 20)
```

Here the initial width is 99.8 mm; the nominal remains editable.
A relative policy can be bounded with `minimum` and `maximum`, in mm
per side. Functional clearance is a design input, separate from the
process correction. Do not prescribe universal compensation values.

For reusable components, declare a typed profile explicitly on the class.
The factory binds the selected profile before build (after construction).
A complete profile replaces all fields; individual with_* methods preserve
the others. Material and appearance retain their existing final-body
defaults, and compensation is used only at explicit scalar calls.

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

Only `diameter_mm` is published as the editable input; the fixed policy
does not introduce another parameter. Child definitions are independent.
A completed component cannot be retroactively compensated. Select a new
factory variant instead. Examples demonstrate the API, not a joiner
library or a measured physical calibration.

The complete examples [pin/socket](../../examples/compensated_pin_socket/model.py)
and [dovetail](../../examples/compensated_dovetail/model.py) illustrate ordinary
model-authored geometry. The first budgets a 0.15 mm functional radial gap
plus 0.05 mm external and 0.10 mm internal process corrections. The
second converts the desired normal flank gap to the horizontal correction
using a slope factor; it does not offset unrelated surfaces.

## Check the selected revision

- `snapshot/step0083` and later contain the installable library at their root.
  Keep older commit-based subdirectory pins if maintaining an older consumer.
- Read the matching generated API, authoring examples and qualification
  evidence. The source-only path and simulated connector do not demonstrate
  measured CAD geometry.
- Check actual saved parameters, geometry and persistence against independent
  expectations for a new model. A successful command alone is not validation.
