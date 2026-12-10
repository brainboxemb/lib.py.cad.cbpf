---
title: "Components"
---


## Reference {#modeling-api}

Step: **step0136**

Source revision: `a19066c8ed1aa2f5c73c72d06710e8d18372894f`

Qualification: **Candidate — passed; not an accepted release**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Components — Standalone calls

#### Assembly {#components-assembly}

**Constructor** — Define a named assembly of component occurrences.

**Usage**

Author two linked boards in a named assembly.

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    board.copy(name="Second").at(x=80)
```

**Syntax**

```python
Assembly(name, *, occurrence_name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | User-facing assembly definition name.  |
| occurrence_name | str &#124; None | — | None | Optional first occurrence label.  |

**Returns:** Assembly. The named assembly definition.

**Behavior and limitations**

Use an Assembly context to collect component occurrences and nested assemblies under one name. Their geometry remains separate; neither Boolean union nor mechanical joints are created automatically.

**Hierarchy.** Adding sibling components or assemblies creates an unnamed selection. A chain of additions remains flat rather than creating a separate assembly for each +. Named assemblies preserve their hierarchy.

To move or copy a group as one reusable unit, define a named assembly with a context or the assembly decorator. Named assemblies support the same placement and linked-copy operations as components.

**Complete examples**

**Static assembly context**

```python
from cbpf import Assembly, Box, Component

with Assembly("Frame") as model:
    with Component("Board") as board:
        Box(60, 40, 10)
    other = board.copy(name="Second")
    other.at(x=80)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_context/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.assembly/1.json)

#### assembly {#components-assembly-decorator}

**Decorator** — Turn a class with build() into a named assembly factory.

**Usage**

Compose reusable linked component occurrences.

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

**Syntax**

```python
assembly(cls=None, *, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| cls | type &#124; None | — | None | Model class with build().  |
| name | str &#124; None | — | None | Optional definition name.  |

**Returns:** Assembly. The decorator returns a factory; calling it returns a completed named Assembly.

**Behavior and limitations**

Decorate a class whose build() creates local component occurrences. Return None to retain the local members, return one local member, or return their complete local composition. The resulting named assembly is a reusable hierarchy that may contain other named assemblies. It does not create mechanical joints automatically.

**Parameters.** Explicitly selected local and imported factories use the component root parameter binding. Child defaults remain fixed unless explicitly published.

**Reuse and variants.** The callable factory also exposes instance(), with_material() and with_appearance(). Reuse compatible definitions within the same owning context with instance(); each occurrence starts at the origin without rotation. Use copy() to inherit an existing occurrence's pose. Presentation variants are separate callable factories, and their defaults do not override independently owned child geometry.

**Complete examples**

**Static assembly decorator**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.assembly-decorator/1.json)

#### Component {#components-component}

**Constructor** — Define a named component containing separate bodies.

**Usage**

Author a bracket with two independent solids.

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)
```

**Syntax**

```python
Component(name, *, occurrence_name=None, material=None, appearance=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | User-facing component name.  |
| occurrence_name | str &#124; None | — | None | Optional first occurrence label.  |
| material | MaterialIR &#124; None | — | None | Optional default physical material.  |
| appearance | str &#124; None | — | None | Optional default RGB appearance.  |

**Returns:** Component. The completed component definition.

**Behavior and limitations**

Use a Component context to collect solids and child components in its local coordinate system. Bodies remain independent unless you explicitly join them with a Boolean operation.

A component may contain multiple sheet-metal and solid bodies. Each sheet retains its own sheet rule, operation history and flat pattern.

**Placement.** The first occurrence starts at the origin with no rotation. Use occurrence_name to give it a distinct label. Grounding is not supported by this constructor.

**Properties.** Optional material and appearance supply defaults for directly owned final bodies. They do not automatically change independently owned child geometry.

**Complete examples**

**Component context**

```python
from cbpf import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.component/1.json)

#### ComponentProperties {#components-component-properties}

**Constructor** — Collect material, appearance and compensation in a reusable profile.

**Usage**

Create a printed variant without changing its original factory.

```python
from cbpf import Compensation, ComponentProperties, Material

PRINT = ComponentProperties(
    material=Material("PETG", density_g_cm3=1.27),
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
# PrintedPin = Pin.with_properties(PRINT)
```

**Syntax**

```python
ComponentProperties(*, material=None, appearance=None, compensation=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| material | MaterialIR &#124; None | — | None | Default physical material, or None.  |
| appearance | str &#124; None | — | None | Opaque RGB or Red/Blue, or None.  |
| compensation | Compensation &#124; None | — | None | Per-side policy; None means no correction.  |

**Returns:** ComponentProperties. Immutable complete component profile.

**Behavior and limitations**

Create an immutable profile of component properties. Declare properties = ComponentProperties() on a decorated model class to opt in.

**Variants.** Factory with_properties(profile) replaces all fields. with_material, with_appearance and with_compensation each replace only one property and retain the other fields.

**Geometry and appearance.** Material and appearance retain their normal presentation behavior. Compensation is a per-side dimensional correction that affects only dimensions explicitly adjusted in build(). It does not automatically modify geometry, propagate to children or introduce a CAD parameter. Omit compensation for zero correction.

**Complete examples**

**Component profile and explicit compensated width**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_properties/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_properties/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_properties/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.component-properties/1.json)

#### component {#components-decorator}

**Decorator** — Turn a class with build() into a reusable component factory.

**Usage**

Declare and author a bracket.

```python
from cbpf import Box, component

@component
class Bracket:
    def build(self):
        return Box(60, 40, 10)

Bracket()
```

Reuse an immutable red definition with independent placements.

```python
from cbpf import Box, component

@component
class Part:
    def build(self):
        return Box(10, 6, 4)

RedPart = Part.with_appearance("Red")
left = RedPart.instance().at(x=-40)
right = RedPart.instance().at(x=40)
```

**Syntax**

```python
component(cls=None, *, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| cls | type &#124; None | — | None | Model class with build().  |
| name | str &#124; None | — | None | Optional definition name.  |

**Returns:** Component. The decorator returns a factory; calling it returns a completed Component.

**Behavior and limitations**

Decorate a model class with component. Calling the decorated class creates a fresh component definition. In build(), create local geometry and return None to retain independent roots, or return the single locally authored final Shape.

**Model parameters.** When a factory call is explicitly selected as the model root, its reachable public numeric constructor arguments or plain class fields become editable inputs. This works for local classes, imported classes, qualified module calls and import aliases. The root binding is retained through supported presentation and property variants. Helper and child calls outside that selected root keep numeric inputs fixed; existing parameter expressions retain their dependencies. Inherited class fields are resolved without modifying the class. Explicit Parameter inputs can expose independent child dimensions.

**Create-time choices.** Python Enum and IntEnum members retain their identity in defaults, overrides and constructors. Only the chosen branch creates geometry. An enum choice does not create an editable CAD parameter.

**Names.** The optional decorator name sets the component definition name. The name supplied when calling the factory labels its occurrence.

**Independent and linked definitions.** Ordinary Part() calls create separate definitions. Use Part.instance() to reuse a compatible definition within one owning context. Repeated compatible instance calls start each occurrence at the origin with no rotation. In contrast, copy() starts at the source occurrence's pose.

Reuse depends on literal types, defaults, immutable tuples, enums, presentation properties and the identities of parameter bindings. Mutable or custom arguments and variadic constructors are not supported for instance reuse. An explicitly selected model = Part.instance(...) root also retains editable parameter binding, including imported and variant factories. That editable root is independent of earlier fixed instances.

**Property profiles.** Declare properties = ComponentProperties() on the class to opt in. In build(), read self.properties.compensation and explicitly apply grow or shrink to the dimensions requiring correction. with_properties(profile) replaces the entire profile; with_compensation(policy) changes only the correction. The other with_* methods retain the remaining fields.

The selected profile is bound after __init__ and before build(). Property variants assigned to model or called as a direct factory chain retain standalone root parameter binding. A class that has not opted in can use grouped presentation but cannot select a nonzero compensation policy. Compensation does not automatically alter geometry, propagate to children or create additional CAD parameters.

**Presentation variants.** The factory methods with_material(Material) and with_appearance(color) return new callable variants without building geometry or changing the original. Colors accept opaque #RRGGBB and the names Red and Blue without case sensitivity. Distinct presentation variants create distinct definitions. These factory methods do not change the behavior of presentation methods on completed components.

**Complete examples**

**Component decorator**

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

**Editable class-based plate**

```python
from cbpf import Box, component


@component
class Plate:
    width_mm = 60
    depth_mm = 40
    height_mm = 10

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
```

**Explicit fresh instances**

```python
from cbpf import Box, component

@component
class Part:
    def build(self):
        return Box(10, 6, 4)

RedPart = Part.with_appearance("Red")
left = RedPart.instance().at(x=-40)
right = RedPart.instance().at(x=40)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.decorator/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.decorator/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.decorator/3.json)

#### DrawingDimension {#components-drawing-dimension}

**Constructor** — Define an associative drawing dimension.

**Usage**

For an 80 mm wide centered plate, select its two parallel side faces. Pass the value through Component.with_drawing(dimensions=...). The faces, linear and radial factories below are shorter ways to express a particular kind.

```python
from cbpf import DrawingDimension

width = DrawingDimension(
    "front", "faces", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
```

**Syntax**

```python
DrawingDimension(view, kind, a=None, b=None, edge=None, direction='aligned', diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| kind | str | — | Required | Dimension kind: linear, faces or radial. Linear/faces require a and b; radial requires edge.  |
| a | XYZ &#124; None | — | None | First model-space XYZ pick for a linear or face dimension.  |
| b | XYZ &#124; None | — | None | Second model-space XYZ pick for a linear or face dimension.  |
| edge | XYZ &#124; None | — | None | Model-space XYZ pick on a circular edge for a radial dimension.  |
| direction | str | — | aligned | Dimension orientation: aligned, horizontal or vertical (linear and face dimensions).  |
| diameter | bool &#124; None | — | None | For a radial dimension: request diameter (True), radius (False), or use the SolidCraft default (None).  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Describe a measurement to include in a drawing of the completed model. Select the front, top, right or iso view.

**Measurement type.** Use linear for two model points, faces for two parallel planar faces, or radial for a circular edge seen face-on. Linear and faces require a and b and accept aligned, horizontal or vertical direction. Radial requires edge instead and can request radius or diameter. The selection coordinates refer to the 3D model, not to the drawing sheet.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

The definition records an annotation; it does not change model geometry. Pass it to with_drawing(dimensions=...). The linear(), faces() and radial() factories provide shorter forms for the corresponding measurements.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-dimension/1.json)

#### DrawingNote {#components-drawing-note}

**Constructor** — Place a text note on a drawing sheet.

**Usage**

Create a note at a paper coordinate, then pass it to Component.with_drawing(notes=...).

```python
from cbpf import DrawingNote

note = DrawingNote("All dimensions in mm", (20, 25))
```

**Syntax**

```python
DrawingNote(content, at, cap_mm=3.5, align='left')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| content | str | — | Required | Text to display on the sheet.  |
| at | XY | — | Required | Note position as paper XY coordinates in mm.  |
| cap_mm | float | — | 3.5 | Height of capital letters on paper in mm, from 0.5 to 100.  |
| align | str | — | left | Text alignment relative to at: left, centre or right.  |

**Returns:** DrawingNote. The DrawingNote value.

**Behavior and limitations**

Create a nonempty text annotation positioned at an XY coordinate in paper millimeters. The coordinate is on the drawing sheet, not in the 3D model.

Cap_mm specifies the printed capital-letter height, from 0.5 to 100 mm. Use left, centre or right to align the text relative to the given point.

Pass the returned DrawingNote value to with_drawing(notes=...). This describes an annotation without modifying model geometry.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-note/1.json)

