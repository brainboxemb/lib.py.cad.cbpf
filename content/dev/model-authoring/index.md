---
title: "Model Authoring Guide"
---

## 1. Purpose and reading order

This handbook explains how to turn mechanical design intent into a
maintainable parametric CBPF model. It is for model designers and agents
writing models, not for developers implementing the CAD adapter.

Start with the design method in chapters 2–5. Use chapters 6–12 to choose
the construction appropriate to the part. Chapter 13 explains how to
establish that the resulting model works.

| Resource | Use it to answer |
| --- | --- |
| This guide | How should I construct the model? |
| [Public API](../../api/modeling/) | Which operations, arguments and limitations apply? |
| [Examples](../../examples/) | What does an executable model look like? |
| [Specifications](specifications/) | What behavior is required? |
| [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/docs/dhf/verification/authoring.md) | How is that behavior checked? |
| [Changelog](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/CHANGELOG.md) | What changed between revisions? |

Use the API, examples and evidence for the **same revision** as the
installed library. SolidCraft is the established CAD backend; MitCAD is
experimental. The API can describe an operation without establishing
that every combination is supported by a particular backend.

## 2. Modeling principles

### Design before coding

1. Identify the physical part, its function and manufacturing process.
2. Choose functional datums, contact surfaces and independent dimensions.
3. Establish clearance, fit, minimum thickness and the material envelope.
4. Choose the simplest construction that preserves those relationships.
5. Define finishing features and repetition after the base geometry.
6. Verify the default part and representative parameter changes.

For an adjustable mounting plate, for example, the mating face and
mounting-hole pitch matter more than the absolute positions of every
corner. Derive corner coordinates from the plate dimensions and place
holes from the mating datum. A change to the width should not require
editing several unrelated coordinates.

### Express intent, not the CAD command stream

Use a primitive for a simple block or cylinder, a sketch for a
dimensioned section, a feature for a manufacturing operation, and a
component for a separate physical part. Use the existing placement,
reference and pattern operations instead of reimplementing them as
coordinate calculations. A separate construction plane must serve a
reference purpose; it is not a mandatory intermediate step.

CBPF executes trusted Python once to construct the model intent. The
library resolves parameters and produces CAD operations. The CAD backend
owns topology. Do not write raw SolidCraft commands, guess face indices
or use private library objects in an ordinary model.

Prefer a clear construction order. Fewer commands alone do not prove a
better design; the resulting geometry, editability and readability
matter. When a requested construction is unsupported, report the exact
limitation instead of silently freezing dimensions or approximating
the part.

## 3. Model structure

### A small standalone model

Declare independent dimensions first, derive dependent values next, and
then construct the part. Keep composing the same body as material is
added or removed.

<!-- model-example: basic-plate -->
```python
from cbpf import Anchor, Box, Hole

length_mm = 100
width_mm = 60
thickness_mm = 10
bore_diameter_mm = 8

plate = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM)
plate = plate + Hole(d=bore_diameter_mm, through_all=True).on(plate.top)
```

The plate and bore dimensions are separate design inputs. The hole
belongs to the current plate, not an unrelated cylinder at a calculated
height. A constructor creates geometry, a placement method positions
it, and a Boolean operation combines material. These are distinct
decisions. Use parentheses for nontrivial Boolean expressions.

Forge collects the final unconsumed geometry roots. Use an explicit
`model = ...` when selecting a particular function or component root.

### Functions, classes and reuse

Use functions for small parameterized constructions. An explicitly
selected function call supports automatic binding of its reachable
numeric inputs. Use a component class when the part has a physical
identity, reusable construction and a meaningful set of parameters.

<!-- model-example: component-plate -->
```python
from cbpf import Box, component

@component
class Plate:
    width_mm = 60
    thickness_mm = 6

    def build(self):
        return Box(self.width_mm, self.width_mm / 2, self.thickness_mm)

model = Plate()
```

Read the [component factory contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/components/decorator.yml)
for root binding, linked definitions and property variants. Use meaningful
names for physical parts; helper names should describe a construction
step. Reuse an existing model only when it represents the same physical
design, not merely because the shapes resemble each other.

### Reusable files and host setup

Separate reusable parts and assemblies into ordinary Python modules.
A flat model library can use a single file per component without a
package installation. Configure the host's import paths before loading:

~~~python
from cbpf.forge import Forge

forge = Forge()
forge.set_import_paths(["models/**/cbpf"])
model = forge.load_file_model("model.py")
~~~

Use distinct module names. Search follows the configured order; avoid
collisions and do not depend on accidental import paths. Host paths are
relative to the configuration working directory unless absolute.
The host executes trusted Python, not sandboxed or concurrent project
isolation. Embedded source-only compilation does not gain filesystem
access. For installation and CLI usage, see the [repository README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/README.md).

## 4. Parameters and units

### Independent inputs and derived values

Expose dimensions a designer genuinely needs to change. Derive other
values rather than making them independent CAD parameters.

| Form | Intent |
| --- | --- |
| `width_mm = 60` | Reachable public numeric input |
| `radius_mm = width_mm / 2` | Dependent expression |
| `Parameter("radius_mm", width_mm / 2)` | Explicit named dependent parameter |
| `WALL_MM = 2` | Fixed design constant |
| `_count = 3` | Internal Python value |
| `num(width_mm)` | Concrete value at authoring time; dependency lost at this use |

Use unit-bearing names: mm for lengths, deg for angles and count or
ratio for dimensionless quantities. The canonical geometry units are
millimeters and degrees. See [Parameter](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/parameters/parameter.yml)
and [num](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/parameters/num.yml) for explicit binding,
conversion and evaluation.

For an imported component, the selected root's reachable public numeric
fields or constructor inputs may become editable. Ordinary numeric
child defaults stay fixed; passed parent expressions remain linked.
Explicit Parameter inputs can expose independent child dimensions.
Imported plain numbers have ordinary Python semantics, not automatic
suffix-based conversion in the selected source.

### Keep saved edits associative

A saved CAD parameter change does not rerun Python control flow.
Do not use float, int or num to make a geometric dependency fit a
Python loop or condition. Use symbolic arithmetic and the supported
[cadmath operations](../../api/modeling/cadmath/). A variable pattern
count belongs in a CAD pattern, not a Python loop over a computed count.

Use ordinary Python Enum choices for construction-time alternatives
such as choosing a round or beveled corner. The choice is not an
editable CAD parameter. For changes within a saved model, use the
configuration and suppression mechanisms in chapter 11.

## 5. Coordinate systems and references

### Standard sketch planes

Choose a consistent owner coordinate system. In a sketch, the first
coordinate is local u (right) and the second is local v (up).
The right-handed normal is u cross v.

| Plane | Right (+u) | Up (+v) | Positive extrusion |
| --- | --- | --- | --- |
| XY | +X | +Y | +Z |
| XZ | +X | +Z | -Y |
| YZ | +Y | +Z | +X |

Left and Down reverse local directions, not global 3D axes.

```text
XZ sketch
       +v / +Z
       ^
       |     +---+
       |     |   |
       +-----+---+--> +u / +X
normal: -Y
```

Use an [Anchor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/geometry/anchor.yml) to locate a
primitive relative to a functional datum. Distinguish the relative
displacement of [move](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/transformations/move.yml)
from the absolute placement of [at](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/transformations/at.yml).
Rotation uses the authored origin as its pivot, not an arbitrary
geometric center.

### References and placement

Choose the reference that represents the intended physical relationship.

| Intended relationship | Preferred construction |
| --- | --- |
| Place geometry at a known coordinate | `at` or `move` |
| Place a part against a support | `on` |
| Match parallel datums | `align` |
| Mate two authored reference frames | `attach` |
| Select an actual planar face | `face(Faces.TOP)`, or another face direction |

A cardinal [Reference](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/geometry/reference.yml)
belongs to the exact authored body version. A historical reference
can deliberately retain the original extrusion datum after a later
join or cut. A current-body reference can instead follow supported
outer extents. A Face selects actual topology and may fail if several
faces match. Do not substitute one for the other without checking the
coordinate frame.

Use the actual current support rather than adding up stack heights.
For example, after joining a hub to a flange, drill the current
`flange.top` if that is the intended support. The
[reference contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/geometry/reference.yml),
[Face selection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/shape3d/face.yml) and
[Hole placement](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/primitives3d/hole-on.yml) describe
the supported body histories. Do not assume arbitrary rotated or cut
bodies have qualified extrema or automatically reselect competing faces.