#### DrawingRevision {#components-drawing-revision}

**Constructor** — Define one revision row for a drawing.

**Usage**

Set revision A and hide the revision row on the sheet, as in the technical drawing example. Pass the value through Component.with_drawing(revision=...).

```python
from cbpf import DrawingRevision

revision = DrawingRevision(revision="A", hidden=True)
```

**Syntax**

```python
DrawingRevision(revision=None, description=None, designer=None, checker=None, date=None, hidden=False)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| revision | str &#124; None | — | None | Revision identifier, for example A.  |
| description | str &#124; None | — | None | Revision description.  |
| designer | str &#124; None | — | None | Designer name.  |
| checker | str &#124; None | — | None | Checker name.  |
| date | str &#124; None | — | None | Revision date text.  |
| hidden | bool | — | False | Hide this revision row on the sheet when True.  |

**Returns:** DrawingRevision. The DrawingRevision value.

**Behavior and limitations**

Record the revision identifier, description, designer, checker and date as text. Supply at least one nonempty field. Set hidden=True if the row should be retained but not displayed on the sheet.

Pass the returned DrawingRevision to with_drawing(revision=...). These values describe drawing revision information, not a change to the part geometry.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-revision/1.json)

#### DrawingView {#components-drawing-view}

**Constructor** — Set drawing view position, scale and display style.

**Usage**

Set the front view at a paper coordinate and make the isometric view shaded. Pass the values through Component.with_drawing(views=...).

```python
from cbpf import DrawingView

views = {
    "front": DrawingView(at=(65, 110)),
    "iso": DrawingView(at=(220, 150), visual_style="shaded"),
}
```

**Syntax**

```python
DrawingView(at=None, scale=None, visual_style=None, tangent_edges=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| at | XY &#124; None | — | None | View position as paper XY coordinates in mm; None leaves automatic placement.  |
| scale | str &#124; None | — | None | Paper-to-model scale, for example 1:1; None inherits the drawing setting.  |
| visual_style | str &#124; None | — | None | Use shaded for an explicit shaded view; None retains the inherited style.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for this view; None preserves inherited settings.  |

**Returns:** DrawingView. The DrawingView value.

**Behavior and limitations**

Define presentation settings for one standard view. Supply at as a paper XY position in millimeters, or leave it unset for automatic placement.

Scale is the paper-to-model ratio, such as 1:1 or 1:2. An omitted scale inherits the drawing setting. Use visual_style="shaded" for an explicitly shaded view; omit it to retain the inherited style. Tangent_edges can explicitly show or hide tangent edges, or inherit the drawing setting when omitted.

Pass the value through with_drawing(views=...) under the desired view name: front, top, right or iso.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-view/1.json)

#### Material {#components-material}

**Function** — Define a reusable physical material with density and optional color.

**Usage**

Define a reusable physical material.

```python
from cbpf import Box, Component, Material

petg = Material("PETG", density_g_cm3=1.27, color="#30343B")
with Component("Bracket", material=petg):
    Box(10, 10, 5)
```

**Syntax**

```python
Material(name, *, density_g_cm3, color=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Design-specific material name.  |
| density_g_cm3 | float | — | Required | Positive density in g/cm³; maximum 1000.  |
| color | str &#124; None | — | None | Optional opaque RGB default.  |

**Returns:** MaterialIR. A reusable immutable material value.

**Behavior and limitations**

Create an immutable material value to assign to bodies or component definitions. The name must contain 1 to 128 characters after trimming spaces. Choose a design-specific name rather than the name of a built-in CAD material.

**Density.** Specify a finite positive value in grams per cubic centimeter, at most 1000. Density determines mass from material volume. For example, 2.7 g/cm³ represents 2700 kg/m³.

**Color.** An optional opaque RGB value such as "#A0A0A0" defines the default display color independently of density. A material value does not create geometry or an editable model parameter.

**Complete examples**

**Component material and appearance**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.material/1.json)

### Components — Methods and operators

#### Component.align {#components-align-component}

**Method** — Align two parallel occurrence datum planes without a joint.

**Usage**

Select or position an exact component occurrence datum.

```python
part.align(base.datum(Anchor.TOP), part.datum(Anchor.BOTTOM))
```

**Syntax**

```python
component.align(target, child)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| child | OccurrenceDatum | — | Required | Exact datum belonging to the receiver.  |

**Returns:** Component. The same occurrence with its updated placement.

**Behavior and limitations**

Translate the receiving occurrence along the target datum's normal until the two parallel datum planes coincide. Its orientation and coordinates within the plane remain unchanged.

The child datum must belong to the receiving occurrence; the target must belong to another occurrence in the same active owner. A named nested assembly can expose a member datum using child().datum().

This changes placement only; it creates no material union or mechanical joint.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.align-component/1.json)

#### Occurrence.align {#components-align-occurrence}

**Method** — Align two parallel occurrence datum planes without a joint.

**Usage**

Select or position an exact component occurrence datum.

```python
linked.align(base.datum(Anchor.TOP), linked.datum(Anchor.BOTTOM))
```

**Syntax**

```python
occurrence.align(target, child)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| child | OccurrenceDatum | — | Required | Exact datum belonging to the receiver.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Behavior and limitations**

Translate the receiving occurrence along the target datum's normal until the two parallel datum planes coincide. Its orientation and coordinates within the plane remain unchanged.

The child datum must belong to the receiving occurrence; the target must belong to another occurrence in the same active owner. A named nested assembly can expose a member datum using child().datum().

This changes placement only; it creates no material union or mechanical joint.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.align-occurrence/1.json)

#### Component.at {#components-at-component}

**Method** — Set an occurrence's absolute position in its parent.

**Usage**

Place linked occurrences independently.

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

**Syntax**

```python
component.at(x=0, y=0, z=0, *, rotation=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same occurrence with its updated placement.

**Behavior and limitations**

Set the occurrence origin to the specified XYZ coordinates in millimeters, measured in the parent coordinate system. Omitted coordinates are zero. Without rotation, preserve the current orientation. Otherwise supply an absolute XYZ rotation tuple in degrees.

The method changes the occurrence placement, not the shared component definition, and returns the same occurrence.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Ordered occurrence placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.at-component/1.json)

#### Occurrence.at {#components-at-occurrence}

**Method** — Set an occurrence's absolute position in its parent.

**Usage**

Place linked occurrences independently.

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

**Syntax**

```python
occurrence.at(x=0, y=0, z=0, *, rotation=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Behavior and limitations**

Set the occurrence origin to the specified XYZ coordinates in millimeters, measured in the parent coordinate system. Omitted coordinates are zero. Without rotation, preserve the current orientation. Otherwise supply an absolute XYZ rotation tuple in degrees.

The method changes the occurrence placement, not the shared component definition, and returns the same occurrence.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Ordered occurrence placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.at-occurrence/1.json)

#### Component.attach {#components-attach-component}

**Method** — Attach to a stationary sibling with a persistent revolute joint.

**Usage**

Create a hinge with a revolute joint.

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

**Syntax**

```python
component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence | — | Required | Stationary sibling occurrence.  |
| parent | str &#124; [AnchorFrame](../geometry/#geometry-anchorframe) | — | Required | Target component-local frame.  |
| child | str &#124; [AnchorFrame](../geometry/#geometry-anchorframe) | — | Required | Moving component-local frame.  |
| kind | str | — | Required | Joint type; use revolute.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional minimum and maximum angles in degrees.  |
| flip | bool | — | False | Reverse the mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Component. The same moving occurrence with its joint.

**Behavior and limitations**

Create a mechanical joint between two completed sibling occurrences. The target stays stationary during attachment and the receiving occurrence is the moving member. Specify kind="revolute" explicitly; this is the only supported joint type.

**Joint frames.** Supply fixed AnchorFrame values in the local coordinate systems of the two components, or names of frames provided by their anchors() methods. Parent identifies the stationary frame; child identifies the moving frame.

**Angle and limits.** Value is the initial angle in degrees. Optional limits specify the minimum and maximum permitted angles. Flip reverses the mating orientation. The joint name must be unique within its owner.