### Positioning a single sketch

A standard sketch plane, an offset, an explicit origin and an actual
body reference cover many construction tasks. Choose a reusable
ConstructionPlane only when the design requires a separate datum.

| Need | Choose |
| --- | --- |
| Principal section at origin | Standard Plane |
| Parallel section at signed normal distance | Sketch offset |
| One section at owner XYZ, optionally rotated by fixed angles | Sketch origin and rotation |
| Section follows existing body geometry | Supported body Reference or Face |
| Shared datum for independent features, mirror or extrusion end | ConstructionPlane |
| Editable oblique section orientation, when required | ConstructionPlane |

For a radial section away from the origin:

<!-- model-example: radial-section -->
```python
from cbpf import Axis, Plane, Rectangle2D, Sketch

with Sketch("Radial section", plane=Plane.XZ, origin=(12, 8, 0)) as section:
    Rectangle2D(4, 10).move(x=2, y=5)
body = section.revolve(axis=Axis.Z)
```

The axis passes through the sketch origin. Direct sketch origins can be
symbolic; direct rotation angles must be fixed. If a diagonal feature
does not intrinsically require an editable sketch frame, consider
constructing its section on a standard plane, extruding it and
positioning the completed solid with an associative rotation. Verify
that the same geometry and edits are preserved; this can trade
reference features for body placement operations.

See [Sketch](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/sketch/sketch.yml),
[ConstructionPlane](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/geometry/constructionplane.yml)
and [body rotation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/transformations/rotate.yml).
Do not combine a custom plane with the separate origin, rotation or
offset arguments.

## 6. Sketch modeling

### Choose a profile

A sketch is a work area for planar geometry; it is not material.
Use rectangles, circles and slots where they describe the section
directly. Use Path2D for connected dimension-driven profiles, and
Polygon2D for genuinely point-defined contours. Name significant
segments and vertices when later operations depend on them.

<!-- model-example: profile-selection -->
```python
from cbpf import Circle2D, Rectangle2D, Sketch

with Sketch("Plate section") as section:
    Rectangle2D(60, 40)
    Circle2D(d=8)
body = section.extrude(10, profiles=[(-20, 0)])
```

The point (-20, 0) identifies the plate material outside the bore.
For nested regions, check which material region is selected; do not
assume that every arrangement of closed curves is supported. Use
[profile selection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/sketch/select.yml) and the
[extrusion contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/extrude-sketch.yml).
Complete a sketch before applying an operation; do not nest or reopen
sketch contexts.

### Curves, dimensions and repetition

Keep relationships in symbolic dimensions rather than expanding every
vertex by hand. A connected contour should be understandable from its
straight sections, arcs and corner treatments. Select the construction
that expresses the design without introducing unnecessary constraints
or geometry.

Use the documented [2D primitives](../../api/modeling/primitives2d/)
and [sketch operations](../../api/modeling/sketch/). Do not assume an
arbitrary geometric constraint, open chain or patterned profile is
supported merely because an equivalent SolidCraft UI operation exists.

## 7. Solid modeling

### Choose the material-producing operation

| Design | Construction |
| --- | --- |
| Basic rectangular or cylindrical part | Box or Cylinder |
| Constant cross-section | Extrude |
| Turned or axisymmetric part | Revolve |
| Transition between two parallel sections | Loft |
| Combination or removal of material | Boolean join, cut or intersection |

See [solid primitives](../../api/modeling/primitives3d/) and
[solid features](../../api/modeling/features/). Use Tube, RectTube or
OvalTube for their intended hollow sections rather than manually
approximating the wall. OvalTube uses a true ellipse and constant wall.

### Extrusion direction and extent

Measure extrusion distances along the sketch normal. Direction.BOTH
means total thickness, divided equally about the sketch. For example,
10 mm in BOTH extends 5 mm on each side.

Choose a finite, symmetric, interval or supported reference-bound
extent according to the actual material relationship. For through
cuts, use the supported current receiver datum or face and subtract
the exact through-all tool. Do not create an arbitrary long solid
where a through cut expresses the intent. See the full
[extent and region contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/extrude-sketch.yml)
for start offsets, ToObject, To Next, profile selection and taper.

### Revolution and composition