Unlike align and on, attach creates a persistent revolute joint in SolidCraft. Joint chains, copying attached assemblies, parameter-dependent frames, topology references and explicitly placed moving members are not supported.

**Complete examples**

**Hinge with revolute joint**

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf(name="LeafA")
leaf_b = HingeLeaf(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/hinge/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/hinge/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/hinge/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_hinge/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.attach-component/1.json)

#### Occurrence.attach {#components-attach-occurrence}

**Method** — Attach to a stationary sibling with a persistent revolute joint.

**Usage**

Create a hinge with a revolute joint.

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

**Syntax**

```python
occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence | — | Required | Stationary sibling occurrence.  |
| parent | str &#124; [AnchorFrame](../geometry/#geometry-anchorframe) | — | Required | Target component-local frame.  |
| child | str &#124; [AnchorFrame](../geometry/#geometry-anchorframe) | — | Required | Moving component-local frame.  |
| kind | str | — | Required | Joint type; use revolute.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional minimum and maximum angles in degrees.  |
| flip | bool | — | False | Reverse the mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Occurrence. The same moving occurrence with its joint.

**Behavior and limitations**

Create a mechanical joint between two completed sibling occurrences. The target stays stationary during attachment and the receiving occurrence is the moving member. Specify kind="revolute" explicitly; this is the only supported joint type.

**Joint frames.** Supply fixed AnchorFrame values in the local coordinate systems of the two components, or names of frames provided by their anchors() methods. Parent identifies the stationary frame; child identifies the moving frame.

**Angle and limits.** Value is the initial angle in degrees. Optional limits specify the minimum and maximum permitted angles. Flip reverses the mating orientation. The joint name must be unique within its owner.

Unlike align and on, attach creates a persistent revolute joint in SolidCraft. Joint chains, copying attached assemblies, parameter-dependent frames, topology references and explicitly placed moving members are not supported.

**Complete examples**

**Linked hinge with revolute joint**

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf.instance(name="LeafA")
leaf_b = HingeLeaf.instance(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/hinge_linked/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/hinge_linked/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/hinge_linked/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_hinge_linked/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.attach-occurrence/1.json)

#### Component.child {#components-child-component}

**Method** — Select a direct child occurrence of a component.

**Usage**

Find a child in a named parent.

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

**Syntax**

```python
component.child(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Explicit occurrence label or unique unnamed definition name.  |

**Returns:** ChildReference. The read-only path to the selected child.

**Behavior and limitations**

Find one direct child occurrence by its explicit occurrence label or, if unnamed, its unique definition name. Missing and ambiguous names are rejected.

The returned ChildReference is a read-only reference to the selected occurrence within the hierarchy. Use child() again to descend through nested assemblies, or select a datum or named feature. The lookup does not modify the model and does not rely on automatically generated CAD names or identifiers.

**Complete examples**

**Nested named components**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.child-component/1.json)

#### Occurrence.child {#components-child-occurrence}

**Method** — Select a direct child of an occurrence.

**Usage**

Find a child in a named parent.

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

**Syntax**

```python
occurrence.child(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Explicit occurrence label or unique unnamed definition name.  |

**Returns:** ChildReference. The read-only path to the selected child.

**Behavior and limitations**

Find one direct child occurrence by its explicit occurrence label or, if unnamed, its unique definition name. Missing and ambiguous names are rejected.

The returned ChildReference is a read-only reference to the selected occurrence within the hierarchy. Use child() again to descend through nested assemblies, or select a datum or named feature. The lookup does not modify the model and does not rely on automatically generated CAD names or identifiers.

**Complete examples**

**Nested named components**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.child-occurrence/1.json)

#### ChildReference.child {#components-child-reference}

**Method** — Select a direct child within an existing child reference.

**Usage**

Find a child in a named parent.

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

**Syntax**

```python
child_reference.child(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Explicit occurrence label or unique unnamed definition name.  |

**Returns:** ChildReference. The read-only path to the selected child.

**Behavior and limitations**

Find one direct child occurrence by its explicit occurrence label or, if unnamed, its unique definition name. Missing and ambiguous names are rejected.

The returned ChildReference is a read-only reference to the selected occurrence within the hierarchy. Use child() again to descend through nested assemblies, or select a datum or named feature. The lookup does not modify the model and does not rely on automatically generated CAD names or identifiers.

**Complete examples**

**Nested named components**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/nested_components/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_nested_components/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.child-reference/1.json)

#### Composition {#components-compose}

**Operator** — Compose sibling component occurrences without joining their geometry.

**Usage**

Compose two linked plates.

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

**Syntax**

```python
a + b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Component &#124; Occurrence | — | Required | First independent occurrence or composition.  |
| b | Component &#124; Occurrence | — | Required | Another sibling occurrence or composition.  |

**Returns:** Assembly. An unnamed selection of sibling occurrences.

**Behavior and limitations**

Use + to collect independent Component, Occurrence or named Assembly members within their common owning context. An addition chain of unnamed selections remains flat. Explicitly named assemblies retain their nested hierarchy.

The operation preserves the defined copy and placement order. It does not join material, create a CAD group for each addition or establish a mechanical joint. Raw Shape operands use the separate Boolean addition operation.

**Complete examples**

**Static assembly decorator**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.compose/1.json)

#### Component.configure {#components-configure}

**Method** — Define configurations for a completed final component.

**Usage**

Configure a reusable child feature from the final component.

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

**Syntax**

```python
component.configure(*, active, columns, rows, drives=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| active | str | — | Required | Default named row.  |
| columns | tuple&#91;Parameter &#124; Feature, ...&#93; | — | Required | Editable parameters and completed named features, in column order.  |
| rows | dict&#91;str, tuple&#91;Cell, ...&#93;&#93; | — | Required | Named rows with one value per column.  |
| drives | dict&#91;str, tuple&#91;Parameter, Cell&#93;&#93; &#124; None | — | None | Independent checkbox controls for parameter overrides.  |

**Returns:** Component. Same completed component.

**Behavior and limitations**

Define named configuration rows that set editable parameters and suppress or restore named modeling features. Supply the actual Parameter and Feature references as columns, and provide row values in the same order. The active row selects the initial configuration.

Use drives to define independent checkbox overrides of configured parameters. Parameter columns can also change occurrence positions.

**Shared definitions.** Linked occurrences share the feature history of their component definition; suppressing each occurrence independently is not supported. An independent component consisting of one Box may be switched off and on through its named creation feature. This changes its physical geometry, not the occurrence itself.

Apply the configuration to the completed final component. Only one configuration is attached to that component.

**Complete examples**

**Configured child definition**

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
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Display plate positions**

```python
from cbpf import Assembly, Box, Component, Parameter

plate_y_mm = Parameter("plate_y_mm", 8)
plate_z_mm = Parameter("plate_z_mm", 0)

with Assembly("Display") as model:
    with Component("Screen"):
        Box(80, 10, 50)
    with Component("Plate") as plate:
        Box(80, 2, 50)
    plate.at(y=plate_y_mm, z=plate_z_mm)

model.configure(
    active="Front",
    columns=(plate_y_mm, plate_z_mm),
    rows={
        "Front": (8, 0),
        "Rear": (-8, 0),
        "Below": (0, -55),
        "Service": (25, 0),
    },
)
```

**Optional front and rear display plates**

```python
from cbpf import Assembly, Box, Component, Material, feature

steel = Material("DisplaySteel", density_g_cm3=7.85)


def plate_geometry():
    with feature("PlateBox"):
        return Box(80, 2, 50)


with Assembly("Display") as model:
    with Component("Screen") as screen:
        Box(80, 10, 50)
    screen.with_material(steel)

    with Component("FrontPlate") as front:
        plate_geometry()
    front.with_material(steel)

    with Component("RearPlate") as rear:
        plate_geometry()
    rear.with_material(steel)

    front.at(y=8)
    rear.at(y=-8)

model.configure(
    active="Front",
    columns=(front.feature("PlateBox"), rear.feature("PlateBox")),
    rows={
        "Front": (False, True),
        "Rear": (True, False),
        "Both": (False, False),
        "None": (True, True),
    },
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.configure/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.configure/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.configure/3.json)

#### Component.copy {#components-copy}

**Method** — Create a linked occurrence of the same component definition.

**Usage**

Create linked copies.

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Syntax**

```python
component.copy(*, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional unique occurrence label.  |

**Returns:** Occurrence. The new linked placement.

**Behavior and limitations**

Create a new occurrence that refers to the same component definition as the source. It starts at the source's current position and orientation; geometry is not rebuilt.

Subsequent placement changes affect only the selected occurrence. Geometry edits to the shared definition affect its linked occurrences. An optional unique name identifies the occurrence in its owner without renaming the CAD component definition.

**Complete examples**

**Linked component copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.copy/1.json)

#### Occurrence.copy {#components-copy-occurrence}

**Method** — Create another linked occurrence of the same definition.

**Usage**

Create linked copies.

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Syntax**

```python
occurrence.copy(*, name=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str &#124; None | — | None | Optional unique occurrence label.  |

**Returns:** Occurrence. The new linked placement.

**Behavior and limitations**

Create a new occurrence that refers to the same component definition as the source. It starts at the source's current position and orientation; geometry is not rebuilt.

Subsequent placement changes affect only the selected occurrence. Geometry edits to the shared definition affect its linked occurrences. An optional unique name identifies the occurrence in its owner without renaming the CAD component definition.

**Complete examples**

**Linked component copy**

```python
from cbpf import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.copy-occurrence/1.json)

#### ChildReference.datum {#components-datum-child}

**Method** — Select a cardinal datum on a specific final body.

**Usage**

Select or position an exact component occurrence datum.

```python
datum = group.child("Base").datum(Anchor.TOP)
```

**Syntax**