Use a principal axis when it lies in the profile plane and represents
the intended turning axis. Use an AxisLine for a genuinely offset
axis. The [revolve contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/revolve.yml)
defines coplanarity and supported angles.

Keep independent physical parts separate. A Boolean union creates
one material result, not a mechanical assembly. An extruded slot
profile can be a positive key or a negative cutting tool; the
operation determines which. See the [Boolean contracts](../../api/modeling/booleans/).

## 8. Feature modeling

### Manufacturing features

Select Hole for a hole feature, Shell for a hollow wall, Draft for
inclined faces and fillet or chamfer for an edge treatment. Prefer
their documented intent over reconstructing the equivalent solid.

Apply a placed Hole using `+`; it is target-dependent, not a solid
cutter. Subtract an ordinary cylinder or extruded tool using `-`.
Use the correct hole subtype for a counterbore, countersink or
thread. See the [Hole family](../../api/modeling/primitives3d/).

For repeated compound drilling, compose the placed Hole intents,
then position or copy the group before application. The first entry
is the pivot. A group is not an independent body or a single pattern
source. See [hole composition](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/primitives3d/hole-compose.yml).

### Edge selection and finishing order

Select the geometry that represents the functional edge. Prefer
semantic face/axis selectors, original named profile segments or
named feature boundaries over fixed points. Do not guess backend
indices. A feature must act on the surviving geometry of the actual
receiver; ambiguous selections must fail rather than choose an
unrelated edge.

Use [Edges](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/geometry/edges.yml) to choose supported
compositions of selectors. Use the name of a modifier when a later
operation depends on its generated boundary. The name belongs to the
operation, not the body. An original profile selector and a generated
edge selector express different relationships.

By default, fillet and chamfer modify the selected edges only.
Request tangent_chain explicitly when smooth continuations are part
of the intended treatment. Sharp joins stop that propagation.
See [Fillet](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/fillet.yml),
[Chamfer](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/chamfer.yml) and
[Draft](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/draft.yml) for applicable limits.

## 9. Repetition and symmetry

### Repeat an applied operation, not a body

Decide what repeats before selecting a pattern.

| Repeated object | Intent |
| --- | --- |
| Sketch entities | Repeated planar geometry |
| Applied feature or tool | Repeat material addition or removal on one body |
| Entire body | Independent copies of solid geometry |
| Component occurrence | Linked part placement in an assembly |

For four mounting holes, define and apply one hole, then repeat
that exact source:

<!-- model-example: hole-pattern -->
```python
from cbpf import Anchor, Box, Hole

plate = Box(100, 60, 10, anchor=Anchor.BOTTOM)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
```

The count includes the seed. Without a source argument, a body
pattern copies the entire body. Retain the exact source handle;
an equivalent newly created tool is not the applied operation.
For a vent, define and subtract one sketch extrusion and repeat
the same tool rather than drawing a grid of separate rectangles
when a feature pattern is intended.

Use a dimension-derived count or extent when the design requires
editable repetition. The mounting rail example demonstrates how to
count complete openings rather than complete repeat units. See the
[rectangular pattern contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/shape-rectangular-pattern.yml)
and [mounting rail example](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/examples/mounting_rail_m8/model.py).

Mirror when the design has a symmetry reference. Distinguish the
reflected copies from a pattern containing the seed and copies.
Use the [mirror contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/transformations/mirror.yml)
and [sketch mirror](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/sketch/mirror.yml) for the
supported receivers and resulting handles. Do not infer support for
an arbitrary feature from a successful body pattern.

## 10. Components and assemblies

### Physical identity

A component defines a reusable part; an occurrence places that
definition in an assembly. Independent factory calls create
independent definitions. Use instance() for compatible linked
placements starting at their own origin, or copy() when starting
from an existing occurrence pose is appropriate.

Choose an assembly for distinct physical parts. Use local part
coordinates and place the occurrences from functional datums.
Do not model assembly gaps by modifying the shape of the part.

| Operation | Solid geometry | Component or occurrence |
| --- | --- | --- |
| at / move / rotate | New positioned shape | Placement of the instance |
| on / align | Geometric datum placement | Occurrence datum placement |
| attach | Geometric frame mating | Supported mechanical joint |
| copy | Independent solid | Linked occurrence |