```python
child.datum(anchor, *, body=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| anchor | [Anchor](../geometry/#geometry-anchor) | — | Required | Cardinal reference direction on the selected body.  |
| body | str &#124; None | — | None | Unique final body name if more than one body exists.  |

**Returns:** OccurrenceDatum. A datum reference to the selected body and occurrence path.

**Behavior and limitations**

Choose one of Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK to identify a reference on the final body. If the component contains one final body, no body name is needed. Otherwise supply the unique local body name.

The returned OccurrenceDatum identifies the exact body and occurrence path, including any nested assembly members. It does not depend on automatically generated CAD names or a guessed assembly bounding box. Use this reference for geometric placement with align or on.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.datum-child/1.json)

#### Component.datum {#components-datum-component}

**Method** — Select a cardinal datum on a specific final body.

**Usage**

Select or position an exact component occurrence datum.

```python
datum = part.datum(Anchor.TOP)
```

**Syntax**

```python
component.datum(anchor, *, body=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| anchor | [Anchor](../geometry/#geometry-anchor) | — | Required | Cardinal reference direction on the selected body.  |
| body | str &#124; None | — | None | Unique final body name if more than one body exists.  |

**Returns:** OccurrenceDatum. A datum reference to the selected body and occurrence path.

**Behavior and limitations**

Choose one of Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK to identify a reference on the final body. If the component contains one final body, no body name is needed. Otherwise supply the unique local body name.

The returned OccurrenceDatum identifies the exact body and occurrence path, including any nested assembly members. It does not depend on automatically generated CAD names or a guessed assembly bounding box. Use this reference for geometric placement with align or on.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.datum-component/1.json)

#### Occurrence.datum {#components-datum-occurrence}

**Method** — Select a cardinal datum on a specific final body.

**Usage**

Select or position an exact component occurrence datum.

```python
datum = linked.datum(Anchor.TOP)
```

**Syntax**

```python
occurrence.datum(anchor, *, body=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| anchor | [Anchor](../geometry/#geometry-anchor) | — | Required | Cardinal reference direction on the selected body.  |
| body | str &#124; None | — | None | Unique final body name if more than one body exists.  |

**Returns:** OccurrenceDatum. A datum reference to the selected body and occurrence path.

**Behavior and limitations**

Choose one of Anchor.TOP, BOTTOM, LEFT, RIGHT, FRONT or BACK to identify a reference on the final body. If the component contains one final body, no body name is needed. Otherwise supply the unique local body name.

The returned OccurrenceDatum identifies the exact body and occurrence path, including any nested assembly members. It does not depend on automatically generated CAD names or a guessed assembly bounding box. Use this reference for geometric placement with align or on.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.datum-occurrence/1.json)

#### DrawingDimension.faces {#components-drawing-faces}

**Method** — Dimension the separation between two parallel planar faces.

**Usage**

Measure the width between the side faces of a centered 80 mm wide plate in the front view.

```python
from cbpf import DrawingDimension

width = DrawingDimension.faces(
    "front", (-40, 0, 0), (40, 0, 0),
    direction="horizontal",
)
```

**Syntax**

```python
DrawingDimension.faces(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| a | XYZ | — | Required | Model-space XYZ point on the first planar face.  |
| b | XYZ | — | Required | Model-space XYZ point on the second parallel planar face.  |
| direction | str | — | aligned | Dimension orientation: aligned, horizontal or vertical.  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Select two parallel planar faces by supplying one XYZ point on each face in model coordinates. Choose the drawing view in which the dimension should appear and use aligned, horizontal or vertical orientation.

The dimension measures the selected model geometry rather than a distance between paper points. It is associated with the model measurement.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

Pass the returned definition to with_drawing(dimensions=...).

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-faces/1.json)

#### DrawingDimension.linear {#components-drawing-linear}

**Method** — Dimension the distance between two model points.

**Usage**

For a centered 80 × 50 × 8 mm plate, pick the two corners of its top front edge. The picks are model coordinates, not paper coordinates.

```python
from cbpf import DrawingDimension

width = DrawingDimension.linear(
    "top", (-40, -25, 4), (40, -25, 4),
    direction="horizontal",
)
```

**Syntax**

```python
DrawingDimension.linear(view, a, b, *, direction='aligned', offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| a | XYZ | — | Required | First model-space XYZ point.  |
| b | XYZ | — | Required | Second model-space XYZ point.  |
| direction | str | — | aligned | Dimension orientation: aligned, horizontal or vertical.  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Supply two XYZ points in the model coordinate system and choose the drawing view. Use aligned, horizontal or vertical orientation to specify how the dimension is displayed in that view.

The points identify the model geometry to measure, not positions on the drawing sheet.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

Pass the returned definition to with_drawing(dimensions=...).

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-linear/1.json)

#### DrawingDimension.radial {#components-drawing-radial}

**Method** — Dimension the radius or diameter of a circular edge.

**Usage**

For a centered 10 mm bore in an 8 mm thick plate, pick a point on the top circular edge. The top view must see the edge face-on.

```python
from cbpf import DrawingDimension

bore = DrawingDimension.radial(
    "top", (3, 4, 4), diameter=True,
    line_through_mm=(115, 165),
)
```

**Syntax**

```python
DrawingDimension.radial(view, edge, *, diameter=None, offset_mm=10, override_text=None, decimals=2, line_through_mm=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| view | str | — | Required | Standard drawing view: front, top, right or iso.  |
| edge | XYZ | — | Required | Model-space XYZ point on a circular edge seen face-on in the selected view.  |
| diameter | bool &#124; None | — | None | For a radial dimension: request diameter (True), radius (False), or use the SolidCraft default (None).  |
| offset_mm | float | — | 10 | Signed distance of the dimension line from what it measures, in paper mm. Ignored when line_through_mm is supplied.  |
| override_text | str &#124; None | — | None | Optional displayed text instead of the measured number; the CAD measurement is still evaluated.  |
| decimals | int | — | 2 | Number of decimal places, 0 to 6.  |
| line_through_mm | XY &#124; None | — | None | Paper XY coordinate in mm through which the dimension line or leader passes; takes precedence over offset_mm.  |

**Returns:** DrawingDimension. The DrawingDimension value.

**Behavior and limitations**

Specify a point on the circular edge in model XYZ coordinates. Choose a drawing view that sees the circle face-on. Set diameter=True to request a diameter, False for a radius, or omit it to use the SolidCraft choice.

**Drawing layout.** The offset_mm value is a signed distance in paper millimeters. Alternatively, supply line_through_mm to specify a paper XY point through which the dimension line or leader passes; it takes precedence over offset_mm. Decimals sets the displayed precision from 0 to 6. Optional override_text replaces the displayed number, but the CAD measurement is still evaluated.

The returned definition identifies a measurement on the existing model, not a geometric change. Pass it to with_drawing(dimensions=...).

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/technical_drawing/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.drawing-radial/1.json)

#### Component.feature {#components-feature-component}

**Method** — Find a named feature in a component definition.

**Usage**

Configure a reusable child feature from the final component.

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

**Syntax**

```python
component.feature(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

**Behavior and limitations**

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.

**Complete examples**

**Configured child definition**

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
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.feature-component/1.json)

#### Occurrence.feature {#components-feature-occurrence}

**Method** — Find a named feature in the occurrence's shared definition.

**Usage**

Configure a reusable child feature from the final component.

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

**Syntax**

```python
occurrence.feature(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

**Behavior and limitations**

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.

**Complete examples**

**Configured child definition**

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
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.feature-occurrence/1.json)

#### ChildReference.feature {#components-feature-reference}

**Method** — Find a named feature in the referenced child's definition.

**Usage**

Configure a reusable child feature from the final component.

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

**Syntax**

```python
child_reference.feature(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Exact feature name in the component definition.  |

**Returns:** Feature. A reference to the named modeling feature.

**Behavior and limitations**

Find a named local modeling feature in the referenced component definition. Use the exact name assigned when defining the operation. Missing or ambiguous feature names are rejected.

The returned Feature is a read-only reference, suitable for configuration columns. Linked occurrences refer to the same definition feature; this does not select independent geometry for each occurrence.

**Complete examples**

**Configured child definition**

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
model.configure(
    active="Medium",
    columns=(size_mm, pin),
    rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/configured_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.feature-reference/1.json)

#### Component.move {#components-move-component}

**Method** — Translate an occurrence relative to its current position.

**Usage**

Place linked occurrences independently.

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

**Syntax**

```python
component.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement.  |
| y | Scalar | mm | 0 | Relative Y displacement.  |
| z | Scalar | mm | 0 | Relative Z displacement.  |

**Returns:** Component. The same occurrence with its updated placement.

**Behavior and limitations**

Move the occurrence by the specified XYZ displacements in millimeters along its parent coordinate axes. Omitted displacements are zero. The orientation and shared component definition remain unchanged. The method returns the same occurrence with its updated placement.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Ordered occurrence placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.move-component/1.json)

#### Occurrence.move {#components-move-occurrence}

**Method** — Translate an occurrence relative to its current position.

**Usage**

Place linked occurrences independently.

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

**Syntax**

```python
occurrence.move(x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement.  |
| y | Scalar | mm | 0 | Relative Y displacement.  |
| z | Scalar | mm | 0 | Relative Z displacement.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Behavior and limitations**

Move the occurrence by the specified XYZ displacements in millimeters along its parent coordinate axes. Omitted displacements are zero. The orientation and shared component definition remain unchanged. The method returns the same occurrence with its updated placement.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Ordered occurrence placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.move-occurrence/1.json)

#### Component.on {#components-on-component}

**Method** — Place an occurrence's bottom datum on another occurrence.

**Usage**

Select or position an exact component occurrence datum.

```python
part.on(base.datum(Anchor.TOP), x=8, y=4)
```

**Syntax**

```python
component.on(target, *, x=0, y=0, child=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| x | Scalar | — | 0 | Offset along target local X.  |
| y | Scalar | — | 0 | Offset along target local Y.  |
| child | OccurrenceDatum &#124; None | — | None | Explicit receiving bottom datum or default single-body bottom.  |

**Returns:** Component. The same occurrence with its updated placement.

**Behavior and limitations**

Position the receiver's bottom datum on the target datum. Optional X and Y offsets are measured in millimeters along the target's local tangent axes.

For a component with one body, the default child datum is its bottom reference. For a named assembly or a component with several bodies, supply the specific bottom datum using child; a nested member reference can be obtained with child().datum().

The target must belong to another root in the active owning context. This changes placement only, without creating a mechanical joint or joining material.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.on-component/1.json)

#### Occurrence.on {#components-on-occurrence}

**Method** — Place an occurrence's bottom datum on another occurrence.

**Usage**

Select or position an exact component occurrence datum.

```python
linked.on(base.datum(Anchor.TOP), x=8, y=4)
```

**Syntax**

```python
occurrence.on(target, *, x=0, y=0, child=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | OccurrenceDatum | — | Required | Datum on another root in the current owner.  |
| x | Scalar | — | 0 | Offset along target local X.  |
| y | Scalar | — | 0 | Offset along target local Y.  |
| child | OccurrenceDatum &#124; None | — | None | Explicit receiving bottom datum or default single-body bottom.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Behavior and limitations**

Position the receiver's bottom datum on the target datum. Optional X and Y offsets are measured in millimeters along the target's local tangent axes.

For a component with one body, the default child datum is its bottom reference. For a named assembly or a component with several bodies, supply the specific bottom datum using child; a nested member reference can be obtained with child().datum().

The target must belong to another root in the active owning context. This changes placement only, without creating a mechanical joint or joining material.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.

**Complete examples**

**Nested assembly placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/assembly_alignment/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.on-occurrence/1.json)

#### Component.rotate {#components-rotate-component}

**Method** — Rotate an occurrence about its own origin.

**Usage**

Place linked occurrences independently.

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

**Syntax**

```python
component.rotate(axis, angle)
component.rotate(*, x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) &#124; None | — | None | Principal parent axis for the axis-angle form.  |
| angle | float &#124; None | degrees | None | Required with axis.  |
| x | float &#124; None | degrees | None | Rotation about parent X; omitted means zero.  |
| y | float &#124; None | degrees | None | Rotation about parent Y; omitted means zero.  |
| z | float &#124; None | degrees | None | Rotation about parent Z; omitted means zero.  |

**Returns:** Component. The same occurrence with its updated orientation.

**Behavior and limitations**

Rotate the occurrence about its own origin, using the axes of its parent coordinate system. Angles are in degrees. For multiple angles in one call, apply rotations about X, Y and Z in that order.

Use either rotate(Axis.Z, 90) for a principal-axis rotation or rotate(z=90) for the corresponding keyword form. Do not mix the two forms.

The origin position and the shared component definition remain unchanged. Unlike Shape.rotate, this changes occurrence placement rather than body geometry.

**Complete examples**

**Ordered occurrence placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.rotate-component/1.json)

#### Occurrence.rotate {#components-rotate-occurrence}

**Method** — Rotate an occurrence about its own origin.

**Usage**

Place linked occurrences independently.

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

**Syntax**

```python
occurrence.rotate(axis, angle)
occurrence.rotate(*, x=0, y=0, z=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) &#124; None | — | None | Principal parent axis for the axis-angle form.  |
| angle | float &#124; None | degrees | None | Required with axis.  |
| x | float &#124; None | degrees | None | Rotation about parent X; omitted means zero.  |
| y | float &#124; None | degrees | None | Rotation about parent Y; omitted means zero.  |
| z | float &#124; None | degrees | None | Rotation about parent Z; omitted means zero.  |

**Returns:** Occurrence. The same occurrence with its updated orientation.

**Behavior and limitations**

Rotate the occurrence about its own origin, using the axes of its parent coordinate system. Angles are in degrees. For multiple angles in one call, apply rotations about X, Y and Z in that order.

Use either rotate(Axis.Z, 90) for a principal-axis rotation or rotate(z=90) for the corresponding keyword form. Do not mix the two forms.

The origin position and the shared component definition remain unchanged. Unlike Shape.rotate, this changes occurrence placement rather than body geometry.

**Complete examples**

**Ordered occurrence placement**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.rotate-occurrence/1.json)

#### Component.set {#components-set}

**Method** — Change existing model parameters after geometry is created.

**Usage**

Construct at 250 mm and then change the existing input parameter.

```python
from cbpf import Box, Component

length_mm = 250
with Component("Rail") as model:
    Box(length_mm, 27, 4)
model.set(length_mm=50)
```

**Syntax**

```python
component.set(**changes)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| changes | Scalar | — | Required | Named numeric or symbolic parameter values.  |

**Returns:** Component. The same completed model.

**Behavior and limitations**

Specify new values for existing named parameters as keyword arguments. The changes are applied as one batch to the completed model after its geometry has been constructed.

Numeric values use the declared parameter units. Expressions retain their relationships to other parameters. The original construction values remain intact. This method returns the same completed model and does not rerun Python.

**Complete examples**

**Post-construction length**

```python
from cbpf import Box, Component

length_mm = 250
width_mm = 27
with Component("Rail") as model:
    Box(length_mm, width_mm, 4)
model.set(length_mm=50, width_mm=30)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/model_set_component/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/model_set_component/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/model_set_component/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.set/1.json)

#### Assembly.show_assembled {#components-show-assembled}

**Method** — Display the physical assembled positions.

**Usage**

On an assembly with named exploded views, select the assembled presentation without deleting those views.

```python
model = assembly.show_assembled()
```

**Syntax**

```python
assembly.show_assembled()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Assembly. The same final assembly.

**Behavior and limitations**

Select the original physical assembly placement for display. Previously defined exploded views are retained and can be selected again by name.

This changes presentation only; the geometry, occurrence placements and mechanical joints are not changed.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.show-assembled/1.json)

#### Assembly.show_exploded {#components-show-exploded}

**Method** — Display a previously defined exploded view.

**Usage**

After declaring the named Manual view on the final assembly, select it as the displayed model. Physical placements stay unchanged.

```python
model = assembly.show_exploded("Manual")
```

**Syntax**

```python
assembly.show_exploded(name)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Previously declared exploded view name.  |

**Returns:** Assembly. The same final assembly.

**Behavior and limitations**

Select a previously declared exploded view by its exact name. The final model is displayed with that view's presentation displacements.

The original physical assembly placements are unchanged. Use show_assembled() to return to the assembled presentation without removing the view definitions.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.show-exploded/1.json)

#### Component.with_appearance {#components-with-appearance}

**Method** — Assign a default display color independently of physical material.

**Usage**

Give a completed component a default display color.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_appearance("#FF8000")
```

**Syntax**