See [component and assembly contracts](../../api/modeling/components/)
for ownership, supported linked placements and mechanical joints.
A supported revolute joint is a mechanical relationship, not simply
a convenient way to locate another part. Use on or align if no
joint is intended.

### Appearance, drawings and exploded views

Select material and appearance through the supported component or
shape properties. Keep drawing views and annotations distinct from
the model's geometry. An exploded view is presentation, not an
alternative physical assembly: create the assembled model first,
then select its named exploded view.

See [exploded views](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/components/with-exploded-view.yml)
and the [drawing operations](../../api/modeling/components/).

## 11. Configurations and feature suppression

Choose a saved configuration when variants belong to the same
parametric model. Choose a Python Enum when the construction itself
changes before the model is built. Keep those two mechanisms separate.

Define a configuration on the completed root. Its columns identify
actual parameters or named history features. In a feature column,
True means suppressed and False means enabled. Drives override their
associated parameter when enabled; selecting a row does not rerun
Python.

See the [shape configuration contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/shape3d/configure.yml)
and [component configuration contract](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/components/configure.yml)
for executable usage and supported histories. Linked occurrences share
the definition's feature history; independent suppression requires
independent definitions.

If a short part cannot contain an opening, suppress the applied cut
below the required length rather than request a zero-instance pattern.
Use the exact cut source and the supported threshold input. See
[feature_suppress_when](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/shape3d/feature-suppress-when.yml)
for threshold direction and combination limits.

## 12. Specialized modeling

### Sheet metal

Construct the initial sheet blank from a completed, unshifted and
unrotated XY sketch containing one closed profile. Define thickness and bend radius before flanges, folds or hems.
A sheet blank and an ordinary extrusion have different intent.
Preserve the manufacturing features needed for a flat pattern.
See [sheet metal](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/sheet-metal.yml) and
the related [features](../../api/modeling/features/).

### Plastic parts

Establish wall thickness, support surfaces, assembly clearance and
manufacturing direction first. Use Boss, Lip, Rest or SnapFit for
their supported purposes. Apply each feature to the intended current
receiver. Do not assume that every feature supports arbitrary
face-local placement or symbolic coordinates. See
[plastic placement](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/features/plastic-on.yml) and
the individual feature contracts.

### Manufacturing compensation

Keep nominal dimensions, design clearance and process correction
separate. grow and shrink adjust scalar dimensions per affected side,
not the complete shape. A 0.1 mm correction on two sides changes
the total dimension by 0.2 mm. Do not prescribe a universal printer
compensation.

For a reusable component, declare its property profile explicitly
and apply compensation only to dimensions that require it. Selecting
a profile does not automatically offset geometry or propagate a
correction to children. See
[Compensation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/parameters/compensation.yml),
[component properties](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/api/modeling/components/component-properties.yml)
and the [pin/socket](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/examples/compensated_pin_socket/model.py)
and [dovetail](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/examples/compensated_dovetail/model.py) examples.

## 13. Model verification

### Establish independent expectations

Verify the physical design, not just successful execution.

| Check | Expected evidence |
| --- | --- |
| Source and construction | Understandable operations, correct receiver and reference ownership |
| Parameters | Exactly the intended independent inputs and derived dependencies |
| Geometry | Independent dimensions, volume, body count and closed solids |
| Relationships | Functional fit, datums, contact and clearance |
| Editable model | Representative size/count/configuration changes and restoration |
| Persistence | Save and reopen without losing geometry or relationships |

Choose expected values from the design, measurements or independent
reference geometry. Do not copy observed model values into the
acceptance criteria simply to make a test pass. CAD validation is
not proof of physical fit, load capacity or manufacturing quality.

Use the [verification guidance](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/928937c59a9fb01b8537c7e97be6fa7c65012a38/docs/dhf/verification/authoring.md) and
executable examples for the selected revision. Successful source
compilation or simulated execution alone does not establish measured
SolidCraft geometry. A new combination may require its own evidence.

### Check the selected revision

Pin an accepted revision or snapshot. Review the matching API and
examples before using a feature; do not silently repin an old model.
Historical XZ conventions changed after S65. If maintaining such an
older model, use the
[previous guide's migration instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c2ed817eb0546ad54f677dcaccca1d9f979dae20/docs/dhf/model-authoring.md#standard-sketch-planes)
and verify the geometry and saved edits. Historical migration is not
part of current sketch semantics.