```python
component.with_appearance(color)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| color | str | — | Required | Opaque hex RGB display color.  |

**Returns:** Component. The same completed component.

**Behavior and limitations**

Set an opaque hexadecimal RGB display color, such as "#336699", on a completed component before exposing its definition.

A body's explicit appearance takes precedence over this default. The operation changes display color only; density, mass and geometry remain unchanged. The method returns the same component.

**Complete examples**

**Component material and appearance**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.with-appearance/1.json)

#### Component.with_drawing {#components-with-drawing}

**Method** — Define a technical drawing of a completed component or selected occurrence.

**Usage**

Build the part first, then declare its sheet and views. This records drawing intent; actual sheet creation and export are separate Forge operations.

```python
from cbpf import Box, Component, DrawingView

with Component("SamplePlate") as model:
    Box(80, 50, 8, name="Plate")

model.with_drawing(
    name="SamplePlate", scale="1:1",
    views={"front": DrawingView(at=(65, 110))},
)
```

**Syntax**

```python
component.with_drawing(target=None, *, name=None, template='iso-a4-part', sheet_name='Sheet 1', scale=None, gap_mm=20, views=None, properties=None, title_block=None, title_block_style=None, revision=None, notes=None, dimensions=None, tangent_edges=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence &#124; None | — | None | Exact final root occurrence; omit for a standalone component.  |
| name | str &#124; None | — | None | Drawing name, used to identify the drawing and derive its artifact filename.  |
| template | str | — | iso-a4-part | SolidCraft drawing sheet template identifier.  |
| sheet_name | str | — | Sheet 1 | Name of the drawing sheet.  |
| scale | str &#124; None | — | None | Default paper-to-model scale, for example 1:1.  |
| gap_mm | float | — | 20 | Gap for automatic view placement, in paper mm (0 to 1000).  |
| views | dict&#91;str, DrawingView&#93; &#124; None | — | None | Standard view names mapped to DrawingView settings.  |
| properties | dict&#91;str, str&#93; &#124; None | — | None | Drawing properties, such as project, part_number, revision or author.  |
| title_block | dict&#91;str, str &#124; None&#93; &#124; None | — | None | Title block cells mapped to text or None.  |
| title_block_style | str &#124; None | — | None | Title block style: built-in, compact or None for the template setting.  |
| revision | DrawingRevision &#124; None | — | None | Optional DrawingRevision value.  |
| notes | Iterable&#91;DrawingNote&#93; &#124; None | — | None | DrawingNote values to place on the sheet.  |
| dimensions | Iterable&#91;DrawingDimension&#93; &#124; None | — | None | DrawingDimension values identifying measurements on the model.  |
| tangent_edges | bool &#124; None | — | None | Show or hide tangent edges for the drawing; None preserves the template setting.  |

**Returns:** Component. The same component or assembly with its drawing declaration.

**Behavior and limitations**

Declare a drawing of the completed model. For a standalone component, omit target to draw that component. For an unnamed assembly selection, supply the exact final member to draw.

**Sheet and views.** Specify the sheet template, sheet name and default paper-to-model scale. The default template is iso-a4-part. Automatic view placement uses gap_mm in paper millimeters, from 0 to 1000. Use views to provide settings for front, top, right or iso views. Tangent_edges controls display of tangent edges unless overridden by a view.

**Drawing information.** Supply supported properties such as project, part_number, revision, author, organization, description and license. Use title_block to provide text for named title block cells; select built-in or compact style, or retain the template style. Optional revision, notes and dimensions describe annotations and model measurements.

**Creation and export.** This method records the drawing definition; it does not immediately create a sheet or change the reusable component geometry. Build the model first, then explicitly create its drawings using Forge.create_drawings(model). The drawing name identifies the drawing and determines its artifact filename.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.with-drawing/1.json)

#### Assembly.with_exploded_view {#components-with-exploded-view}

**Method** — Define a named exploded presentation of a completed assembly.

**Usage**

After composing the final assembly, define an automatically spaced view. The complete example below also shows exact per-occurrence moves.

```python
assembly.with_exploded_view("Automatic", scale=1.5)
```

Alternatively, use explicit world XYZ displacements for two exact occurrences from that assembly.

```python
assembly.with_exploded_view(
    "Manual", moves=[(second, (0, 25, 0)), (third, (0, 50, 10))]
)
```

**Syntax**

```python
assembly.with_exploded_view(name, *, scale=None, moves=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Unique view name.  |
| scale | float &#124; None | — | None | Positive automatic scale at most 100; omit for the SolidCraft default.  |
| moves | Iterable&#91;tuple&#91;Component &#124; Occurrence &#124; ChildReference, tuple&#91;float, float, float&#93;&#93;&#93; &#124; None | — | None | Occurrence references and fixed nonzero world-coordinate XYZ displacements in mm; use instead of scale.  |

**Returns:** Assembly. The same final assembly.

**Behavior and limitations**

Define a view that separates the displayed positions of assembly members without changing their physical placement. Complete the assembly, including copies, before defining its views. Select the assembly carrying the views as the final model. The assembly must contain at least two occurrences.

**Automatic spacing.** Supply a positive scale not exceeding 100, or omit it to use the SolidCraft default.

**Explicit displacements.** Instead of scale, supply a nonempty moves iterable of exact occurrence references paired with XYZ displacements in millimeters. The displacements are measured in world coordinates relative to the physical positions; they are not absolute replacement positions. Each displacement must be finite and nonzero with magnitude less than 10,000,000 mm. Each occurrence may be displaced once per view, with at most 10,000 moves.

Use exact member references or unambiguous ChildReference paths. A shared nested target that identifies more than one physical occurrence is rejected. Do not move the named document root itself. Each view name must be unique.

Use show_exploded(name) to select a defined view or show_assembled() to display the assembled positions.

**Complete examples**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/exploded_views/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.with-exploded-view/1.json)

#### Component.with_material {#components-with-material}

**Method** — Assign the default physical material of a component's own bodies.

**Usage**

Set the material of a completed component.

```python
from cbpf import Box, Component, Material

with Component("Bracket") as bracket:
    Box(10, 10, 5)
bracket.with_material(Material("PETG", density_g_cm3=1.27))
```

**Syntax**

```python
component.with_material(material)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| material | MaterialIR | — | Required | Immutable Material value.  |

**Returns:** Component. The same completed component.

**Behavior and limitations**

Assign a Material value after the component has been built and before copying, placing or otherwise exposing the definition.

The material applies to directly owned final bodies. An explicit material on a body takes precedence. Independently owned nested components retain their own materials.

This changes the completed component and returns it without rebuilding geometry.

**Complete examples**

**Component material and appearance**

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/examples/component_presentation/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ca87b88f5129da0f53365b369415b5edc3d7d919/step0136/api-examples/components.with-material/1.json)

